from contextlib import closing
"""Local teaching application. Python standard library only."""
import csv, hashlib, hmac, io, json, secrets, sqlite3
from datetime import date
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def password_hash(password, salt):
    return hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000).hex()

def initialize(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.executescript('''
        CREATE TABLE IF NOT EXISTS users(username TEXT PRIMARY KEY, salt TEXT, password TEXT, role TEXT, student TEXT, active INTEGER);
        CREATE TABLE IF NOT EXISTS students(id TEXT PRIMARY KEY, name TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS courses(id TEXT PRIMARY KEY, name TEXT, faculty TEXT);
        CREATE TABLE IF NOT EXISTS enrollments(student TEXT, course TEXT, PRIMARY KEY(student,course));
        CREATE TABLE IF NOT EXISTS attendance(student TEXT,course TEXT,day TEXT,status TEXT,state TEXT,PRIMARY KEY(student,course,day));
        ''')
        for username, role, student, active in [('admin01','Admin','',1),('faculty01','Faculty','',1),('faculty02','Faculty','',1),('student01','Student','S001',1),('inactive01','Faculty','',0)]:
            salt=secrets.token_hex(16)
            db.execute('INSERT OR IGNORE INTO users VALUES(?,?,?,?,?,?)',(username,salt,password_hash('Demo123!',salt),role,student,active))
        db.executemany('INSERT OR IGNORE INTO students VALUES(?,?)',[('S001','Asha Rao'),('S002','Ravi Shah'),('S003','Maya Das')])
        db.executemany('INSERT OR IGNORE INTO courses VALUES(?,?,?)',[('CSE101','Software Testing','faculty01'),('CSE102','Database Systems','faculty02')])
        db.executemany('INSERT OR IGNORE INTO enrollments VALUES(?,?)',[('S001','CSE101'),('S002','CSE101'),('S003','CSE102')])

def percentage(present,total):
    if type(present) is not int or type(total) is not int or not 0 <= present <= total:
        raise ValueError('Invalid attendance counts')
    return None if total==0 else present*100/total

def eligible(present,total):
    percentage(present,total)
    return total>0 and present*100>=total*75

class Problem(Exception):
    def __init__(self,status,message): self.status,self.message=status,message

def make_server(path,port=8000):
    initialize(path)
    sessions={}
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def send(self,status,data,kind='application/json',cookie=None):
            raw=(json.dumps(data) if kind=='application/json' else data).encode()
            self.send_response(status); self.send_header('Content-Type',kind+'; charset=utf-8'); self.send_header('Content-Length',str(len(raw)))
            self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff')
            if cookie:self.send_header('Set-Cookie',cookie)
            self.end_headers(); self.wfile.write(raw)
        def do_GET(self): self.handle_request('GET')
        def do_POST(self): self.handle_request('POST')
        def handle_request(self,method):
            from urllib.parse import urlsplit,parse_qs
            try:
                u=urlsplit(self.path); route=u.path; query={k:v[0] for k,v in parse_qs(u.query).items()}
                if method=='GET' and route=='/':
                    return self.send(200,(ROOT/'index.html').read_text(),'text/html')
                data={}
                if method=='POST':
                    # JSON-only mutations prevent cross-site HTML form submissions.
                    if self.headers.get('Content-Type','').split(';')[0]!='application/json':raise Problem(415,'JSON required')
                    length=int(self.headers.get('Content-Length','0'))
                    if length>10000:raise Problem(413,'Request too large')
                    data=json.loads(self.rfile.read(length))
                    if not isinstance(data,dict):raise Problem(400,'JSON object required')
                with closing(sqlite3.connect(path)) as db, db:
                    db.row_factory=sqlite3.Row
                    cookie=SimpleCookie();cookie.load(self.headers.get('Cookie',''))
                    token=cookie['sid'].value if 'sid' in cookie else ''
                    if route=='/api/login' and method=='POST':
                        user=db.execute('SELECT * FROM users WHERE username=?',(data.get('username',''),)).fetchone()
                        if not user or not user['active'] or not hmac.compare_digest(user['password'],password_hash(data.get('password',''),user['salt'])):raise Problem(401,'Invalid credentials')
                        token=secrets.token_urlsafe(32);sessions[token]=user['username']
                        return self.send(200,{'role':user['role']},cookie=f'sid={token}; HttpOnly; SameSite=Strict; Path=/')
                    user=db.execute('SELECT * FROM users WHERE username=?',(sessions.get(token,''),)).fetchone()
                    if not user:raise Problem(401,'Login required')
                    if route=='/api/logout' and method=='POST':
                        sessions.pop(token,None);return self.send(200,{'message':'Logged out'},cookie='sid=; Max-Age=0; HttpOnly; SameSite=Strict; Path=/')
                    if route=='/api/me' and method=='GET':return self.send(200,{'username':user['username'],'role':user['role']})
                    def course_access(course,write=False):
                        c=db.execute('SELECT * FROM courses WHERE id=?',(course,)).fetchone()
                        if not c:raise Problem(400,'Unknown course')
                        if user['role']=='Faculty' and c['faculty']!=user['username']:raise Problem(403,'Course not assigned')
                        if write and user['role']=='Student':raise Problem(403,'Attendance editing denied')
                    if route=='/api/catalog' and method=='GET':
                        students=db.execute('SELECT * FROM students'+(' WHERE id=?' if user['role']=='Student' else ''), (user['student'],) if user['role']=='Student' else ()).fetchall()
                        courses=db.execute('SELECT * FROM courses'+(' WHERE faculty=?' if user['role']=='Faculty' else ''),(user['username'],) if user['role']=='Faculty' else ()).fetchall()
                        return self.send(200,{'students':[dict(x) for x in students],'courses':[dict(x) for x in courses]})
                    if route=='/api/students' and method=='POST':
                        if user['role']!='Admin':raise Problem(403,'Admin required')
                        sid=data.get('id',''); name=data.get('name','').strip()
                        if not isinstance(sid,str) or not 1<=len(sid)<=20 or not sid.strip() or not name:raise Problem(400,'ID must have 1–20 characters; name required')
                        db.execute('INSERT INTO students VALUES(?,?)',(sid,name));return self.send(201,{'message':'Student created'})
                    if route=='/api/courses' and method=='POST':
                        if user['role']!='Admin':raise Problem(403,'Admin required')
                        cid=data.get('id','').strip();name=data.get('name','').strip();faculty=data.get('faculty','')
                        if not cid or not name or not db.execute("SELECT 1 FROM users WHERE username=? AND role='Faculty'",(faculty,)).fetchone():raise Problem(400,'Course ID, name and valid faculty required')
                        db.execute('INSERT INTO courses VALUES(?,?,?)',(cid,name,faculty));return self.send(201,{'message':'Course created'})
                    if route=='/api/enroll' and method=='POST':
                        if user['role']!='Admin':raise Problem(403,'Admin required')
                        if not db.execute('SELECT 1 FROM students WHERE id=?',(data.get('student'),)).fetchone():raise Problem(400,'Unknown student')
                        course_access(data.get('course'));db.execute('INSERT INTO enrollments VALUES(?,?)',(data['student'],data['course']));return self.send(201,{'message':'Student enrolled'})
                    if route in ['/api/attendance','/api/transition'] and method=='POST':
                        student,course,day=(data.get(k,'') for k in ['student','course','day']);course_access(course,True)
                        try: parsed=date.fromisoformat(day)
                        except (ValueError,TypeError):raise Problem(400,'Invalid date')
                        if parsed>date.today():raise Problem(400,'Future date denied')
                        if not db.execute('SELECT 1 FROM enrollments WHERE student=? AND course=?',(student,course)).fetchone():raise Problem(400,'Student not enrolled')
                        record=db.execute('SELECT * FROM attendance WHERE student=? AND course=? AND day=?',(student,course,day)).fetchone()
                        if route=='/api/attendance':
                            if data.get('status') not in ['Present','Absent']:raise Problem(400,'Present or Absent required')
                            if record:
                                if record['state']!='Draft':raise Problem(409,'Only Draft records can be edited')
                                if not data.get('edit'):raise Problem(409,'Duplicate attendance; use Edit draft')
                                db.execute('UPDATE attendance SET status=? WHERE student=? AND course=? AND day=?',(data['status'],student,course,day))
                            else:db.execute('INSERT INTO attendance VALUES(?,?,?,?,?)',(student,course,day,data['status'],'Draft'))
                            return self.send(200,{'message':'Attendance saved'})
                        if not record:raise Problem(404,'Record not found')
                        action=data.get('action');state=record['state'];target=None
                        if action=='submit' and state=='Draft':target='Submitted'
                        if action=='lock' and state=='Submitted':target='Locked'
                        if action=='reopen' and state=='Locked' and user['role']=='Admin':target='Draft'
                        if not target:raise Problem(403,'Transition denied')
                        db.execute('UPDATE attendance SET state=? WHERE student=? AND course=? AND day=?',(target,student,course,day));return self.send(200,{'message':target})
                    if route in ['/api/report','/api/export'] and method=='GET':
                        course=query.get('course','CSE101');course_access(course)
                        student=query.get('student','')
                        if user['role']=='Student':
                            if student and student!=user['student']:raise Problem(403,'Only your own records are available')
                            student=user['student']
                        start=query.get('start','0001-01-01');end=query.get('end','9999-12-31')
                        try:
                            if date.fromisoformat(start)>date.fromisoformat(end):raise ValueError()
                        except ValueError:raise Problem(400,'Invalid date range')
                        records=[dict(x) for x in db.execute('SELECT * FROM attendance WHERE course=? AND day BETWEEN ? AND ?'+(' AND student=?' if student else '')+' ORDER BY day,student',(course,start,end,student) if student else (course,start,end))]
                        ids=[student] if student else [x[0] for x in db.execute('SELECT student FROM enrollments WHERE course=? ORDER BY student',(course,))]
                        summary=[]
                        for sid in ids:
                            selected=[x for x in records if x['student']==sid];total=len(selected);present=sum(x['status']=='Present' for x in selected)
                            summary.append({'student':sid,'present':present,'total':total,'percentage':percentage(present,total),'eligible':eligible(present,total)})
                        if route=='/api/export':
                            stream=io.StringIO();w=csv.DictWriter(stream,fieldnames=['student','course','day','status','state']);w.writeheader();w.writerows(records)
                            return self.send(200,stream.getvalue(),'text/csv')
                        return self.send(200,{'records':records,'summary':summary})
                    raise Problem(404,'Not found')
            except Problem as e:self.send(e.status,{'error':e.message})
            except sqlite3.IntegrityError:self.send(409,{'error':'Duplicate record'})
            except (ValueError,TypeError,KeyError,AttributeError):self.send(400,{'error':'Invalid request'})
    return ThreadingHTTPServer(('127.0.0.1',port),Handler)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--port',type=int,default=8000);parser.add_argument('--db',default=str(ROOT/'attendance.sqlite3'));args=parser.parse_args()
    server=make_server(args.db,args.port)
    print(f'Attendance application: http://127.0.0.1:{server.server_port}',flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()

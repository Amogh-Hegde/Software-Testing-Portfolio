from contextlib import closing
import csv,io,json,sqlite3,sys,tempfile,threading,unittest
from datetime import date,timedelta
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.error import HTTPError
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Application'))
from app import make_server
class ApplicationTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.db=str(Path(self.tmp.name)/'test.db');self.server=make_server(self.db,0);self.cookie='';self.today=date.today()
  self.thread=threading.Thread(target=self.server.serve_forever,kwargs={'poll_interval':.01},daemon=True);self.thread.start()
 def tearDown(self):
  self.server.shutdown();self.server.server_close();self.thread.join();self.tmp.cleanup()
 def req(self,path,data=None):
  req=Request(f'http://127.0.0.1:{self.server.server_port}'+path,data=None if data is None else json.dumps(data).encode(),headers={'Cookie':self.cookie,'Content-Type':'application/json'})
  try:r=urlopen(req)
  except HTTPError as e:r=e
  with r:
   if r.headers.get('Set-Cookie'):self.cookie=r.headers['Set-Cookie'].split(';')[0]
   raw=r.read().decode();return r.status,json.loads(raw) if 'application/json' in r.headers['Content-Type'] else raw
 def login(self,user='faculty01'):self.assertEqual(self.req('/api/login',{'username':user,'password':'Demo123!'})[0],200)
 def mark(self,**kw):
  d=dict(student='S001',course='CSE101',day=str(self.today),status='Present');d.update(kw);return self.req('/api/attendance',d)
 def transition(self,action):return self.req('/api/transition',dict(student='S001',course='CSE101',day=str(self.today),action=action))
 def report(self,q=''):return self.req('/api/report?course=CSE101'+q)
 def case(self,n):
  if n<=5:
   user,pw={1:('faculty01','Demo123!'),2:('faculty01','wrong'),3:('unknown','x'),4:('',''),5:('inactive01','Demo123!')}[n]
   self.assertEqual(self.req('/api/login',dict(username=user,password=pw))[0],200 if n==1 else 401)
   self.assertEqual(self.req('/api/me')[0],200 if n==1 else 401)
  elif n in [6,7,12,13,14,15,16,17]:
   self.login('faculty01' if n==7 else 'admin01');sid={12:'',13:'A',14:'A'*20,15:'A'*21,16:'S001'}.get(n,'S004')
   self.assertEqual(self.req('/api/students',dict(id=sid,name='' if n==17 else 'Test'))[0],403 if n==7 else 409 if n==16 else 400 if n in [12,15,17] else 201)
   with closing(sqlite3.connect(self.db)) as db, db:self.assertEqual(db.execute('SELECT COUNT(*) FROM students WHERE id=?',(sid,)).fetchone()[0],1 if n in [6,13,14,16] else 0)
  elif n in [8,9,10,18,19,20,21,22,23,24,25,26,27]:
   self.login('student01' if n==8 else 'faculty01');kw={}
   if n==10:kw['course']='CSE102'
   if n in [18,20]:kw['day']=str(self.today+timedelta(days=-1 if n==18 else 1))
   if n==21:kw['day']='2026-02-30'
   if n in [24,25,26]:kw['status']={24:'Absent',25:'Late',26:''}[n]
   if n==27:kw['student']='S003'
   if n==22:self.assertEqual(self.mark()[0],200)
   self.assertEqual(self.mark(**kw)[0],403 if n in [8,10] else 409 if n==22 else 400 if n in [20,21,25,26,27] else 200)
   with closing(sqlite3.connect(self.db)) as db, db:self.assertEqual(db.execute('SELECT COUNT(*) FROM attendance').fetchone()[0],1 if n in [9,18,19,22,23,24] else 0)
  elif n==11:
   self.login('student01');self.assertEqual(self.report('&student=S002')[0],403)
  elif 28<=n<=34:
   self.login();p,t=[(0,0),(0,20),(14,20),(15,20),(16,20),(20,20),(7499,10000)][n-28]
   with closing(sqlite3.connect(self.db)) as db, db:db.executemany('INSERT INTO attendance VALUES(?,?,?,?,?)',[('S001','CSE101',str(self.today-timedelta(days=i)),'Present' if i<p else 'Absent','Locked') for i in range(t)])
   code,result=self.report('&student=S001');self.assertEqual(code,200);s=result['summary'][0];self.assertEqual((s['present'],s['total']),(p,t));self.assertEqual(s['percentage'],None if not t else p*100/t);self.assertEqual(s['eligible'],t>0 and p*100>=t*75)
  elif 35<=n<=40:
   self.login();self.assertEqual(self.mark()[0],200)
   if n>=37:self.assertEqual(self.transition('submit')[0],200)
   if n>=38:self.assertEqual(self.transition('lock')[0],200)
   if n==39:self.login('admin01')
   code,_=self.mark(status='Absent',edit=True) if n in [35,38] else self.transition('submit' if n==36 else 'lock' if n==37 else 'reopen')
   self.assertEqual(code,409 if n==38 else 403 if n==40 else 200);record=self.report()[1]['records'][0]
   self.assertEqual(record['state'],{35:'Draft',36:'Submitted',37:'Locked',38:'Locked',39:'Draft',40:'Locked'}[n]);self.assertEqual(record['status'],'Absent' if n==35 else 'Present')
  elif n in [41,42]:
   self.login('admin01')
   for course,offset,status in [('CSE101',0,'Present'),('CSE101',7,'Absent'),('CSE101',8,'Present'),('CSE102',0,'Present')]:self.assertEqual(self.mark(student='S003' if course=='CSE102' else 'S001',course=course,day=str(self.today-timedelta(days=offset)),status=status)[0],200)
   q='&start='+str(self.today-timedelta(days=7))+'&end='+str(self.today);code,result=self.report(q);self.assertEqual(code,200);self.assertEqual(len(result['records']),2);self.assertEqual(result['summary'][0]['percentage'],50)
   if n==42:
    code,text=self.req('/api/export?course=CSE101'+q);self.assertEqual(code,200);self.assertEqual(list(csv.DictReader(io.StringIO(text))),result['records'])
  elif n==43:
   self.login();old=self.cookie;self.assertEqual(self.req('/api/logout',{})[0],200);self.cookie=old;self.assertEqual(self.report()[0],401);self.assertEqual(self.mark()[0],401)
for number in range(1,44):
 def test(self,n=number):self.case(n)
 setattr(ApplicationTests,f'test_TC_{number:03}',test)
if __name__=='__main__':unittest.main()

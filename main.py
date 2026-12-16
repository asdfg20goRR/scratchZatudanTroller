import scratchattach as sa
import time
import random
from spam import spam
from project import project
import argparse
import threading 
prs = argparse.ArgumentParser()
import threading
import ctypes

class KThread(threading.Thread):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._run = self.run
        self.run = self.set_id_and_run

    def set_id_and_run(self):
        self.id = threading.get_native_id()
        self._run()

    def get_id(self):
        return self.id
        
    def raise_exception(self):
        res = ctypes.pythonapi.PyThreadState_SetAsyncExc(
            ctypes.c_long(self.get_id()), 
            ctypes.py_object(SystemExit)
        )
        if res > 1:
            ctypes.pythonapi.PyThreadState_SetAsyncExc(
                ctypes.c_long(self.get_id()), 
                0
            )
            print('Failure in raising exception')

prs.add_argument("-n","--name",type=str,default="",help="使用するユーザー名")
prs.add_argument("-p","--pwrd",type=str,default="",help="使用するユーザーのパスワード")
prs.add_argument("-m","--string",type=str,help="Troll文字列。スパ防は$")
prs.add_argument("-d","--id",type=int,default=52220053,help="Trollするスタジオの数字ID。デフォルトはるる雑x1")
prs.add_argument("-t","--timeout",type=int,default=10,help="タイムアウト")
at = prs.parse_args()
sp4m = KThread(target=spam,kwargs={"name":at.name,"pwrd":at.pwrd,"mm":at.string,"id":at.id,"to":at.timeout})
pjsp4m = KThread(target=project,kwargs={"name":at.name,"pwrd":at.pwrd,"id":at.id,"to":at.timeout})
sp4m.start()
pjsp4m.start()
sp4m.join()
pjsp4m.join()
import scratchattach as sa
import time
import random
from spam import spam
from project import project
import argparse
import threading 
prs = argparse.ArgumentParser()
prs.add_argument("-n","--name",type=str,default="",help="使用するユーザー名")
prs.add_argument("-p","--pwrd",type=str,default="",help="使用するユーザーのパスワード")
prs.add_argument("-m","--string",type=str,help="Troll文字列。スパ防は$")
prs.add_argument("-d","--id",type=int,default=52220053,help="Trollするスタジオの数字ID。デフォルトはるる雑x1")
prs.add_argument("-t","--timeout",type=int,default=10,help="タイムアウト")
at = prs.parse_args()
sp4m = threading.Thread(target=spam,kwargs={"name":at.name,"pwrd":at.pwrd,"mm":at.string,"id":at.id,"to":at.timeout})
pjsp4m = threading.Thread(target=project,kwargs={"name":at.name,"pwrd":at.pwrd,"id":at.id,"to":at.timeout})
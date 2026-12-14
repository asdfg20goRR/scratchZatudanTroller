import scratchattach as sa
import argparse
import time
import random
prs = argparse.ArgumentParser()
prs.add_argument("-n","--name",type=str,default="",help="使用するユーザー名")
prs.add_argument("-p","--pwrd",type=str,default="",help="使用するユーザーのパスワード")
prs.add_argument("-m","--string",type=str,help="Troll文字列。スパ防は$")
prs.add_argument("-d","--id",type=int,default=52220053,help="Trollするスタジオの数字ID。デフォルトはるる雑x1")
dfsdf = prs.parse_args()
session = sa.login(dfsdf.name,dfsdf.pwrd)
psd = session.connect_studio(studio_id=dfsdf.id)
while 1:
    mjrt = dfsdf.string.replace("$",str(random.randint(1,9)))
    psd.post_comment(mjrt)
    time.sleep(10)
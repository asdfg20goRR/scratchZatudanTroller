import scratchattach as sa
import time
import random
def spam(name,pwrd,mm,id):
    session = sa.login(name,pwrd)
    psd = session.connect_studio(studio_id=id)
    while 1:
        mjrt = mm.replace("$",str(random.randint(1,9)))
        psd.post_comment(mjrt)
        print(f"spam {mjrt} to {psd.title}")
        time.sleep(10)
        
if __name__ == "__main__":
    import argparse
    prs = argparse.ArgumentParser()
    prs.add_argument("-n","--name",type=str,default="",help="使用するユーザー名")
    prs.add_argument("-p","--pwrd",type=str,default="",help="使用するユーザーのパスワード")
    prs.add_argument("-m","--string",type=str,help="Troll文字列。スパ防は$")
    prs.add_argument("-d","--id",type=int,default=52220053,help="Trollするスタジオの数字ID。デフォルトはるる雑x1")
    at = prs.parse_args()
    spam(at.name,at.pwrd,at.string,at.id)        
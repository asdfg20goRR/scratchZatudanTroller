import scratchattach as sa
import time
import random
class RetokasuException(Exception):
    pass
def spam(name,pwrd,mm,id,to):
    if name == "retory-game" or name == "--HARO_MUSIC--" or name == "--HARO_WORLD--": 
        raise RetokasuException("レトカスは使えません")
    session = sa.login(name,pwrd)
    psd = session.connect_studio(studio_id=id)   
    while 1:       
        mjrt = mm.replace("$",str(random.randint(100000,999999)))
        try:
            psd.post_comment(mjrt)
        except Exception as r:
            print("Error:")
            raise r
        print(f"sp4mming {psd.title} with timeout {to} => {mjrt}")         
        time.sleep(to)
        
if __name__ == "__main__":
    import argparse
    prs = argparse.ArgumentParser()
    prs.add_argument("-n","--name",type=str,default="",help="使用するユーザー名")
    prs.add_argument("-p","--pwrd",type=str,default="",help="使用するユーザーのパスワード")
    prs.add_argument("-m","--string",type=str,help="Troll文字列。スパ防は$")
    prs.add_argument("-d","--id",type=int,default=52220053,help="Trollするスタジオの数字ID。デフォルトはるる雑x1")
    prs.add_argument("-t","--timeout",type=int,default=10,help="タイムアウト")
    at = prs.parse_args()
    spam(at.name,at.pwrd,at.string,at.id,at.timeout)        
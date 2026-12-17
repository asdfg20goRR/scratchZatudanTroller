import scratchattach as sa
import random,time,string
class RetokasuException(Exception):
    pass
def project(name,pwrd,id,to):
    if name == "retory-game" or name == "--HARO_MUSIC--" or name == "--HARO_WORLD--" or name == "jikuGJ-LOVE": 
        raise RetokasuException("レトカスは使えません")    
    session = sa.login(name,pwrd)
    psd = session.connect_studio(studio_id=id)
    while 1:
        chars = string.ascii_letters + string.digits
        dfs = "".join(random.choices(chars, k=20))
        dsfdse = session.create_project(title=dfs)
        dsfdse.share()
        psd.add_project(project_id=str(id))
        print(f"adding projiect {dsfdse.title} to {psd.title} with timeout {to}")
        time.sleep(to)
        
if __name__ == "__main__":
    import argparse
    prs = argparse.ArgumentParser()
    prs.add_argument("-n","--name",type=str,default="",help="使用するユーザー名")
    prs.add_argument("-p","--pwrd",type=str,default="",help="使用するユーザーのパスワード")
    prs.add_argument("-d","--id",type=int,default=52220053,help="Trollするスタジオの数字ID。デフォルトはるる雑x1")
    prs.add_argument("-t","--timeout",type=int,default=10,help="タイムアウト")
    at = prs.parse_args()
    project(at.name,at.pwrd,at.id,at.timeout)

import sys
# a

from spam import spam
from project import project
import argparse
import multiprocessing as mp
from pynput import keyboard
if __name__ == "__main__":
    pass

    prs = argparse.ArgumentParser()

    prs.add_argument("-n","--name",type=str,default="",help="使用するユーザー名")
    prs.add_argument("-p","--pwrd",type=str,default="",help="使用するユーザーのパスワード")
    prs.add_argument("-m","--string",type=str,help="Troll文字列。スパ防は$")
    prs.add_argument("-d","--id",type=int,default=52220053,help="Trollするスタジオの数字ID。デフォルトはるる雑x1")
    prs.add_argument("-t","--timeout",type=int,default=10,help="タイムアウト")
    prs.add_argument("-r","--project",type=bool,default=True,help="project無効のフラグ。デフォルトはTrue")
    at = prs.parse_args()

    sp4m = mp.Process(target=spam,kwargs={"name":at.name,"pwrd":at.pwrd,"mm":at.string,"id":at.id,"to":at.timeout})
    if at.project:
        # pjsp4m = mp.Process(target=project,kwargs={"name":at.name,"pwrd":at.pwrd,"id":at.id,"to":at.timeout})
        pass
    print("Escで強制終了")
    sp4m.start()
    if at.project:
        # pjsp4m.start()
        pass

    controller = keyboard.Controller()
    def stop(key):
        if key == keyboard.Key.esc:
            sp4m.terminate()
            if at.project:
                # pjsp4m.terminate()
                pass
            sys.exit(0)

    with keyboard.Listener(on_press=stop) as listener:
        listener.join()    
import scratchattach as sa
import time
import random
def spam(name,pwrd,mm,id):
    session = sa.login(name,pwrd)
    psd = session.connect_studio(studio_id=id)
    while 1:
        mjrt = mm.replace("$",str(random.randint(1,9)))
        psd.post_comment(mjrt)
        time.sleep(10)
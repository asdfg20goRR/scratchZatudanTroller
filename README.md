# 雑談スタを撲滅しよう！
本来ならばScratchは子供向けのプログラミングプラットフォームですが、雑談スタはScratchの本来の意義から逸脱してScratchをSNSとして使っています。これは聞き捨てならないことです。

そこで私はこのツールを制作しました。主な機能は

・スタジオID指定でスパム

・アカウント自動生成(TODO)

・作品自動生成/追加(TODO)

です。

## 主な使い方
Pythonがシステムに入っている場合は
```
git clone https://github.com/asdfg20goRR/scratchZatudanTroller.git && cd scratchZatudanTroller
python main.py -d 荒らすスタジオの数値ID(デフォルトはるる雑x1) -m "IM TROLLING THIS STUDIO! :D
JOIN THE HUGE TROLL SERVER! [$] -n 使用するユーザー名 -p 使用するパスワード -t 12 
# New Scratcherはタイムアウト60秒推奨
```
です。
## 機能紹介
機能を紹介します。
### スパム
まず一番の機能はスパムです。
```
while 1:       
    mjrt = mm.replace("$",str(random.randint(100000,999999)))
    try:
        psd.post_comment(mjrt)
    except Exception as r:
        print("Error:")
        raise r
    print(f"sp4mming {psd.title} with timeout {to} => {mjrt}")         
    time.sleep(to)
```

### アカウント大量作成
BANされた時の次の駒です。
アカウント大量作成は将来的にhttps://api.scratch.mit.edu/ (WebのAPI)から行おうと思っています。
### プロジェクト大量追加
これは以外と簡単です。
```
while 1:
    chars = string.ascii_letters + string.digits
    dfs = "".join(random.choices(chars, k=20))
    dsfdse = session.create_project(title=dfs)
    dsfdse.share()
    psd.add_project(str(dsfdse.id))
    print(f"adding projiect {dsfdse.title} to {psd.title} with timeout {to}")
    time.sleep(to)
```

## メイン
メインはprojectとspam両方動かすためにmultiprocessingを使っています。
終了方法が見つからなかったのでpynputも使います。
```
    sp4m = mp.Process(target=spam,kwargs={"name":at.name,"pwrd":at.pwrd,"mm":at.string,"id":at.id,"to":at.timeout})
    if at.no_project:
        pjsp4m = mp.Process(target=project,kwargs={"name":at.name,"pwrd":at.pwrd,"id":at.id,"to":at.timeout})
    print("Escで強制終了")
    sp4m.start()
    if at.no_project:
        pjsp4m.start()

    controller = keyboard.Controller()
    def stop(key):
        if key == keyboard.Key.esc:
            sp4m.terminate()
            if at.no_project:
                pjsp4m.terminate()
            sys.exit(0)

    with keyboard.Listener(on_press=stop) as listener:
        listener.join()    

```
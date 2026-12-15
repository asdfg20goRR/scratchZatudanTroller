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
JOIN THE HUGE TROLL SERVER! [$$$$]"
```
です。
## 機能紹介
機能を紹介します。
### スパム
まず一番の機能はスパムです。
```
prs.add_argument("-n","--name",type=str,default="",help="使用するユーザー名")
prs.add_argument("-p","--pwrd",type=str,default="",help="使用するユーザーのパスワード")
prs.add_argument("-m","--string",type=str,help="Troll文字列。スパ防は$")
prs.add_argument("-d","--id",type=int,default=52220053,help="Trollするスタジオの数字ID。デフォルトはるる雑x1")
prs.add_argument("-t","--timeout",type=int,default=10,help="タイムアウト")
while 1:
    mjrt = dfsdf.string.replace("$",str(random.randint(1,9)))
    psd.post_comment(mjrt)
    time.sleep(to)
```
ちなみにミニ難読化をしています。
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


from douyin_automation import DouyinAutomation

app_path = r"D:\软件\douyin\douyin.exe"

douyin = DouyinAutomation(
    app_path=app_path
)

douyin.launch_and_prepare()

douyin.search_keyword(
    "洗衣凝珠"
)
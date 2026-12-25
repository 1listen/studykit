from streamlit.testing.v1 import AppTest
at = AppTest.from_file("app.py", default_timeout=90).run()
print("initial:", [e.value for e in at.exception])
for page in ["🔐 摩斯密码", "📊 文本统计", "🎯 综测计算", "📐 单位换算"]:
    at.radio(key="nav").set_value(page).run()
    print(page, "->", [e.value for e in at.exception], "| sub:", [s.value for s in at.subheader])
    if page == "🔐 摩斯密码":
        print("   morse out:", at.markdown[-2].value[:120] if len(at.markdown)>1 else "")
    if page == "📐 单位换算":
        print("   metrics/selects ok, result:", at.markdown[-2].value[:100])

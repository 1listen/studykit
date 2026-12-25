import re
from collections import Counter

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="学习工具箱 StudyKit",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .main .block-container {padding-top: 2rem; max-width: 1150px;}
    .hero {
        background: linear-gradient(120deg, #1f4037 0%, #2c7744 55%, #99f2c8 140%);
        padding: 26px 30px;
        border-radius: 18px;
        color: #ffffff;
        margin-bottom: 22px;
    }
    .hero h1 {margin: 0 0 6px 0; font-size: 30px; letter-spacing: 1px;}
    .hero p {margin: 0; opacity: .88; font-size: 15px;}
    .card {
        background: #ffffff;
        border: 1px solid #e8ecef;
        border-radius: 14px;
        padding: 18px 20px;
        height: 100%;
        box-shadow: 0 2px 10px rgba(20, 40, 30, .05);
    }
    .card h4 {margin: 0 0 8px 0; color: #1f4037;}
    .card p {margin: 0; color: #5b6b62; font-size: 14px; line-height: 1.65;}
    .result-box {
        background: #f2fbf6;
        border-left: 4px solid #2c7744;
        border-radius: 10px;
        padding: 16px 18px;
        font-size: 17px;
        word-break: break-all;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

MORSE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
    ".": ".-.-.-", ",": "--..--", "?": "..--..", "!": "-.-.--", "/": "-..-.",
    "(": "-.--.", ")": "-.--.-", "&": ".-...", ":": "---...", "=": "-...-",
    "+": ".-.-.", "-": "-....-", '"': ".-..-.", "'": ".----.", "@": ".--.-.",
}
MORSE_REV = {v: k for k, v in MORSE.items()}

GPA_TABLE = [
    (90, 4.0), (85, 3.7), (82, 3.3), (78, 3.0), (75, 2.7),
    (72, 2.3), (68, 2.0), (64, 1.5), (60, 1.0), (0, 0.0),
]


def text_to_morse(text: str) -> str:
    words = []
    for word in text.upper().split():
        letters = [MORSE.get(ch, "") for ch in word]
        words.append(" ".join(x for x in letters if x))
    return " / ".join(w for w in words if w)


def morse_to_text(code: str) -> str:
    words = re.split(r"\s*/\s*", code.strip())
    out = []
    for word in words:
        letters = [MORSE_REV.get(x, "") for x in word.split()]
        out.append("".join(letters))
    return " ".join(w for w in out if w)


def score_to_gpa(score: float) -> float:
    for low, gpa in GPA_TABLE:
        if score >= low:
            return gpa
    return 0.0


def page_home():
    st.markdown(
        """
        <div class="hero">
            <h1>学习工具箱 StudyKit</h1>
            <p>一个用 Streamlit 构建、部署在 Streamlit Community Cloud 上的轻量学习工具集。</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    cols = st.columns(3)
    cards = [
        ("🔐 摩斯密码", "中英文与摩斯电码双向转换，支持字母、数字与常用标点，单词以 / 分隔。"),
        ("📊 文本统计", "统计字数、词数、唯一词与阅读时长，输出高频词排行并支持导出 CSV。"),
        ("🎯 综测计算", "按课程学分加权计算平均分与 4.0 制 GPA，适合学期成绩复盘。"),
        ("📐 单位换算", "长度、重量、温度、数据存储四类常用单位即时换算。"),
        ("⚡ 纯前端", "所有计算在你的浏览器会话内完成，不上传、不留存任何数据。"),
        ("☁️ 云端部署", "代码托管于 GitHub，由 Streamlit Community Cloud 自动构建与更新。"),
    ]
    for i, (title, desc) in enumerate(cards):
        with cols[i % 3]:
            st.markdown(
                f'<div class="card"><h4>{title}</h4><p>{desc}</p></div>',
                unsafe_allow_html=True,
            )
            st.write("")
    st.divider()
    st.caption("从左侧边栏选择工具开始使用 · Made with Streamlit")


def page_morse():
    st.subheader("🔐 摩斯密码转换")
    st.caption("字母之间用空格分隔，单词之间用 / 分隔。")
    mode = st.radio("转换方向", ["文字 → 摩斯", "摩斯 → 文字"], horizontal=True)

    if mode == "文字 → 摩斯":
        text = st.text_area("输入文字", "SOS hello world", height=120)
        if text.strip():
            result = text_to_morse(text)
            st.markdown(f'<div class="result-box">{result}</div>', unsafe_allow_html=True)
            st.download_button("下载结果", result, file_name="morse.txt")
        else:
            st.info("请输入要转换的文字。")
    else:
        code = st.text_area(
            "输入摩斯电码", "... --- ... / .... . .-.. .-.. ---", height=120
        )
        if code.strip():
            result = morse_to_text(code)
            st.markdown(f'<div class="result-box">{result}</div>', unsafe_allow_html=True)
            st.download_button("下载结果", result, file_name="text.txt")
        else:
            st.info("请输入用空格与 / 分隔的摩斯电码。")

    with st.expander("查看摩斯电码对照表"):
        cols = st.columns(6)
        for i, (ch, code) in enumerate(MORSE.items()):
            cols[i % 6].code(f"{ch}  {code}", language=None)


def page_text_stats():
    st.subheader("📊 文本统计与词频分析")
    text = st.text_area(
        "粘贴一段英文或中文文本",
        "Reading makes a full man; conference a ready man; and writing an exact man.",
        height=220,
    )

    if not text.strip():
        st.info("请输入文本后查看统计结果。")
        return

    chars = len(text)
    chars_no_space = len(re.sub(r"\s", "", text))
    lines = len([x for x in text.splitlines() if x.strip()])
    words = re.findall(r"[A-Za-z']+|[\u4e00-\u9fff]", text)
    unique = len(set(w.lower() for w in words))
    minutes = max(1, round(len(words) / 200))

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("字符数", f"{chars:,}", f"不含空格 {chars_no_space:,}")
    c2.metric("词数", f"{len(words):,}")
    c3.metric("唯一词", f"{unique:,}")
    c4.metric("非空行数", f"{lines}", f"约 {minutes} 分钟读完")

    st.divider()
    stop = {
        "the", "a", "an", "and", "of", "to", "in", "is", "it", "that",
        "was", "for", "on", "as", "with", "his", "her", "he", "she",
        "but", "not", "you", "i", "are", "be", "this", "at", "by",
    }
    tokens = [w.lower() for w in words if len(w) > 1 and w.lower() not in stop]
    if tokens:
        counter = Counter(tokens)
        top = pd.DataFrame(counter.most_common(10), columns=["词语", "出现次数"])
        left, right = st.columns([1.15, 1])
        with left:
            st.markdown("**高频词 TOP 10**")
            st.bar_chart(top.set_index("词语"))
        with right:
            st.markdown("**明细**")
            st.dataframe(top, width="stretch", hide_index=True)
        st.download_button(
            "导出词频 CSV",
            top.to_csv(index=False).encode("utf-8-sig"),
            file_name="word_freq.csv",
            mime="text/csv",
        )
    else:
        st.warning("没有可用于统计的有效词（已过滤单字符与常用停用词）。")


def page_gpa():
    st.subheader("🎯 综测 / GPA 加权计算")
    st.caption("直接编辑表格：新增行请在最后一行下方点击，删除行可选中后按 Delete。")

    default = pd.DataFrame(
        [
            {"课程": "高等数学", "学分": 5.0, "成绩": 88.0},
            {"课程": "线性代数", "学分": 3.0, "成绩": 91.0},
            {"课程": "大学英语", "学分": 4.0, "成绩": 85.0},
            {"课程": "程序设计", "学分": 3.5, "成绩": 93.0},
        ]
    )
    edited = st.data_editor(
        default,
        num_rows="dynamic",
        width="stretch",
        column_config={
            "课程": st.column_config.TextColumn("课程", width="medium"),
            "学分": st.column_config.NumberColumn("学分", min_value=0.0, max_value=20.0, step=0.5, format="%.1f"),
            "成绩": st.column_config.NumberColumn("成绩", min_value=0.0, max_value=100.0, step=1.0, format="%.0f"),
        },
    )

    df = edited.dropna(subset=["学分", "成绩"])
    df = df[(df["学分"] > 0) & (df["成绩"] >= 0) & (df["成绩"] <= 100)]

    if df.empty:
        st.info("请至少填写一门课程的学分与成绩。")
        return

    total_credit = float(df["学分"].sum())
    weighted = float((df["学分"] * df["成绩"]).sum()) / total_credit
    gpas = df["成绩"].apply(score_to_gpa)
    gpa = float((df["学分"] * gpas).sum()) / total_credit
    best = df.loc[df["成绩"].idxmax()]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("总学分", f"{total_credit:g}")
    c2.metric("加权平均分", f"{weighted:.2f}")
    c3.metric("GPA (4.0)", f"{gpa:.2f}")
    c4.metric("最高分课程", str(best["课程"]), f"{best['成绩']:.0f} 分")

    st.progress(min(weighted / 100, 1.0), text=f"加权平均分 {weighted:.1f} / 100")

    chart_df = df.set_index("课程")[["成绩"]]
    st.bar_chart(chart_df)


UNITS = {
    "长度": {
        "米": 1.0, "千米": 1000.0, "厘米": 0.01, "毫米": 0.001,
        "英寸": 0.0254, "英尺": 0.3048, "英里": 1609.344, "海里": 1852.0,
    },
    "重量": {
        "千克": 1.0, "克": 0.001, "吨": 1000.0, "毫克": 1e-6,
        "磅": 0.45359237, "盎司": 0.028349523125, "斤": 0.5,
    },
    "数据存储": {
        "字节 B": 1.0, "千字节 KB": 1024.0, "兆字节 MB": 1024.0 ** 2,
        "吉字节 GB": 1024.0 ** 3, "太字节 TB": 1024.0 ** 4,
    },
}
TEMPS = ["摄氏度 °C", "华氏度 °F", "开尔文 K"]


def convert_temp(value: float, src: str, dst: str) -> float:
    if src == dst:
        return value
    celsius = value
    if src == "华氏度 °F":
        celsius = (value - 32) * 5 / 9
    elif src == "开尔文 K":
        celsius = value - 273.15
    if dst == "摄氏度 °C":
        return celsius
    if dst == "华氏度 °F":
        return celsius * 9 / 5 + 32
    return celsius + 273.15


def page_units():
    st.subheader("📐 单位换算")
    category = st.selectbox("换算类别", ["长度", "重量", "温度", "数据存储"])

    col1, col2, col3 = st.columns([1.1, 1, 1])
    value = col1.number_input("数值", value=1.0, format="%.4f")

    if category == "温度":
        src = col2.selectbox("从", TEMPS, index=0)
        dst = col3.selectbox("到", TEMPS, index=1)
        result = convert_temp(value, src, dst)
        st.markdown(
            f'<div class="result-box">{value:g} {src} = <b>{result:,.4f}</b> {dst}</div>',
            unsafe_allow_html=True,
        )
        return

    table = UNITS[category]
    names = list(table.keys())
    src = col2.selectbox("从", names, index=0)
    dst = col3.selectbox("到", names, index=min(1, len(names) - 1))
    result = value * table[src] / table[dst]
    st.markdown(
        f'<div class="result-box">{value:g} {src} = <b>{result:,.6g}</b> {dst}</div>',
        unsafe_allow_html=True,
    )
    with st.expander("全部单位快速对照"):
        rows = [{"单位": n, f"{value:g} {src} 等于": value * table[src] / f} for n, f in table.items()]
        st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)


PAGES = {
    "🏠 首页": page_home,
    "🔐 摩斯密码": page_morse,
    "📊 文本统计": page_text_stats,
    "🎯 综测计算": page_gpa,
    "📐 单位换算": page_units,
}


def main():
    with st.sidebar:
        st.markdown("### 📚 学习工具箱")
        st.caption("StudyKit · Streamlit 单页多工具应用")
        choice = st.radio(
            "选择工具", list(PAGES.keys()), label_visibility="collapsed", key="nav"
        )
        st.divider()
        st.caption("数据仅在当前会话内计算，不会上传或存储。")
        st.caption("v1.0 · 部署于 Streamlit Community Cloud")

    PAGES[choice]()


if __name__ == "__main__":
    main()

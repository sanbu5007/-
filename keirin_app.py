import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# スコア計算関数
def calc_score(row):
    score = 0
    if "脚質" in row:
        if row["脚質"] == "逃げ":
            score += 3
        elif row["脚質"] == "差し":
            score += 0
    if "並び位置" in row:
        if row["並び位置"] == "番手":
            score += 2
    return score

# タイトル
st.title("競輪予想アプリ 🚴‍♂️")

# CSV読み込み
try:
    past_df = pd.read_csv("past_data.csv", encoding="utf-8")
    past_df.columns = past_df.columns.str.strip()

    # スコア計算
    past_df["展開スコア"] = past_df.apply(calc_score, axis=1)

    # 表示
    st.subheader("過去データと展開スコア")
    st.dataframe(past_df)

    # グラフ描画
    st.subheader("展開スコアのグラフ")
    fig, ax = plt.subplots()
    ax.plot(past_df["id"], past_df["展開スコア"], marker="o", linestyle="-", color="blue")
    ax.set_xlabel("ID")
    ax.set_ylabel("展開スコア")
    ax.set_title("脚質・並び位置による展開スコア")
    st.pyplot(fig)

except Exception as e:
    st.error(f"エラーが発生しました: {e}")


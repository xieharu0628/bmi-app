import streamlit as st
# タイトル
st.title("🥊 キックボクサー＆アスリート専用：プロテイン計算機")
st.write("日々のトレーニング内容に合わせて、筋肉を維持し、ベストな体調を保つためのタンパク質量を算出します。")
# 入力フォーム
weight = st.number_input("今の体重 (kg) を入力してください", min_value=30.0, max_value=150.0, value=65.0, step=0.1)
# トレーニング内容の選択（より具体的に4項目）
intensity_type = st.selectbox(
   "今日のトレーニング内容は？",
   [
       "休息日（体を休める日）",
       "有酸素運動（ランニング 5〜10km など）",
       "技術練習（シャドー・ミット打ち・対人練習）",
       "ハードな追い込み（スパーリング・激しい走り込み）"
   ]
)
# 強度倍率の設定
if intensity_type == "休息日（体を休める日）":
   multiplier = 1.2
elif intensity_type == "有酸素運動（ランニング 5〜10km など）":
   multiplier = 1.5
elif intensity_type == "技術練習（シャドー・ミット打ち・対人練習）":
   multiplier = 1.8
else:
   multiplier = 2.2  # 激しい練習用
# 計算
protein_goal = weight * multiplier
st.divider()
# 結果表示
st.header(f"今日の目標タンパク質量: {protein_goal:.1f} g")
st.info(f"メニュー：{intensity_type} \n\n計算根拠：体重 {weight}kg × 強度倍率 {multiplier}")
# 具体的な目安
st.subheader("💡 1日の摂取目安（どれか一つで摂る場合の量）")
col1, col2 = st.columns(2)
with col1:
   st.write("🍗 **鶏むね肉（皮なし）**なら")
   st.write(f"約 {(protein_goal / 23 * 100):.0f} g")
   st.write("🥚 **卵（Lサイズ）**なら")
   st.write(f"約 {(protein_goal / 7):.1f} 個")
with col2:
   st.write("🥛 **プロテイン（1杯20g）**なら")
   st.write(f"約 {(protein_goal / 20):.1f} 杯分")
   st.write("🥣 **ギリシャヨーグルト**なら")
   st.write(f"約 {(protein_goal / 10):.1f} 個")
st.warning("⚠️ アドバイス：一度に吸収できる量は限られています。3〜5回に分けてこまめに摂取しましょう！")
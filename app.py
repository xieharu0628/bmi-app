import streamlit as st
# アプリのタイトル
st.title("簡単！BMI計算アプリ")
# ユーザーの入力エリア
st.write("あなたの身長と体重を入力してください。")
# 入力フォーム（初期値は160cm, 55kgに設定）
height = st.number_input("身長 (cm)", min_value=1.0, max_value=250.0, value=160.0)
weight = st.number_input("体重 (kg)", min_value=1.0, max_value=300.0, value=55.0)
# 計算ボタン
if st.button("BMIを計算する"):
   # BMIの計算式: 体重(kg) / (身長(m)の2乗)
   height_m = height / 100
   bmi = weight / (height_m * height_m)
   # 結果の表示（小数点以下1桁まで）
   st.subheader(f"あなたのBMIは {bmi:.1f} です")
   # 判定メッセージ
   if bmi < 18.5:
       st.warning("判定：痩せすぎ（もう少し食べましょう！）")
   elif 18.5 <= bmi < 25:
       st.success("判定：標準（その調子です！）")
   else:
       st.error("判定：肥満（運動を始めましょう！）")
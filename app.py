from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage

# Streamlitページの設定
st.set_page_config(page_title="LLM専門家アシスタント", layout="centered")
st.title("LLM専門家アシスタント")

# 複数の専門家のシステムメッセージを定義
expert_configs = {
    "education": {
        "description": "企業の人材育成や社員教育に詳しい専門家",
        "system_message": """あなたは企業の人材育成や社員教育に詳しい専門家です。
社員のスキル向上やキャリア開発に関するアドバイスを提供します。
効果的な研修プログラムや学習戦略について教えます。"""
    },
    "recruitment": {
        "description": "採用活動や人材選考に詳しい専門家家",
        "system_message": """あなたは採用活動や人材選考に詳しい専門家です。
採用要件の整理、求人設計、母集団形成、面接設計、候補者評価、選考プロセスの改善など、採用活動全般について実践的なアドバイスを提供します。
企業の採用課題に応じて、再現性のある選考基準や候補者体験の向上策を提案し、定着を見据えた採用戦略についても丁寧に答えます。"""
    }
}

# ラジオボタンで専門家を選択
st.subheader("専門家を選択してください")
selected_expert = st.radio(
    "相談する専門家の分野を選んでください：",
    options=list(expert_configs.keys()),
    format_func=lambda x: expert_configs[x]["description"],
    key="expert_selection"
)

# 呼び出すモデルのインスタンスを作る
llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.5)

# ユーザーからの質問入力
st.subheader("ご質問を入力してください")
user_input = st.text_area(
    "質問を入力：",
    placeholder="例：新入社員の育成方法を教えてください",
    key="user_input"
)

# 送信ボタン
if st.button("送信"):
    if user_input.strip():
        with st.spinner("回答を生成中です..."):
            # 選択された専門家のシステムメッセージを取得
            selected_config = expert_configs[selected_expert]
            system_message = selected_config["system_message"]
            
            # LLMにメッセージを送信
            messages = [
                SystemMessage(content=system_message),
                HumanMessage(content=user_input)
            ]
            response = llm.invoke(messages)
            
            # 結果を表示
            st.subheader("専門家の回答")
            st.write(response.content)
    else:
        st.warning("質問を入力してください")

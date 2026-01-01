#app.py
import streamlit as st
from logic import check_answer,get_initial_tables
from problems import PROBLEMS

icon = 'https://www.svgrepo.com/show/331760/sql-database-generic.svg'
st.set_page_config(
    page_title="SQLeaning",
    page_icon=icon,
)
st.logo(icon)


# HTMLとCSSを使ってタイトルを装飾
st.markdown(
    """
    <h1 style='color:#28AADE; font-size: 40px; text-align: center;'>
        SQleaning
    </h1>
    """, 
    unsafe_allow_html=True
)



#サイドバー
with st.sidebar:
    st.header('問題を選んでください')
    #問題を格納
    problem_id= st.selectbox(
        label= 'select a question',
        options =list(PROBLEMS.keys()),
        format_func=lambda x: f"問{x}: {PROBLEMS[x]['title']}"
    )


# 問題文の表示
problem = PROBLEMS[problem_id]
st.subheader(problem["title"])
st.info(problem["description"])

st.write("### 利用可能なテーブル一覧")
initial_tables = get_initial_tables(problem_id)

if initial_tables:
    # テーブルが複数ある場合に備えて、タブで分けるのが優雅ですわね
    tabs = st.tabs(list(initial_tables.keys()))
    for tab, table_name in zip(tabs, initial_tables.keys()):
        with tab:
            st.caption(f"Table: {table_name}")
            st.dataframe(initial_tables[table_name])
else:
    st.warning("この問題には初期テーブルが設定されておりませんわ。")

st.divider() # 区切り線


# SQL入力
user_sql = st.text_area("ここにSQLを書きなさい", height=150)

if st.button("実行・採点"):
    if user_sql:
        is_correct, result = check_answer(problem_id, user_sql)
        
        if is_correct:
            st.success("正解！")
            st.balloons()
            st.write("実行結果:")
            st.dataframe(result)
        else:
            if isinstance(result, str): # エラーメッセージの場合
                st.error(result)
            else:
                st.warning("結果が違います")
                st.write("実行結果:")
                st.dataframe(result)
    else:
        st.warning("SQLが入力されていません")
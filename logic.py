#logic.py
import pandas as pd
import sqlite3
from problems import PROBLEMS


#インメモリDBでSQLを実行しDataFrameを返す
def run_query(sql, init_sql):
    try:
        # 毎回新しいメモリ内DBを作成して初期化します
        conn = sqlite3.connect(':memory:')
        if init_sql:
            conn.executescript(init_sql)
        
        df = pd.read_sql_query(sql, conn)
        return df, None # 結果とエラーなしを返す
    except Exception as e:
        return None, str(e) # 失敗した場合はエラー内容を返す



#ユーザーの回答と模範解答を比較
def check_answer(problem_id, user_sql):
    problem = PROBLEMS.get(problem_id)
    if not problem:
        return False, "問題が見つかりません"

    # 1. ユーザーの実行結果
    user_df, user_err = run_query(user_sql, problem["init_sql"])
    if user_err:    #user_errがnoneじゃない場合
        return False, f"SQLエラーです: {user_err}"

    # 2. 模範解答の実行結果
    correct_df, _ = run_query(problem["correct_query"], problem["init_sql"])

    # 3. 内容の比較（行・列の順序まで厳密にチェックしますわ）
    is_correct = user_df.equals(correct_df)
    return is_correct, user_df



#問題文のテーブルを返す
def get_initial_tables(problem_id):
    """
    init_sqlを実行し、作成されたすべてのテーブルの内容を
    辞書形式 {テーブル名: DataFrame} で返しますわ。
    """
    problem = PROBLEMS.get(problem_id)
    if not problem or not problem["init_sql"]:
        return {}

    try:
        # メモリ内に一時的なDBを作成
        conn = sqlite3.connect(':memory:')
        conn.executescript(problem["init_sql"])
        
        # 1. 作成されたテーブル名の一覧を取得しますわ（sqlite内部テーブルは除外）
        query_get_tables = "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';"
        tables_df = pd.read_sql_query(query_get_tables, conn)
        
        table_data = {}
        # 2. 各テーブルに対して SELECT * を実行しますわ
        for table_name in tables_df['name']:
            table_data[table_name] = pd.read_sql_query(f"SELECT * FROM {table_name};", conn)
            
        return table_data
        
    except Exception as e:
        print(f"Error fetching initial tables: {e}")
        return {}
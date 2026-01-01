#problems.py

# problems.py

PROBLEMS = {
    1: {
        "title": "集計とフィルタリング（HAVING）",
        "description": "注文履歴(orders)から、合計注文金額が5000円を超える顧客ID(customer_id)とその合計金額を取得しなさい。金額の高い順に並べる。",
        "init_sql": """
            CREATE TABLE orders (id INT, customer_id INT, amount INT, order_date TEXT);
            INSERT INTO orders VALUES 
            (1, 101, 3000, '2023-01-01'), (2, 102, 1500, '2023-01-02'),
            (3, 101, 2500, '2023-01-03'), (4, 103, 6000, '2023-01-04'),
            (5, 102, 4000, '2023-01-05'), (6, 104, 1200, '2023-01-06'),
            (7, 101, 1000, '2023-01-07'), (8, 105, 8000, '2023-01-08');
        """,
        "correct_query": "SELECT customer_id, SUM(amount) AS total FROM orders GROUP BY customer_id HAVING total > 5000 ORDER BY total DESC;"
    },
    2: {
        "title": "複数テーブルの結合とNULLの扱い",
        "description": "全顧客(customers)の名前と、その顧客の最新の注文日(order_date)を表示しなさい。注文がない顧客は注文日をNULLとして表示すること。",
        "init_sql": """
            CREATE TABLE customers (id INT, name TEXT);
            CREATE TABLE orders (id INT, customer_id INT, order_date TEXT);
            INSERT INTO customers VALUES (1, 'アリス'), (2, 'ボブ'), (3, 'チャーリー'), (4, 'ダイアナ');
            INSERT INTO orders VALUES (1, 1, '2023-01-01'), (2, 1, '2023-02-15'), (3, 2, '2023-01-20');
        """,
        "correct_query": "SELECT c.name, MAX(o.order_date) FROM customers c LEFT JOIN orders o ON c.id = o.customer_id GROUP BY c.name;"
    },
    3: {
        "title": "相関サブクエリ：平均以上の抽出",
        "description": "商品(products)テーブルから、自分の所属するカテゴリ(category)の平均価格よりも高い価格がついている商品の名前と価格を取得しなさい。",
        "init_sql": """
            CREATE TABLE products (id INT, name TEXT, category TEXT, price INT);
            INSERT INTO products VALUES 
            (1, 'リンゴ', '果物', 100), (2, 'バナナ', '果物', 80), (3, 'イチゴ', '果物', 500),
            (4, 'キャベツ', '野菜', 150), (5, 'レタス', '野菜', 200), (6, '和牛', '肉', 2000), (7, '鶏肉', '肉', 800);
        """,
        "correct_query": "SELECT name, price FROM products p1 WHERE price > (SELECT AVG(price) FROM products p2 WHERE p1.category = p2.category);"
    },
    4: {
        "title": "自己結合：上司より給与が高い部下",
        "description": "従業員(employees)テーブルには、自分の上司のID(manager_id)が記録されています。上司よりも高い給与(salary)をもらっている不届きな部下の名前を取得しなさい。",
        "init_sql": """
            CREATE TABLE employees (id INT, name TEXT, salary INT, manager_id INT);
            INSERT INTO employees VALUES 
            (1, '社長', 1000, NULL), (2, '部長', 800, 1), (3, '課長', 600, 2),
            (4, '平社員A', 700, 3), (5, '平社員B', 400, 3), (6, '秘書', 900, 1);
        """,
        "correct_query": "SELECT e1.name FROM employees e1 JOIN employees e2 ON e1.manager_id = e2.id WHERE e1.salary > e2.salary;"
    },
    5: {
        "title": "ウィンドウ関数：ランキング",
        "description": "各カテゴリ内での価格が高い順のランキング(rank)を付与し、商品名、カテゴリ、価格、順位を表示しなさい。順位にはRANK()関数を使いなさい。",
        "init_sql": "/* Problem 3と同じデータ */" + "CREATE TABLE products (id INT, name TEXT, category TEXT, price INT); INSERT INTO products VALUES (1, 'リンゴ', '果物', 100), (2, 'バナナ', '果物', 80), (3, 'イチゴ', '果物', 500), (4, 'キャベツ', '野菜', 150), (5, 'レタス', '野菜', 200), (6, '和牛', '肉', 2000), (7, '鶏肉', '肉', 800);",
        "correct_query": "SELECT name, category, price, RANK() OVER (PARTITION BY category ORDER BY price DESC) as rank FROM products;"
    },
    6: {
        "title": "CASE式を用いた条件付き集計",
        "description": "注文金額(amount)が3000円未満を'普及帯'、3000円以上を'高級帯'として区分し、それぞれの区分ごとの注文数をカウントしなさい。",
        "init_sql": "/* Problem 1と同じデータ */" + "CREATE TABLE orders (id INT, customer_id INT, amount INT, order_date TEXT); INSERT INTO orders VALUES (1, 101, 3000, '2023-01-01'), (2, 102, 1500, '2023-01-02'), (3, 101, 2500, '2023-01-03'), (4, 103, 6000, '2023-01-04');",
        "correct_query": "SELECT CASE WHEN amount < 3000 THEN '普及帯' ELSE '高級帯' END as tier, COUNT(*) FROM orders GROUP BY tier;"
    },
    7: {
        "title": "CTE（共通テーブル式）による多段階集計",
        "description": "まず顧客ごとの注文合計を算出し、その『合計額』の平均値を求めなさい。WITH句を使いなさい。",
        "init_sql": "/* Problem 1と同じデータ */" + "CREATE TABLE orders (id INT, customer_id INT, amount INT, order_date TEXT); INSERT INTO orders VALUES (1, 101, 3000, '2023-01-01'), (2, 102, 1500, '2023-01-02'), (3, 101, 2500, '2023-01-03'), (4, 103, 6000, '2023-01-04');",
        "correct_query": "WITH customer_totals AS (SELECT customer_id, SUM(amount) as total FROM orders GROUP BY customer_id) SELECT AVG(total) FROM customer_totals;"
    },
    8: {
        "title": "集合演算：特定の条件のみ抽出",
        "description": "2023年1月に注文した顧客の中から、2月に一度も注文していない顧客のIDを抽出しなさい。EXCEPTを使いなさい。",
        "init_sql": """
            CREATE TABLE orders (customer_id INT, order_date TEXT);
            INSERT INTO orders VALUES (101, '2023-01-10'), (102, '2023-01-15'), (103, '2023-01-20'), (101, '2023-02-05'), (104, '2023-02-10');
        """,
        "correct_query": "SELECT customer_id FROM orders WHERE order_date LIKE '2023-01%' EXCEPT SELECT customer_id FROM orders WHERE order_date LIKE '2023-02%';"
    },
    9: {
        "title": "ウィンドウ関数：累計（Running Total）",
        "description": "日付順に、これまでの注文金額の『累計額』を表示する一覧を作成しなさい。日付、金額、累計額を表示することですわ。",
        "init_sql": "/* Problem 1と同じデータ */" + "CREATE TABLE orders (id INT, customer_id INT, amount INT, order_date TEXT); INSERT INTO orders VALUES (1, 101, 3000, '2023-01-01'), (2, 102, 1500, '2023-01-02'), (3, 101, 2500, '2023-01-03'), (4, 103, 6000, '2023-01-04');",
        "correct_query": "SELECT order_date, amount, SUM(amount) OVER (ORDER BY order_date) as running_total FROM orders;"
    },
    10: {
        "title": "最難関：欠落データの特定",
        "description": "出席(attendance)テーブルに記録されている日付（1日から5日まで）の中で、誰も出席しなかった『欠落した日』を特定しなさい。※1〜5の連番を持つカレンダー用の仮想テーブルを生成して比較なさい。",
        "init_sql": """
            CREATE TABLE attendance (day INT, student_name TEXT);
            INSERT INTO attendance VALUES (1, 'アリス'), (2, 'ボブ'), (4, 'アリス'), (5, 'チャーリー');
        """,
        "correct_query": "WITH RECURSIVE days(n) AS (SELECT 1 UNION ALL SELECT n+1 FROM days WHERE n < 5) SELECT n FROM days WHERE n NOT IN (SELECT day FROM attendance);"
    }
}
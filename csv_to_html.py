import pandas as pd

TAG = "love"

csv_filename = f"quotes_{TAG}.csv"
html_filename = f"quotes_{TAG}.html"

df = pd.read_csv(csv_filename)

# 저자 이름 기준으로 정렬
df = df.sort_values(by="저자 이름")

table_html = df.to_html(
    index=False,
    escape=False,
    classes="quote-table"
)

html = f"""
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>Quotes Crawling Result</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f5f7fb;
            margin: 0;
            padding: 40px;
            color: #222;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background-color: white;
            padding: 30px;
            border-radius: 16px;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        }}

        h1 {{
            text-align: center;
            margin-bottom: 10px;
        }}

        .description {{
            text-align: center;
            color: #666;
            margin-bottom: 30px;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 14px;
        }}

        th {{
            background-color: #2f5bea;
            color: white;
            padding: 12px;
            cursor: pointer;
        }}

        td {{
            padding: 12px;
            border-bottom: 1px solid #ddd;
            vertical-align: top;
        }}

        tr:nth-child(even) {{
            background-color: #f8f9ff;
        }}

        tr:hover {{
            background-color: #eef2ff;
        }}

        td:first-child {{
            width: 40%;
            line-height: 1.5;
        }}

        a {{
            color: #2f5bea;
            text-decoration: none;
        }}

        a:hover {{
            text-decoration: underline;
        }}

        .footer {{
            text-align: center;
            margin-top: 30px;
            color: #777;
            font-size: 13px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Quotes Crawling Result</h1>
        <p class="description">
            선택 태그: <strong>{TAG}</strong> /
            CSV 데이터를 HTML 테이블로 변환한 결과입니다.
        </p>

        {table_html}

        <p class="footer">
            Data source: https://quotes.toscrape.com/
        </p>
    </div>

    <script>
        const table = document.querySelector("table");
        const headers = table.querySelectorAll("th");

        headers.forEach((header, columnIndex) => {{
            header.addEventListener("click", () => {{
                const rows = Array.from(table.querySelectorAll("tbody tr"));

                const sortedRows = rows.sort((a, b) => {{
                    const aText = a.children[columnIndex].innerText.trim();
                    const bText = b.children[columnIndex].innerText.trim();

                    return aText.localeCompare(bText, "ko");
                }});

                const tbody = table.querySelector("tbody");
                tbody.innerHTML = "";
                sortedRows.forEach(row => tbody.appendChild(row));
            }});
        }});
    </script>
</body>
</html>
"""

with open(html_filename, "w", encoding="utf-8") as file:
    file.write(html)

print(f"{html_filename} 생성 완료")
import os

def save_html_report(entries, output_file="report.html", report_title="Report"):
    """
    Generates an HTML report displaying URL, title, response headers, and screenshots for each entry.
    entries: list of dicts with keys: url, title, headers, screenshot
    """
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"""<html>
        <head>
            <title>{report_title}</title>
            <style>
                body {{ font-family: Arial, sans-serif; background: #f6f6f7; color: #222; }}
                h1 {{ color: #3847a4; }}
                .entry-block {{ border:1px solid #bbb; background:#fff; margin:18px 0; padding:16px; border-radius:8px; }}
                .screenshot-img {{ max-width:650px; border:2px solid #222; margin-top:10px; }}
                .no-data {{ color: #888; font-style: italic; }}
                table {{ border-collapse: collapse; width: 80%; }}
                th, td {{ border: 1px solid #bbb; padding: 6px 10px; }}
                th {{ background: #eee; }}
            </style>
        </head>
        <body>
        <h1>{report_title}</h1>
        """)
        for entry in entries:
            url = entry.get("url", "#")
            title = entry.get("title", "No Title")
            headers = entry.get("headers", {})
            screenshot = entry.get("screenshot", None)
            f.write(f"<div class='entry-block'>\n")
            f.write(f"<p><strong>URL:</strong> <a href='{url}' target='_blank'>{url}</a></p>\n")
            f.write(f"<p><strong>Page Title:</strong> {title}</p>\n")
            f.write("<p><strong>Server Response Headers:</strong></p>\n")
            if headers:
                f.write("<table><tr><th>Header</th><th>Value</th></tr>")
                for k, v in headers.items():
                    f.write(f"<tr><td>{k}</td><td>{v}</td></tr>")
                f.write("</table>")
            else:
                f.write("<span class='no-data'>No headers found.</span>\n")
            if screenshot and os.path.isfile(screenshot):
                rel_path = os.path.relpath(screenshot, os.path.dirname(output_file))
                f.write(f"<p><img class='screenshot-img' src='{rel_path}'></p>\n")
            else:
                f.write("<p class='no-data'>No screenshot available.</p>\n")
            f.write("</div>\n")
        f.write("</body></html>")
    print(f"HTML report written to {output_file}")

# Example usage:
# entries = [
#     {
#         "url": "https://example.com",
#         "title": "Example Domain",
#         "headers": {"Server": "ECS", "Content-Type": "text/html"},
#         "screenshot": "example.png"
#     }
# ]
# save_html_report(entries, output_file="my_report.html", report_title="My Custom Report")
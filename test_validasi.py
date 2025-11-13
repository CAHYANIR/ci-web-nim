def test_index_html_exists():
    with open("index.html", "r") as f:
        content = f.read()
    assert "<p><b>NIM:" in content, "NIM tidak ditemukan di index.html"

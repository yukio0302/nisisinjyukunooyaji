import streamlit as st
import streamlit.components.v1 as components

# 立春朝搾り 取扱店マップは 2026年度から新しいページに移りました
NEW_URL = "https://www.meimonshu.jp/risshun-map"

st.set_page_config(page_title="立春朝搾り 取扱店マップ", page_icon="🍶")

st.markdown("## 🍶 立春朝搾り 取扱店マップは新しいページに移りました")
st.write("自動で新しいページへ移動します。移動しないときは下のボタンを押してください。")
st.link_button("新しい取扱店マップを開く", NEW_URL, type="primary", use_container_width=True)

# 自動で移動させる（ブラウザによっては止められるので、上のボタンが保険）
components.html(
    f"""<script>
    try {{ window.top.location.href = "{NEW_URL}"; }}
    catch (e) {{ window.parent.location.href = "{NEW_URL}"; }}
    </script>""",
    height=0,
)

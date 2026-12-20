import html
from pathlib import Path

import streamlit as st

# ------------------------------------------------------------------ setup
WORKSPACE = Path("workspace")  # all files live here, nothing outside is touched
WORKSPACE.mkdir(exist_ok=True)

PAGES = ["Create", "Read", "Update", "Delete"]
PAGE_ICONS = {
    "Create": ":material/add:",
    "Read": ":material/visibility:",
    "Update": ":material/edit:",
    "Delete": ":material/delete:",
}

st.set_page_config(page_title="FileForge", page_icon="🗂️", layout="centered")

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, .stApp, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background: #0A0F1E; color: #E8ECF6; }
header[data-testid="stHeader"], footer, #MainMenu,
[data-testid="stToolbar"], [data-testid="stDecoration"] { display: none !important; }
.block-container { max-width: 560px; padding-top: 2.2rem; padding-bottom: 3rem; }

/* hero */
.badge {
    display: table; margin: 0 auto 14px; padding: 4px 14px;
    border: 1px solid #2A3757; border-radius: 999px;
    font: 500 11px 'JetBrains Mono', monospace; letter-spacing: .12em; color: #C6F24E;
}
.title { text-align: center; font-size: 2.6rem; font-weight: 600; letter-spacing: -.02em; color: #F4F6FC; margin: 0 0 4px; }
.tagline { text-align: center; color: #7C8AA8; font: 400 12.5px 'JetBrains Mono', monospace; margin: 0 0 1.4rem; }

/* section switcher */
[data-testid="stButtonGroup"] {
    width: 100%; display: flex; gap: 4px; padding: 4px;
    background: #111829; border: 1px solid #1F2A44; border-radius: 12px; margin-bottom: .6rem;
}
[data-testid="stBaseButton-segmented_control"],
[data-testid="stBaseButton-segmented_controlActive"] {
    flex: 1; justify-content: center; border: none !important; border-radius: 9px !important;
    padding: .5rem .4rem; font-weight: 500;
}
[data-testid="stBaseButton-segmented_control"] { background: transparent !important; color: #7C8AA8 !important; }
[data-testid="stBaseButton-segmented_control"]:hover { color: #E8ECF6 !important; }
[data-testid="stBaseButton-segmented_controlActive"] { background: #C6F24E !important; color: #0A0F1E !important; }
[data-testid="stBaseButton-segmented_controlActive"] * { color: #0A0F1E !important; }

/* card */
.st-key-card { background: #111829; border: 1px solid #1F2A44 !important; border-radius: 14px; padding: .6rem .5rem; }
.st-key-card [data-testid="stCaptionContainer"] { color: #7C8AA8; }

/* inputs */
label[data-testid="stWidgetLabel"] p {
    font: 500 11px 'JetBrains Mono', monospace; letter-spacing: .08em; text-transform: uppercase; color: #7C8AA8;
}
.stTextInput input, .stTextArea textarea {
    background: #0A0F1E !important; border: 1px solid #26334F !important; border-radius: 9px !important;
    font-family: 'JetBrains Mono', monospace !important; font-size: .88rem !important; color: #E8ECF6 !important;
}
.stTextInput input:focus, .stTextArea textarea:focus { border-color: #C6F24E !important; box-shadow: none !important; }
[data-baseweb="select"] > div { background: #0A0F1E !important; border: 1px solid #26334F !important; border-radius: 9px !important; }
[data-baseweb="select"] * { font-family: 'JetBrains Mono', monospace; font-size: .88rem; }

/* filled lime buttons */
[data-testid="stBaseButton-primary"] {
    background: #C6F24E !important; border: none !important; border-radius: 9px !important;
    padding: .6rem 1rem; width: 100%; font-weight: 600; transition: transform .1s ease;
}
[data-testid="stBaseButton-primary"] * { color: #0A0F1E !important; }
[data-testid="stBaseButton-primary"]:hover { background: #D6FA6E !important; }
[data-testid="stBaseButton-primary"]:active { transform: scale(.98); }
[data-testid="stBaseButton-primary"]:disabled { opacity: .35; }
.st-key-delete_btn [data-testid="stBaseButton-primary"] { background: #F0524F !important; }
.st-key-delete_btn [data-testid="stBaseButton-primary"] * { color: #fff !important; }

/* file chips */
[data-testid="stBaseButton-secondary"] {
    background: #111829 !important; border: 1px solid #1F2A44 !important; border-radius: 9px !important;
    font: 400 12px 'JetBrains Mono', monospace; color: #E8ECF6 !important; padding: .35rem .6rem;
}
[data-testid="stBaseButton-secondary"]:hover { border-color: #C6F24E !important; }

/* stat tiles, preview box, tabs */
.stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin: .4rem 0 .8rem; }
.stat { background: #0A0F1E; border: 1px solid #1F2A44; border-radius: 9px; padding: 9px 12px; }
.stat span { display: block; font: 400 11px 'JetBrains Mono', monospace; color: #7C8AA8; }
.stat b { font-size: 1.05rem; font-weight: 500; color: #E8ECF6; }
.preview {
    background: #0A0F1E; border: 1px solid #1F2A44; border-radius: 9px; padding: 12px; margin: .3rem 0 .8rem;
    font: 400 13px/1.6 'JetBrains Mono', monospace; white-space: pre-wrap; color: #E8ECF6; min-height: 56px;
}
.shelf { display: flex; justify-content: space-between; margin: 1.4rem 0 .4rem;
    font: 500 11px 'JetBrains Mono', monospace; letter-spacing: .08em; text-transform: uppercase; color: #7C8AA8; }
.stTabs [data-baseweb="tab"] { color: #7C8AA8; }
.stTabs [aria-selected="true"] { color: #C6F24E; }
.stTabs [data-baseweb="tab-highlight"] { background: #C6F24E; }
.footer { text-align: center; color: #55627F; font: 400 11px 'JetBrains Mono', monospace; margin-top: 2rem; }
</style>
""",
    unsafe_allow_html=True,
)


# ------------------------------------------------------------------ helpers
def safe_path(name):
    """Keep every path inside the workspace folder (blocks ../ tricks)."""
    clean = Path((name or "").strip()).name
    return WORKSPACE / clean if clean else None


def list_files():
    files = [p for p in WORKSPACE.iterdir() if p.is_file()]
    return sorted(files, key=lambda p: p.stat().st_mtime, reverse=True)


def human_size(n):
    if n < 1024:
        return f"{n} B"
    for unit in ("KB", "MB", "GB"):
        n /= 1024
        if n < 1024 or unit == "GB":
            return f"{n:.1f} {unit}"


def read_text(path):
    return path.read_text(encoding="utf-8", errors="replace")


def file_icon(name):
    ext = Path(name).suffix.lower()
    if ext in {".py", ".js", ".ts", ".java", ".c", ".cpp", ".html", ".css", ".json"}:
        return ":material/code:"
    if ext in {".md", ".txt"}:
        return ":material/description:"
    return ":material/draft:"


def flash(message):
    st.session_state["flash"] = message


def open_file(name):
    st.session_state["sel"] = name
    st.session_state["page"] = "Read"


def do_create():
    path = safe_path(st.session_state.get("new_name"))
    content = st.session_state.get("new_content", "")
    if path is None:
        st.session_state["create_err"] = "Enter a file name, for example hello.py"
    elif path.exists():
        st.session_state["create_err"] = f"{path.name} already exists. Pick another name or use Update."
    else:
        path.write_text(content, encoding="utf-8")
        st.session_state.update(
            create_err="", new_name="", new_content="", sel=path.name, page="Read"
        )
        flash(f"Created {path.name}")


def head(icon, title, desc):
    st.markdown(f"**:material/{icon}: {title}**")
    st.caption(desc)


def picker(names, page):
    """Dropdown that stays in sync with the file chosen on the shelf."""
    if st.session_state.get("sel") not in names:
        st.session_state["sel"] = names[0]
    key = f"pick_{page}"
    st.session_state[key] = st.session_state["sel"]
    st.selectbox(
        "Choose a file",
        names,
        key=key,
        on_change=lambda: st.session_state.update(sel=st.session_state[key]),
    )
    return safe_path(st.session_state["sel"])


if "flash" in st.session_state:
    st.toast(st.session_state.pop("flash"), icon="✅")

# ------------------------------------------------------------------ hero + switcher
st.markdown('<div class="badge">FILE MANAGEMENT SYSTEM</div>', unsafe_allow_html=True)
st.markdown('<div class="title">FileForge</div>', unsafe_allow_html=True)
st.markdown('<div class="tagline">create · read · update · delete</div>', unsafe_allow_html=True)

picked = st.segmented_control(
    "Section",
    PAGES,
    default="Create",
    key="page",
    format_func=lambda p: f"{PAGE_ICONS[p]} {p}",
    label_visibility="collapsed",
)
page = picked or st.session_state.get("last_page", "Create")  # clicking the active tab keeps it
st.session_state["last_page"] = page

files = list_files()
names = [f.name for f in files]

# ------------------------------------------------------------------ card
with st.container(border=True, key="card"):
    if page == "Create":
        head("note_add", "Create file", "Saved to your workspace folder")
        st.text_input("File name", key="new_name", placeholder="hello.py")
        content = st.text_area("File content", key="new_content", height=160, placeholder='print("hello world")')
        st.caption(f"{len(content)} characters")
        if st.session_state.get("create_err"):
            st.error(st.session_state["create_err"])
        st.button("Create file", type="primary", key="create_btn", on_click=do_create, icon=":material/check:")

    elif not names:
        head("folder_off", f"{page} file", "Nothing to work with yet")
        st.info("Your workspace is empty. Open Create to make your first file.")

    elif page == "Read":
        head("visibility", "Read file", "See what is inside")
        path = picker(names, page)
        text = read_text(path)
        st.markdown(
            f'<div class="stats"><div class="stat"><span>LINES</span><b>{len(text.splitlines())}</b></div>'
            f'<div class="stat"><span>WORDS</span><b>{len(text.split())}</b></div>'
            f'<div class="stat"><span>SIZE</span><b>{human_size(path.stat().st_size)}</b></div></div>'
            f'<div class="preview">{html.escape(text) or "(empty file)"}</div>',
            unsafe_allow_html=True,
        )
        st.download_button("Download", text, file_name=path.name, type="primary", icon=":material/download:")

    elif page == "Update":
        head("edit", "Update file", "Overwrite, rename or append")
        path = picker(names, page)
        stamp = path.stat().st_mtime_ns
        tab_edit, tab_rename, tab_append = st.tabs(["Overwrite", "Rename", "Append"])

        with tab_edit:
            new_text = st.text_area("Content", value=read_text(path), height=180, key=f"edit_{path.name}_{stamp}")
            if st.button("Save changes", type="primary", key="save_btn", icon=":material/save:"):
                path.write_text(new_text, encoding="utf-8")
                flash(f"Saved {path.name}")
                st.rerun()

        with tab_rename:
            new_name = st.text_input("New name", value=path.name, key=f"rn_{path.name}")
            if st.button("Rename file", type="primary", key="rename_btn", icon=":material/drive_file_rename_outline:"):
                target = safe_path(new_name)
                if target is None:
                    st.error("Enter a new file name.")
                elif target.exists():
                    st.error(f"{target.name} already exists. Choose a different name.")
                else:
                    path.rename(target)
                    st.session_state["sel"] = target.name
                    flash(f"Renamed to {target.name}")
                    st.rerun()

        with tab_append:
            extra = st.text_area("Text to add at the end", height=120, key=f"ap_{path.name}_{stamp}")
            if st.button("Append text", type="primary", key="append_btn", icon=":material/playlist_add:"):
                if not extra:
                    st.error("Type something to append.")
                else:
                    with open(path, "a", encoding="utf-8") as f:
                        f.write("\n" + extra)
                    flash(f"Added text to {path.name}")
                    st.rerun()

    elif page == "Delete":
        head("delete", "Delete file", "This cannot be undone")
        path = picker(names, page)
        preview = read_text(path)[:1000]
        st.markdown(f'<div class="preview">{html.escape(preview) or "(empty file)"}</div>', unsafe_allow_html=True)
        sure = st.checkbox("I understand this file will be deleted for good", key=f"sure_{path.name}")
        if st.button("Delete file", type="primary", key="delete_btn", disabled=not sure, icon=":material/delete:"):
            path.unlink()
            flash(f"Deleted {path.name}")
            st.rerun()

# ------------------------------------------------------------------ file shelf
files = list_files()
total = sum(f.stat().st_size for f in files)
st.markdown(
    f'<div class="shelf"><span>Your files</span><span>{len(files)} files · {human_size(total)}</span></div>',
    unsafe_allow_html=True,
)
if files:
    shown = files[:6]
    for i in range(0, len(shown), 3):
        cols = st.columns(3)
        for col, f in zip(cols, shown[i : i + 3]):
            col.button(
                f.name,
                key=f"chip_{f.name}",
                icon=file_icon(f.name),
                on_click=open_file,
                args=(f.name,),
                use_container_width=True,
            )
    if len(files) > len(shown):
        st.caption(f"+ {len(files) - len(shown)} more in the dropdowns above")
else:
    st.caption("Nothing here yet")

st.markdown('<div class="footer">Built with Python &amp; Streamlit</div>', unsafe_allow_html=True)
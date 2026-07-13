#!/usr/bin/env python3
"""Complete Web File Manager SPA - Embedded in build.py"""
# This module is imported by build.py to serve the file manager HTML

def webui_html():
    # Inline SVG icons
    icons = {
        "folder": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg>''',
        "file": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>''',
        "image": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/></svg>''',
        "music": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/></svg>''',
        "video": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="23 7 16 12 23 17 23 7"/><rect x="1" y="5" width="15" height="14" rx="2" ry="2"/></svg>''',
        "zip": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>''',
        "code": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>''',
        "search": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>''',
        "grid": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/></svg>''',
        "list": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><line x1="3" y1="6" x2="3.01" y2="6"/><line x1="3" y1="12" x2="3.01" y2="12"/><line x1="3" y1="18" x2="3.01" y2="18"/></svg>''',
        "sort": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M11 5h10M7 5v14M7 5L4 8m3-3l3 3M11 19h10M11 12h7"/></svg>''',
        "sun": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>''',
        "moon": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>''',
        "refresh": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="23 4 23 10 17 10"/><path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"/></svg>''',
        "home": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>''',
        "back": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="19" y1="12" x2="5" y2="12"/><polyline points="12 19 5 12 12 5"/></svg>''',
        "forward": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>''',
        "upload": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>''',
        "download": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>''',
        "plus": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>''',
        "trash": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="3 6 5 6 21 6"/><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/></svg>''',
        "rename": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/></svg>''',
        "copy": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>''',
        "clipboard": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"/><line x1="8" y1="12" x2="16" y2="12"/><line x1="12" y1="8" x2="12" y2="16"/></svg>''',
        "info": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>''',
        "close": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>''',
        "more": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="5" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="12" cy="19" r="1"/></svg>''',
        "newFolder": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/><line x1="12" y1="11" x2="12" y2="17"/><line x1="9" y1="14" x2="15" y2="14"/></svg>''',
        "root": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>''',
        "drive": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 6v12M6 12h12"/></svg>''',
        "star": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>''',
        "clock": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>''',
        "pin": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2L15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2z"/></svg>''',
        "eye": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>''',
        "checkbox": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"/><polyline points="9 11 12 14 22 4"/></svg>''',
        "checkEmpty": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"/></svg>''',
        "paste": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><rect x="8" y="2" width="8" height="4" rx="1" ry="1"/></svg>''',
        "hex": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 6h2v12H2z"/><path d="M6 6l6 12"/><path d="M12 6l6 12"/><path d="M18 6h2v12h-2z"/></svg>''',
        "lock": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>''',
        "terminal": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="4 17 10 11 4 5"/><line x1="12" y1="19" x2="20" y2="19"/></svg>''',
        "tools": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg>''',
        "hash": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="4" y1="9" x2="20" y2="9"/><line x1="4" y1="15" x2="20" y2="15"/><line x1="10" y1="3" x2="8" y2="21"/><line x1="16" y1="3" x2="14" y2="21"/></svg>''',
        "compare": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="3" width="8" height="18" rx="1"/><rect x="14" y="3" width="8" height="18" rx="1"/></svg>''',
        "bookmark": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>''',
        "selectall": '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 12l2 2 4-4"/></svg>''',
    }

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>WSA WebDAV</title>
<style>
:root{{--bg:#0d1117;--bg2:#161b22;--bg3:#1c2333;--surface:#21262d;--border:#30363d;--text:#e6edf3;--text2:#8b949e;--text3:#484f58;--primary:#58a6ff;--primary2:#1f6feb;--accent:#3fb950;--danger:#f85149;--warning:#d29922;--shadow:rgba(0,0,0,0.4);--radius:8px;--radius-sm:6px;--transition:0.2s ease}}
[data-theme=light]{{--bg:#ffffff;--bg2:#f6f8fa;--bg3:#eef1f5;--surface:#e8ecf0;--border:#d0d7de;--text:#1f2328;--text2:#656d76;--text3:#8c959f;--primary:#0969da;--primary2:#0969da;--accent:#1a7f37;--danger:#cf222e;--warning:#9a6700;--shadow:rgba(0,0,0,0.1)}}
*{{margin:0;padding:0;box-sizing:border-box;transition:background var(--transition),color var(--transition),border-color var(--transition),box-shadow var(--transition)}}
body{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif;font-size:14px;background:var(--bg);color:var(--text);height:100vh;overflow:hidden;display:flex;flex-direction:column;line-height:1.5}}
::-webkit-scrollbar{{width:8px;height:8px}}
::-webkit-scrollbar-track{{background:transparent}}
::-webkit-scrollbar-thumb{{background:var(--text3);border-radius:4px}}
::-webkit-scrollbar-thumb:hover{{background:var(--text2)}}
a{{color:var(--primary);text-decoration:none}}
a:hover{{text-decoration:underline}}
::selection{{background:var(--primary);color:#fff}}

/* Layout */
.app{{display:flex;flex-direction:column;height:100vh;overflow:hidden}}
.topbar{{display:flex;align-items:center;gap:8px;padding:8px 12px;background:var(--bg2);border-bottom:1px solid var(--border);min-height:48px;flex-shrink:0;flex-wrap:wrap}}
.main{{display:flex;flex:1;overflow:hidden}}
.sidebar{{width:220px;background:var(--bg2);border-right:1px solid var(--border);overflow-y:auto;flex-shrink:0;transition:width var(--transition),padding var(--transition);padding:8px 0}}
.sidebar.collapsed{{width:0;padding:0;overflow:hidden}}
.content{{flex:1;display:flex;flex-direction:column;overflow:hidden}}
.statusbar{{display:flex;align-items:center;justify-content:space-between;padding:4px 12px;background:var(--bg2);border-top:1px solid var(--border);font-size:12px;color:var(--text2);flex-shrink:0;min-height:28px}}

/* Top Bar */
.topbar .nav-buttons{{display:flex;gap:2px}}
.topbar .nav-btn{{display:flex;align-items:center;justify-content:center;width:32px;height:32px;border:none;border-radius:var(--radius-sm);background:transparent;color:var(--text2);cursor:pointer}}
.topbar .nav-btn:hover{{background:var(--surface);color:var(--text)}}
.topbar .nav-btn:disabled{{opacity:0.3;cursor:default}}
.topbar .breadcrumb{{display:flex;align-items:center;gap:4px;flex:1;min-width:0;overflow:hidden;padding:0 4px}}
.topbar .breadcrumb-item{{display:flex;align-items:center;gap:2px;padding:4px 8px;border-radius:var(--radius-sm);font-size:13px;cursor:pointer;white-space:nowrap;color:var(--text2);max-width:150px;overflow:hidden;text-overflow:ellipsis}}
.topbar .breadcrumb-item:hover{{background:var(--surface);color:var(--text);text-decoration:none}}
.topbar .breadcrumb-item.active{{color:var(--text);font-weight:500}}
.topbar .breadcrumb-sep{{color:var(--text3);font-size:10px;flex-shrink:0}}
.topbar .search-box{{display:flex;align-items:center;background:var(--surface);border:1px solid var(--border);border-radius:var(--radius-sm);padding:0 8px;min-width:180px;max-width:300px;flex-shrink:0;transition:border-color var(--transition)}}
.topbar .search-box:focus-within{{border-color:var(--primary)}}
.topbar .search-box input{{border:none;background:transparent;outline:none;color:var(--text);padding:4px 6px;width:100%;font-size:13px}}
.topbar .search-box input::placeholder{{color:var(--text3)}}
.topbar .search-box .search-icon{{width:16px;height:16px;color:var(--text3);flex-shrink:0}}
.topbar .controls{{display:flex;align-items:center;gap:4px;flex-shrink:0}}
.topbar .ctrl-btn{{display:flex;align-items:center;justify-content:center;width:32px;height:32px;border:none;border-radius:var(--radius-sm);background:transparent;color:var(--text2);cursor:pointer;position:relative}}
.topbar .ctrl-btn:hover{{background:var(--surface);color:var(--text)}}
.topbar .ctrl-btn svg{{width:16px;height:16px}}
.topbar .ctrl-btn .badge{{position:absolute;top:2px;right:2px;width:8px;height:8px;border-radius:50%;background:var(--danger)}}
.topbar .separator{{width:1px;height:20px;background:var(--border);margin:0 4px}}

/* Sidebar */
.sidebar-section{{margin-bottom:4px}}
.sidebar-label{{display:flex;align-items:center;gap:8px;padding:6px 16px;font-size:10px;font-weight:600;text-transform:uppercase;letter-spacing:0.5px;color:var(--text3);cursor:pointer}}
.sidebar-item{{display:flex;align-items:center;gap:10px;padding:6px 16px;cursor:pointer;font-size:13px;color:var(--text2);border:none;background:none;width:100%;text-align:left}}
.sidebar-item:hover{{background:var(--bg3);color:var(--text)}}
.sidebar-item.active{{background:var(--primary);color:#fff}}
.sidebar-item svg{{width:16px;height:16px;flex-shrink:0}}
.sidebar-item .label{{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}}

/* File Area */
.file-area{{flex:1;overflow:auto;padding:0;position:relative;background:var(--bg)}}
.file-area .empty-state{{display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;color:var(--text3);gap:12px}}
.file-area .empty-state svg{{width:48px;height:48px;opacity:0.3}}
.file-area .empty-state p{{font-size:14px}}

/* Grid View */
.grid-view{{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:8px;padding:12px}}
.grid-item{{display:flex;flex-direction:column;align-items:center;gap:4px;padding:12px 4px 8px;border-radius:var(--radius);cursor:pointer;position:relative;border:2px solid transparent;user-select:none;min-height:100px;justify-content:center;text-align:center}}
.grid-item:hover{{background:var(--bg3)}}
.grid-item.selected{{background:rgba(88,166,255,0.15);border-color:var(--primary)}}
.grid-item .icon{{width:40px;height:40px;display:flex;align-items:center;justify-content:center;color:var(--accent);position:relative;flex-shrink:0}}
.grid-item .icon.file-icon{{color:var(--text3)}}
.grid-item .icon.image-icon{{color:var(--warning)}}
.grid-item .icon.music-icon{{color:var(--accent)}}
.grid-item .icon.video-icon{{color:var(--danger)}}
.grid-item .icon.zip-icon{{color:var(--warning)}}
.grid-item .icon.code-icon{{color:var(--primary)}}
.grid-item .icon svg{{width:36px;height:36px}}
.grid-item .icon .thumb{{width:40px;height:40px;border-radius:4px;object-fit:cover;background:var(--bg3)}}
.grid-item .name{{font-size:11px;line-height:1.3;color:var(--text);word-break:break-word;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}}
.grid-item .size{{font-size:10px;color:var(--text3)}}
.grid-item .checkbox{{position:absolute;top:4px;left:4px;width:16px;height:16px;opacity:0;pointer-events:none;color:var(--primary)}}
.grid-item:hover .checkbox,.grid-item.selected .checkbox{{opacity:1}}
.grid-item .checkbox svg{{width:14px;height:14px}}

/* List View */
.list-view{{padding:4px 12px}}
.list-header{{display:flex;align-items:center;padding:6px 8px;font-size:11px;font-weight:600;color:var(--text3);text-transform:uppercase;letter-spacing:0.5px;border-bottom:1px solid var(--border);cursor:pointer;user-select:none;position:sticky;top:0;background:var(--bg);z-index:1}}
.list-header .col{{display:flex;align-items:center;gap:4px}}
.list-header .col:hover{{color:var(--text)}}
.list-header .col svg{{width:12px;height:12px}}
.list-item{{display:flex;align-items:center;padding:4px 8px;border-radius:var(--radius-sm);cursor:pointer;user-select:none;border:2px solid transparent}}
.list-item:hover{{background:var(--bg3)}}
.list-item.selected{{background:rgba(88,166,255,0.15);border-color:var(--primary)}}
.list-item .col-name{{flex:1;min-width:0;display:flex;align-items:center;gap:8px}}
.list-item .col-name .icon{{width:20px;height:20px;display:flex;align-items:center;justify-content:center;flex-shrink:0;color:var(--accent)}}
.list-item .col-name .icon.file-icon{{color:var(--text3)}}
.list-item .col-name .icon.image-icon{{color:var(--warning)}}
.list-item .col-name .icon svg{{width:18px;height:18px}}
.list-item .col-name .icon .thumb-sm{{width:20px;height:20px;border-radius:2px;object-fit:cover}}
.list-item .col-name .n{{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}}
.list-item .col-size{{width:90px;text-align:right;color:var(--text2);font-size:12px;flex-shrink:0}}
.list-item .col-date{{width:160px;color:var(--text2);font-size:12px;flex-shrink:0}}
.list-item .col-type{{width:100px;color:var(--text2);font-size:12px;flex-shrink:0}}

/* Context Menu */
.context-menu{{position:fixed;z-index:1000;min-width:180px;background:var(--bg2);border:1px solid var(--border);border-radius:var(--radius);box-shadow:0 8px 24px var(--shadow);padding:4px;display:none}}
.context-menu.show{{display:block;animation:menuIn 0.15s ease}}
@keyframes menuIn{{from{{opacity:0;transform:scale(0.95)}}to{{opacity:1;transform:scale(1)}}}}
.context-menu .menu-item{{display:flex;align-items:center;gap:8px;padding:6px 12px;border-radius:var(--radius-sm);cursor:pointer;font-size:13px;color:var(--text);border:none;background:none;width:100%;text-align:left}}
.context-menu .menu-item:hover{{background:var(--bg3)}}
.context-menu .menu-item svg{{width:14px;height:14px;color:var(--text2);flex-shrink:0}}
.context-menu .menu-item .shortcut{{margin-left:auto;color:var(--text3);font-size:11px}}
.context-menu .menu-sep{{height:1px;background:var(--border);margin:4px 0}}

/* Modal */
.modal-overlay{{position:fixed;inset:0;background:rgba(0,0,0,0.5);z-index:999;display:none;align-items:center;justify-content:center;backdrop-filter:blur(4px);-webkit-backdrop-filter:blur(4px);animation:fadeIn 0.2s ease}}
.modal-overlay.show{{display:flex}}
@keyframes fadeIn{{from{{opacity:0}}to{{opacity:1}}}}
.modal{{background:var(--bg2);border:1px solid var(--border);border-radius:var(--radius);padding:24px;min-width:320px;max-width:480px;width:90%;box-shadow:0 16px 48px var(--shadow);animation:modalIn 0.2s ease}}
@keyframes modalIn{{from{{opacity:0;transform:translateY(-20px)}}to{{opacity:1;transform:translateY(0)}}}}
.modal h3{{font-size:16px;font-weight:600;margin-bottom:16px}}
.modal input,.modal select{{width:100%;padding:8px 12px;border:1px solid var(--border);border-radius:var(--radius-sm);background:var(--surface);color:var(--text);font-size:14px;outline:none;margin-bottom:12px}}
.modal input:focus,.modal select:focus{{border-color:var(--primary)}}
.modal .buttons{{display:flex;gap:8px;justify-content:flex-end}}
.modal .btn{{padding:6px 16px;border-radius:var(--radius-sm);border:none;cursor:pointer;font-size:13px;font-weight:500}}
.modal .btn-primary{{background:var(--primary);color:#fff}}
.modal .btn-primary:hover{{background:var(--primary2)}}
.modal .btn-secondary{{background:var(--surface);color:var(--text);border:1px solid var(--border)}}
.modal .btn-secondary:hover{{background:var(--bg3)}}
.modal .btn-danger{{background:var(--danger);color:#fff}}
.modal .btn-danger:hover{{filter:brightness(0.9)}}

/* Preview Modal */
.preview-overlay{{position:fixed;inset:0;background:rgba(0,0,0,0.8);z-index:999;display:none;align-items:center;justify-content:center}}
.preview-overlay.show{{display:flex}}
.preview-modal{{background:var(--bg2);border-radius:var(--radius);max-width:90vw;max-height:90vh;overflow:hidden;display:flex;flex-direction:column;position:relative;box-shadow:0 16px 48px var(--shadow)}}
.preview-modal .preview-header{{display:flex;align-items:center;padding:8px 12px;border-bottom:1px solid var(--border)}}
.preview-modal .preview-header .name{{flex:1;font-weight:500;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}}
.preview-modal .preview-header .close-btn{{display:flex;align-items:center;justify-content:center;width:28px;height:28px;border:none;background:transparent;color:var(--text2);cursor:pointer;border-radius:var(--radius-sm)}}
.preview-modal .preview-header .close-btn:hover{{background:var(--surface);color:var(--text)}}
.preview-modal .preview-body{{overflow:auto;padding:0;flex:1;min-height:200px;max-height:80vh}}
.preview-modal .preview-body img{{display:block;max-width:100%;max-height:80vh;margin:auto}}
.preview-modal .preview-body pre{{padding:16px;font-family:'Cascadia Code','Fira Code','JetBrains Mono',monospace;font-size:13px;line-height:1.6;white-space:pre-wrap;word-break:break-all;margin:0;color:var(--text)}}
.preview-modal .preview-body .text-preview{{padding:16px;white-space:pre-wrap;word-wrap:break-word;font-size:14px;line-height:1.6;color:var(--text);max-height:70vh;overflow:auto}}

/* Progress */
.progress-manager{{position:fixed;bottom:40px;right:16px;z-index:998;display:flex;flex-direction:column;gap:4px;max-width:320px}}
.progress-item{{background:var(--bg2);border:1px solid var(--border);border-radius:var(--radius);padding:8px 12px;box-shadow:0 4px 12px var(--shadow);animation:slideIn 0.2s ease;font-size:12px}}
@keyframes slideIn{{from{{opacity:0;transform:translateX(40px)}}to{{opacity:1;transform:translateX(0)}}}}
.progress-item .label{{display:flex;justify-content:space-between;margin-bottom:4px}}
.progress-item .bar{{height:4px;background:var(--bg3);border-radius:2px;overflow:hidden}}
.progress-item .bar-fill{{height:100%;background:var(--primary);border-radius:2px;transition:width 0.3s ease}}
.progress-item .cancel-btn{{margin-left:4px;cursor:pointer;color:var(--danger);font-size:14px;opacity:0.7}}
.progress-item .cancel-btn:hover{{opacity:1}}

/* Toast */
.toast{{position:fixed;bottom:80px;left:50%;transform:translateX(-50%);z-index:1001;padding:8px 16px;border-radius:var(--radius);background:var(--bg2);border:1px solid var(--border);box-shadow:0 4px 12px var(--shadow);font-size:13px;animation:toastIn 0.3s ease;pointer-events:none;max-width:400px}}
.toast.error{{border-color:var(--danger);background:rgba(248,81,73,0.1)}}
.toast.success{{border-color:var(--accent);background:rgba(63,185,80,0.1)}}
@keyframes toastIn{{from{{opacity:0;transform:translateX(-50%) translateY(10px)}}to{{opacity:1;transform:translateX(-50%) translateY(0)}}}}

/* Drop zone */
.drop-zone{{position:absolute;inset:0;z-index:100;display:none;align-items:center;justify-content:center;background:rgba(88,166,255,0.08);border:3px dashed var(--primary);border-radius:var(--radius);margin:8px;pointer-events:none}}
.drop-zone.show{{display:flex}}
.drop-zone span{{font-size:18px;font-weight:600;color:var(--primary)}}

/* Loading */
.loading{{display:flex;align-items:center;justify-content:center;height:100%;color:var(--text3);gap:8px}}
.spinner{{width:18px;height:18px;border:2px solid var(--text3);border-top-color:var(--primary);border-radius:50%;animation:spin 0.6s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}

/* Hex Viewer */
.hex-view{{font-family:'Cascadia Code','Fira Code','JetBrains Mono',monospace;font-size:12px;line-height:1.6;padding:16px;overflow:auto;max-height:70vh;white-space:pre;color:var(--text)}}
.hex-view .offset{{color:var(--primary);margin-right:16px;user-select:none}}
.hex-view .hex{{color:var(--text2)}}
.hex-view .ascii{{color:var(--accent);margin-left:16px}}
.hex-view .null{{color:var(--text3);opacity:0.3}}

/* Terminal Panel */
.terminal-panel{{background:#0d1117;border-top:1px solid var(--border);max-height:250px;overflow:hidden;display:flex;flex-direction:column;transition:max-height var(--transition)}}
.terminal-panel.collapsed{{max-height:32px}}
.terminal-header{{display:flex;align-items:center;justify-content:space-between;padding:4px 12px;background:var(--bg2);border-bottom:1px solid var(--border);cursor:pointer;flex-shrink:0}}
.terminal-header span{{font-size:12px;font-weight:600;color:var(--text2)}}
.terminal-body{{flex:1;overflow-y:auto;padding:8px 12px;font-family:'Cascadia Code',monospace;font-size:12px;line-height:1.5;color:var(--text)}}
.terminal-body .cmd{{color:var(--primary)}}
.terminal-body .output{{color:var(--text2)}}
.terminal-body .error{{color:var(--danger)}}
.terminal-input-row{{display:flex;align-items:center;padding:4px 12px;background:var(--bg);border-top:1px solid var(--border);flex-shrink:0}}
.terminal-input-row span{{color:var(--accent);margin-right:4px;font-family:monospace;font-size:12px}}
.terminal-input-row input{{flex:1;background:transparent;border:none;color:var(--text);font-family:monospace;font-size:12px;outline:none}}

/* Tabs */
.tab-bar{{display:flex;background:var(--bg2);border-bottom:1px solid var(--border);overflow-x:auto;flex-shrink:0;min-height:32px}}
.tab-bar::-webkit-scrollbar{{height:0}}
.tab{{display:flex;align-items:center;gap:6px;padding:6px 14px;font-size:12px;color:var(--text2);cursor:pointer;border-right:1px solid var(--border);white-space:nowrap;flex-shrink:0;user-select:none;position:relative}}
.tab:hover{{background:var(--bg3)}}
.tab.active{{background:var(--bg);color:var(--text);font-weight:500}}
.tab.active::after{{content:'';position:absolute;bottom:0;left:0;right:0;height:2px;background:var(--primary)}}
.tab .close-tab{{display:flex;align-items:center;justify-content:center;width:16px;height:16px;border-radius:3px;opacity:0;transition:opacity 0.15s}}
.tab:hover .close-tab{{opacity:0.7}}
.tab .close-tab:hover{{opacity:1;background:var(--danger);color:#fff}}
.tab .close-tab svg{{width:10px;height:10px}}
.tab .add-tab{{display:flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:4px;cursor:pointer;color:var(--text3);flex-shrink:0}}
.tab .add-tab:hover{{background:var(--bg3);color:var(--text)}}

/* Batch Rename */
.rename-preview{{max-height:300px;overflow:auto;border:1px solid var(--border);border-radius:var(--radius-sm);margin-top:8px}}
.rename-row{{display:flex;align-items:center;padding:4px 8px;font-size:12px;border-bottom:1px solid var(--border)}}
.rename-row:last-child{{border-bottom:none}}
.rename-row .old{{flex:1;color:var(--text2);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}}
.rename-row .arrow{{margin:0 8px;color:var(--text3)}}
.rename-row .new{{flex:1;color:var(--accent);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}}

/* Bookmark Sidebar */
.bookmark-item{{display:flex;align-items:center;gap:10px;padding:6px 16px;cursor:pointer;font-size:13px;color:var(--text2);border:none;background:none;width:100%;text-align:left}}
.bookmark-item:hover{{background:var(--bg3);color:var(--text)}}
.bookmark-item svg{{width:14px;height:14px;flex-shrink:0;color:var(--warning)}}

/* Responsive */
@media(max-width:768px){{.sidebar{{display:none}}.sidebar.collapsed{{display:none}}.topbar .search-box{{min-width:120px;max-width:160px}}}}
@media(max-width:480px){{.topbar{{flex-wrap:wrap;gap:4px;padding:6px 8px}}.grid-view{{grid-template-columns:repeat(auto-fill,minmax(80px,1fr));gap:4px;padding:8px}}.topbar .controls .ctrl-btn{{width:28px;height:28px}}}}
</style>
</head>
<body>
<div class="app" id="app">
  <div class="topbar">
    <div class="nav-buttons">
      <button class="nav-btn" id="btnBack" onclick="navBack()" title="Back" disabled>{icons["back"]}</button>
      <button class="nav-btn" id="btnForward" onclick="navForward()" title="Forward" disabled>{icons["forward"]}</button>
      <button class="nav-btn" id="btnUp" onclick="navUp()" title="Up">{icons["back"]}</button>
      <button class="nav-btn" id="btnRefresh" onclick="loadDir()" title="Refresh">{icons["refresh"]}</button>
    </div>
    <div class="breadcrumb" id="breadcrumb"></div>
    <div class="search-box">
      <span class="search-icon">{icons["search"]}</span>
      <input type="text" id="searchInput" placeholder="Search files..." oninput="onSearchInput()" onkeydown="onSearchKeydown(event)">
      <button class="ctrl-btn" id="btnRegex" onclick="toggleRegex()" title="Regex search" style="width:20px;height:20px;min-width:20px;flex-shrink:0">{icons["hash"]}</button>
    </div>
    <div class="controls">
      <button class="ctrl-btn" onclick="toggleViewMode()" title="Toggle view" id="btnView">{icons["grid"]}</button>
      <button class="ctrl-btn" onclick="toggleSort()" title="Sort" id="btnSort">{icons["sort"]}</button>
      <button class="ctrl-btn" onclick="triggerUpload()" title="Upload">{icons["upload"]}</button>
      <button class="ctrl-btn" id="btnPaste" onclick="pasteItems()" title="Paste" style="display:none">{icons["paste"]}</button>
      <div class="separator"></div>
      <button class="ctrl-btn" onclick="showBatchRenameDialog()" title="Batch Rename">{icons["tools"]}</button>
      <button class="ctrl-btn" onclick="toggleTerminal()" title="Terminal">{icons["terminal"]}</button>
      <button class="ctrl-btn" onclick="toggleTheme()" title="Toggle theme" id="btnTheme">{icons["sun"]}</button>
    </div>
    <input type="file" id="fileInput" style="display:none" multiple onchange="onFileSelected(event)">
    <input type="file" id="folderInput" style="display:none" webkitdirectory multiple onchange="onFileSelected(event)">
  </div>
  <div class="main">
    <div class="sidebar" id="sidebar">
      <div class="sidebar-section">
        <div class="sidebar-item active" onclick="navigate('/files/')"><span class="icon">{icons["drive"]}</span><span class="label">User Storage</span></div>
        <div class="sidebar-item" onclick="navigate('/root/')"><span class="icon">{icons["root"]}</span><span class="label">Root Filesystem</span></div>
      </div>
      <div class="sidebar-section">
        <div class="sidebar-label">Favorites</div>
        <div class="sidebar-item" onclick="navigate('/files/')"><span class="icon">{icons["star"]}</span><span class="label">My Files</span></div>
        <div class="sidebar-item" onclick="navigate('/root/data/local/tmp/')"><span class="icon">{icons["folder"]}</span><span class="label">Temp</span></div>
      </div>
      <div class="sidebar-section">
        <div class="sidebar-label">Quick Access</div>
        <div class="sidebar-item" onclick="navigate('/files/')"><span class="icon">{icons["home"]}</span><span class="label">Home</span></div>
        <div class="sidebar-item" onclick="navigate('/files/')"><span class="icon">{icons["folder"]}</span><span class="label">Documents</span></div>
        <div class="sidebar-item" id="sidebarRoot" onclick="navigate('/root/')"><span class="icon">{icons["root"]}</span><span class="label">System Root</span></div>
      </div>
      <div class="sidebar-section" id="bookmarksSection">
        <div class="sidebar-label">Bookmarks</div>
        <div id="bookmarkList"></div>
      </div>
    </div>
    <div class="content">
      <div class="tab-bar" id="tabBar">
        <div class="tab active" data-tab="0" onclick="switchTab(0)"><span id="tabLabel0">User Storage</span><span class="close-tab" onclick="event.stopPropagation();closeTab(0)">{icons["close"]}</span></div>
        <div class="add-tab" onclick="addTab()" title="New tab">+</div>
      </div>
      <div class="file-area" id="fileArea">
        <div class="drop-zone" id="dropZone"><span>Drop files to upload</span></div>
      </div>
      <div class="statusbar">
        <span id="statusLeft">Items: 0</span>
        <span id="statusMiddle" style="color:var(--primary);cursor:pointer;display:none" onclick="pasteItems()">[Paste]</span>
        <span id="statusRight">Selected: 0</span>
      </div>
      <div class="terminal-panel collapsed" id="terminalPanel">
        <div class="terminal-header" onclick="toggleTerminal()">
          <span>Terminal</span>
          <button class="nav-btn" style="width:24px;height:24px">{icons["terminal"]}</button>
        </div>
        <div class="terminal-body" id="terminalBody"></div>
        <div class="terminal-input-row">
          <span>$</span>
          <input type="text" id="terminalInput" placeholder="Enter command..." onkeydown="if(event.key==='Enter')runCommand()">
        </div>
      </div>
    </div>
  </div>
</div>

<!-- Context Menu -->
<div class="context-menu" id="contextMenu" onclick="closeContextMenu()">
  <button class="menu-item" data-action="open" onclick="event.stopPropagation();contextAction('open')"><span>{icons["eye"]}</span> Open<span class="shortcut">Enter</span></button>
  <button class="menu-item" data-action="download" onclick="event.stopPropagation();contextAction('download')"><span>{icons["download"]}</span> Download</button>
  <div class="menu-sep"></div>
  <button class="menu-item" data-action="copy" onclick="event.stopPropagation();contextAction('copy')"><span>{icons["copy"]}</span> Copy<span class="shortcut">Ctrl+C</span></button>
  <button class="menu-item" data-action="move" onclick="event.stopPropagation();contextAction('move')"><span>{icons["clipboard"]}</span> Cut<span class="shortcut">Ctrl+X</span></button>
  <button class="menu-item" data-action="paste" id="ctxPaste" onclick="event.stopPropagation();contextAction('paste')" style="display:none"><span>{icons["paste"]}</span> Paste<span class="shortcut">Ctrl+V</span></button>
  <button class="menu-item" data-action="rename" onclick="event.stopPropagation();contextAction('rename')"><span>{icons["rename"]}</span> Rename<span class="shortcut">F2</span></button>
  <button class="menu-item" data-action="delete" onclick="event.stopPropagation();contextAction('delete')"><span>{icons["trash"]}</span> Delete<span class="shortcut">Del</span></button>
  <div class="menu-sep"></div>
  <button class="menu-item" data-action="hexview" onclick="event.stopPropagation();contextAction('hexview')"><span>{icons["hex"]}</span> Hex View</button>
  <button class="menu-item" data-action="properties" onclick="event.stopPropagation();contextAction('properties')"><span>{icons["info"]}</span> Properties<span class="shortcut">Alt+Enter</span></button>
  <div class="menu-sep"></div>
  <button class="menu-item" data-action="batchrename" onclick="event.stopPropagation();contextAction('batchrename')"><span>{icons["rename"]}</span> Batch Rename</button>
  <button class="menu-item" data-action="bookmark" onclick="event.stopPropagation();contextAction('bookmark')"><span>{icons["bookmark"]}</span> Bookmark</button>
</div>

<!-- Background Context Menu (right-click empty area) -->
<div class="context-menu" id="bgContextMenu" onclick="closeContextMenu()">
  <button class="menu-item" onclick="event.stopPropagation();showCreateFolderDialog()"><span>{icons["newFolder"]}</span> New Folder</button>
  <button class="menu-item" onclick="event.stopPropagation();showCreateFileDialog()"><span>{icons["file"]}</span> New File</button>
  <div class="menu-sep"></div>
  <button class="menu-item" id="bgPaste" onclick="event.stopPropagation();pasteItems()" style="display:none"><span>{icons["paste"]}</span> Paste<span class="shortcut">Ctrl+V</span></button>
  <button class="menu-item" onclick="event.stopPropagation();selectAll()"><span>{icons["selectall"]}</span> Select All<span class="shortcut">Ctrl+A</span></button>
  <div class="menu-sep"></div>
  <button class="menu-item" onclick="event.stopPropagation();loadDir()"><span>{icons["refresh"]}</span> Refresh</button>
</div>

<!-- Modals -->
<div class="modal-overlay" id="modalOverlay" onclick="closeModal()">
  <div class="modal" onclick="event.stopPropagation()">
    <h3 id="modalTitle">Action</h3>
    <div id="modalBody"></div>
    <div class="buttons" id="modalButtons"></div>
  </div>
</div>

<!-- Preview Modal -->
<div class="preview-overlay" id="previewOverlay" onclick="closePreview(event)">
  <div class="preview-modal" onclick="event.stopPropagation()">
    <div class="preview-header">
      <span class="name" id="previewName">File</span>
      <button class="close-btn" onclick="closePreview()">{icons["close"]}</button>
    </div>
    <div class="preview-body" id="previewBody"></div>
  </div>
</div>

<!-- Progress Manager -->
<div class="progress-manager" id="progressManager"></div>

<script>
// ===== WebDAV Client =====
async function webdavRequest(method, url, options = {{}}) {{
  const headers = options.headers || {{}};
  if (options.body && !headers['Content-Type']) headers['Content-Type'] = 'application/octet-stream';
  const res = await fetch(url, {{ method, headers, body: options.body }});
  if (!res.ok && options.noThrow) return res;
  if (!res.ok) throw new Error(`${{method}} ${{url}}: ${{res.status}} ${{res.statusText}}`);
  return res;
}}

function parseXml(xml) {{
  const parser = new DOMParser();
  return parser.parseFromString(xml, 'text/xml');
}}

function stripNS(xml) {{
  return xml.replace(/<(\/?)D:/g, '<$1').replace(/ xmlns:D="[^"]*"/g, '');
}}

async function propfind(path, depth = '1') {{
  const res = await webdavRequest('PROPFIND', path, {{ headers: {{ Depth: depth }} }});
  const xml = await res.text();
  const doc = parseXml(stripNS(xml));
  const responses = [];
  const multistatus = doc.querySelector('multistatus');
  if (!multistatus) return responses;
  multistatus.querySelectorAll('response').forEach(r => {{
    const href = r.querySelector('href')?.textContent || '';
    const propstat = r.querySelector('propstat');
    const status = propstat?.querySelector('status')?.textContent || '';
    const prop = propstat?.querySelector('prop');
    const resType = prop?.querySelector('resourcetype');
    const isDir = resType && resType.querySelector('collection');
    const size = parseInt(prop?.querySelector('getcontentlength')?.textContent) || 0;
    const mtime = prop?.querySelector('getlastmodified')?.textContent || '';
    const contentType = prop?.querySelector('getcontenttype')?.textContent || '';
    const etag = prop?.querySelector('getetag')?.textContent || '';
    if (isDir) {{
      responses.push({{ name: href.split('/').filter(Boolean).pop() || '/', href, isDir: true, size: 0, lastModified: mtime, contentType: 'httpd/unix-directory', etag }});
    }} else if (href) {{
      responses.push({{ name: href.split('/').filter(Boolean).pop() || '/', href, isDir: false, size, lastModified: mtime, contentType, etag }});
    }}
  }});
  responses.sort((a, b) => {{ if (a.isDir !== b.isDir) return a.isDir ? -1 : 1; return a.name.localeCompare(b.name); }});
  return responses;
}}

// ===== State =====
let state = {{
  path: '/files/',
  type: 'files',
  entries: [],
  selected: new Set(),
  clipboard: [],
  clipboardOp: '',
  viewMode: 'grid',
  sortBy: 'name',
  sortDir: 'asc',
  theme: 'dark',
  history: [],
  historyIdx: -1,
  isRoot: false,
  searchQuery: '',
  searchResults: null,
  loading: false,
  uploads: new Map(),
  uploadId: 0,
  tabs: [{{ path: '/files/', type: 'files', isRoot: false, label: 'User Storage' }}],
  activeTab: 0,
  bookmarks: JSON.parse(localStorage.getItem('wsaBookmarks') || '[]'),
  terminalHistory: [],
  terminalCmdIdx: -1,
  regexSearch: false,
}};

// ===== Navigation =====
function getPathInfo() {{
  const p = window.location.pathname;
  if (p.startsWith('/root')) return {{ path: p.replace(/\\/root(.*)/, '/root$1/').replace(/\\/\\//, '/'), type: 'root', isRoot: true }};
  if (p.startsWith('/files')) return {{ path: p.replace(/\\/files(.*)/, '/files$1/').replace(/\\/\\//, '/'), type: 'files', isRoot: false }};
  return {{ path: '/files/', type: 'files', isRoot: false }};
}}

async function navigate(target) {{
  if (target.startsWith('http')) target = new URL(target).pathname;
  if (!target.endsWith('/') && !target.match(/\\/[^\\/]+\\.[^\\/]+$/)) target += '/';
  history.pushState(null, '', target);
  await loadDir();
}}

async function loadDir() {{
  const info = getPathInfo();
  state.path = info.path;
  state.type = info.type;
  state.isRoot = info.isRoot;
  state.selected.clear();
  state.searchQuery = '';
  document.getElementById('searchInput').value = '';

  if (state.tabs[state.activeTab]) {{
    state.tabs[state.activeTab].path = info.path;
    state.tabs[state.activeTab].type = info.type;
    state.tabs[state.activeTab].isRoot = info.isRoot;
  }}

  updatePasteVisibility();

  if (state.loading) return;
  state.loading = true;
  showLoading();

  try {{
    const resp = await propfind(state.path);
    const selfPath = state.path.replace(/\\/$/, '');
    const entries = resp.filter(e => e.href.replace(/\\/$/, '') !== selfPath && e.name !== '');
    state.entries = entries;
    render();
    updateBreadcrumb();
    updateHistory();
    updateSidebar();
    updateTabLabel();
  }} catch (e) {{
    showToast('Error loading directory: ' + e.message, 'error');
    state.entries = [];
    render();
  }} finally {{
    state.loading = false;
    hideLoading();
  }}
}}

function navBack() {{
  if (state.historyIdx > 0) {{
    state.historyIdx--;
    const target = state.history[state.historyIdx];
    history.pushState(null, '', target);
    loadDir();
  }}
}}

function navForward() {{
  if (state.historyIdx < state.history.length - 1) {{
    state.historyIdx++;
    const target = state.history[state.historyIdx];
    history.pushState(null, '', target);
    loadDir();
  }}
}}

function navUp() {{
  const p = state.path.replace(/\\/$/, '');
  const parent = p.substring(0, p.lastIndexOf('/'));
  if (parent.length > 0) navigate(parent + '/');
}}

function updateHistory() {{
  const p = state.path;
  if (state.history.length === 0 || state.history[state.historyIdx] !== p) {{
    state.history = state.history.slice(0, state.historyIdx + 1);
    state.history.push(p);
    state.historyIdx = state.history.length - 1;
  }}
  document.getElementById('btnBack').disabled = state.historyIdx <= 0;
  document.getElementById('btnForward').disabled = state.historyIdx >= state.history.length - 1;
}}

function updateBreadcrumb() {{
  const bc = document.getElementById('breadcrumb');
  const p = state.path.replace(/\\/$/, '');
  const parts = p.split('/').filter(Boolean);
  let html = `<a class="breadcrumb-item" onclick="navigate('/${{state.type}}/')">{icons["home"]}</a>`;
  let acc = '';
  parts.forEach((part, i) => {{
    if (part === 'files' || part === 'root') {{ acc = '/' + part + '/'; return; }}
    acc += part + '/';
    const cls = i === parts.length - 1 ? 'breadcrumb-item active' : 'breadcrumb-item';
    html += `<span class="breadcrumb-sep">\\u25B6</span><a class="${{cls}}" onclick="navigate('${{acc}}')">${{part}}</a>`;
  }});
  if (parts.length === 1) html += `<span class="breadcrumb-sep">\\u25B6</span><span class="breadcrumb-item active">${{parts[0]}}</span>`;
  bc.innerHTML = html;
}}

function updateSidebar() {{
  document.querySelectorAll('.sidebar-item').forEach(el => el.classList.remove('active'));
  const target = state.isRoot ? '/root/' : '/files/';
  document.querySelectorAll('.sidebar-item').forEach(el => {{
    if (el.getAttribute('onclick')?.includes(target)) el.classList.add('active');
  }});
}}

// ===== Rendering =====
const icons = {{
{chr(10).join(f'  {k}: `{v}`,' for k, v in icons.items())}
}};

function iconFor(name, isDir, contentType) {{
  if (isDir) return icons.folder;
  const ext = name.split('.').pop().toLowerCase();
  if (['jpg','jpeg','png','gif','bmp','webp','svg','ico'].includes(ext)) return icons.image;
  if (['mp3','wav','ogg','flac','aac','wma'].includes(ext)) return icons.music;
  if (['mp4','avi','mkv','mov','wmv','webm'].includes(ext)) return icons.video;
  if (['zip','rar','7z','tar','gz','bz2'].includes(ext)) return icons.zip;
  if (['js','ts','py','java','kt','cpp','c','h','html','css','json','xml','yaml','yml','sh','bat','ps1','go','rs','rb','php','sql'].includes(ext)) return icons.code;
  return icons.file;
}}

function iconClass(name, isDir, contentType) {{
  if (isDir) return '';
  const ext = name.split('.').pop().toLowerCase();
  if (['jpg','jpeg','png','gif','bmp','webp','svg','ico'].includes(ext)) return 'image-icon';
  if (['mp3','wav','ogg','flac','aac','wma'].includes(ext)) return 'music-icon';
  if (['mp4','avi','mkv','mov','wmv','webm'].includes(ext)) return 'video-icon';
  if (['zip','rar','7z','tar','gz','bz2'].includes(ext)) return 'zip-icon';
  if (['js','ts','py','java','kt','cpp','c','h','html','css','json','xml','yaml','yml','sh','bat','ps1','go','rs','rb','php','sql'].includes(ext)) return 'code-icon';
  return 'file-icon';
}}

function formatSize(bytes) {{
  if (bytes === 0) return '0 B';
  const units = ['B', 'KB', 'MB', 'GB', 'TB'];
  const i = Math.floor(Math.log(bytes) / Math.log(1024));
  return (bytes / Math.pow(1024, i)).toFixed(i > 0 ? 1 : 0) + ' ' + units[i];
}}

function formatDate(dateStr) {{
  if (!dateStr) return '';
  const d = new Date(dateStr);
  if (isNaN(d.getTime())) return dateStr;
  return d.toLocaleDateString(undefined, {{ year: 'numeric', month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' }});
}}

function mimeType(name) {{
  const ext = name.split('.').pop().toLowerCase();
  const mime = {{ 'txt':'text/plain','html':'text/html','css':'text/css','js':'text/javascript','json':'application/json','xml':'text/xml','md':'text/markdown','pdf':'application/pdf','jpg':'image/jpeg','jpeg':'image/jpeg','png':'image/png','gif':'image/gif','webp':'image/webp','svg':'image/svg+xml','ico':'image/x-icon','mp3':'audio/mpeg','wav':'audio/wav','ogg':'audio/ogg','mp4':'video/mp4','webm':'video/webm' }};
  return mime[ext] || '';
}}

function guessType(name) {{
  const ext = name.split('.').pop().toLowerCase();
  if (['jpg','jpeg','png','gif','bmp','webp','svg','ico'].includes(ext)) return 'image';
  if (['mp3','wav','ogg','flac','aac','wma'].includes(ext)) return 'audio';
  if (['mp4','avi','mkv','mov','wmv','webm'].includes(ext)) return 'video';
  if (['pdf'].includes(ext)) return 'pdf';
  if (['txt','log','cfg','ini','conf','md','markdown'].includes(ext)) return 'text';
  if (['json','xml','html','css','js','ts','py','java','kt','sh','bat','yaml','yml','sql','php','rb','go','rs','c','cpp','h','pl','r','lua','swift','gradle','kt','kts'].includes(ext)) return 'code';
  return 'binary';
}}

function render() {{
  const area = document.getElementById('fileArea');
  const entries = state.searchResults || state.entries;
  
  let html = '';
  if (state.viewMode === 'grid') html = renderGrid(entries);
  else if (state.viewMode === 'list') html = renderList(entries);
  else html = renderList(entries);
  
  if (entries.length === 0) {{
    html = `<div class="empty-state">{icons["folder"]}<p>Empty directory</p></div>`;
  }}
  
  area.innerHTML = html;
  updateStatus();
}}

function escAttr(s) {{
  return s.replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
}}

function renderGrid(entries) {{
  let html = '<div class="grid-view">';
  entries.forEach(e => {{
    const sel = state.selected.has(e.name) ? 'selected' : '';
    const ic = iconFor(e.name, e.isDir, e.contentType);
    const icCls = iconClass(e.name, e.isDir, e.contentType);
    const enc = encodeURIComponent(e.name);
    html += `<div class="grid-item ${{sel}}" data-name="${{enc}}" onclick="onItemClick(event,'${{enc}}')" ondblclick="onItemDblClick('${{enc}}')" oncontextmenu="onContextMenu(event,'${{enc}}')">
      <div class="checkbox">{icons["checkEmpty"]}</div>
      <div class="icon ${{icCls}}">${{ic}}</div>
      <div class="name">${{escAttr(e.name)}}</div>
      <div class="size">${{e.isDir ? '' : formatSize(e.size)}}</div>
    </div>`;
  }});
  html += '</div>';
  return html;
}}

function renderList(entries) {{
  let html = '<div class="list-view"><div class="list-header" onclick="toggleSort()">' +
    '<div class="col col-name" style="flex:1">Name</div>' +
    '<div class="col col-size" style="width:90px;text-align:right">Size</div>' +
    '<div class="col col-date" style="width:160px">Modified</div>' +
    '<div class="col col-type" style="width:100px">Type</div>' +
    '</div>';
  entries.forEach(e => {{
    const sel = state.selected.has(e.name) ? 'selected' : '';
    const ic = iconFor(e.name, e.isDir, e.contentType);
    const icCls = iconClass(e.name, e.isDir, e.contentType);
    const enc = encodeURIComponent(e.name);
    html += `<div class="list-item ${{sel}}" data-name="${{enc}}" onclick="onItemClick(event,'${{enc}}')" ondblclick="onItemDblClick('${{enc}}')" oncontextmenu="onContextMenu(event,'${{enc}}')">
      <div class="col-name" style="flex:1"><div class="icon ${{icCls}}">${{ic}}</div><div class="n">${{escAttr(e.name)}}</div></div>
      <div class="col-size">${{e.isDir ? '-' : formatSize(e.size)}}</div>
      <div class="col-date">${{formatDate(e.lastModified)}}</div>
      <div class="col-type">${{e.isDir ? 'Folder' : (e.contentType || guessType(e.name))}}</div>
    </div>`;
  }});
  html += '</div>';
  return html;
}}

function updateStatus() {{
  const entries = state.searchResults || state.entries;
  document.getElementById('statusLeft').textContent = `Items: ${{entries.length}}`;
  document.getElementById('statusRight').textContent = state.selected.size > 0 ? `Selected: ${{state.selected.size}}` : '';
}}

function showLoading() {{
  const area = document.getElementById('fileArea');
  if (state.entries.length === 0) area.innerHTML = '<div class="loading"><div class="spinner"></div> Loading...</div>';
}}

function hideLoading() {{}}

// ===== Selection =====
let lastClicked = null;

function onItemClick(event, name) {{
  name = decodeURIComponent(name);
  if (event.ctrlKey || event.metaKey) {{
    toggleSelect(name);
  }} else if (event.shiftKey && lastClicked) {{
    const entries = state.searchResults || state.entries;
    const idx1 = entries.findIndex(e => e.name === lastClicked);
    const idx2 = entries.findIndex(e => e.name === name);
    if (idx1 >= 0 && idx2 >= 0) {{
      const [start, end] = idx1 < idx2 ? [idx1, idx2] : [idx2, idx1];
      for (let i = start; i <= end; i++) state.selected.add(entries[i].name);
    }}
  }} else {{
    state.selected.clear();
    state.selected.add(name);
  }}
  lastClicked = name;
  render();
  closeContextMenu();
}}

function toggleSelect(name) {{
  if (state.selected.has(name)) state.selected.delete(name);
  else state.selected.add(name);
  render();
}}

function selectAll() {{
  const entries = state.searchResults || state.entries;
  entries.forEach(e => state.selected.add(e.name));
  render();
}}

function clearSelection() {{
  state.selected.clear();
  render();
}}

function getSelectedEntries() {{
  return (state.searchResults || state.entries).filter(e => state.selected.has(e.name));
}}

// ===== Search =====
let searchTimer = null;

function onSearchInput() {{
  clearTimeout(searchTimer);
  searchTimer = setTimeout(performSearch, 300);
}}

function onSearchKeydown(e) {{
  if (e.key === 'Escape') {{ document.getElementById('searchInput').value = ''; performSearch(); }}
}}

function performSearch() {{
  const q = document.getElementById('searchInput').value.trim().toLowerCase();
  state.searchQuery = q;
  if (!q) {{ state.searchResults = null; render(); return; }}
  state.searchResults = state.entries.filter(e => e.name.toLowerCase().includes(q));
  render();
}}

// ===== Navigation actions =====
function onItemDblClick(name) {{
  name = decodeURIComponent(name);
  const entries = state.searchResults || state.entries;
  const e = entries.find(ee => ee.name === name);
  if (!e) return;
  if (e.isDir) {{
    navigate(e.href);
  }} else {{
    openPreview(e.name);
  }}
}}

// ===== Paste Visibility =====
function updatePasteVisibility() {{
  const hasItems = state.clipboard.length > 0;
  const btn = document.getElementById('btnPaste');
  const ctx = document.getElementById('ctxPaste');
  const bg = document.getElementById('bgPaste');
  const mid = document.getElementById('statusMiddle');
  if (btn) btn.style.display = hasItems ? '' : 'none';
  if (ctx) ctx.style.display = hasItems ? '' : 'none';
  if (bg) bg.style.display = hasItems ? '' : 'none';
  if (mid) mid.style.display = hasItems ? '' : 'none';
  if (hasItems) mid.textContent = `[${{state.clipboardOp === 'copy' ? 'Copy' : 'Cut'}} ${{state.clipboard.length}}] Click to Paste`;
}}

// ===== Context Menu =====
function onContextMenu(event, name) {{
  name = decodeURIComponent(name);
  event.preventDefault();
  event.stopPropagation();
  if (!state.selected.has(name)) {{
    state.selected.clear();
    state.selected.add(name);
    render();
  }}
  updatePasteVisibility();
  const menu = document.getElementById('contextMenu');
  menu.style.left = Math.min(event.clientX, window.innerWidth - 200) + 'px';
  menu.style.top = Math.min(event.clientY, window.innerHeight - 350) + 'px';
  menu.classList.add('show');
}}

function onBgContextMenu(event) {{
  if (event.target.closest('.grid-item, .list-item')) return;
  event.preventDefault();
  const menu = document.getElementById('bgContextMenu');
  updatePasteVisibility();
  menu.style.left = Math.min(event.clientX, window.innerWidth - 200) + 'px';
  menu.style.top = Math.min(event.clientY, window.innerHeight - 250) + 'px';
  menu.classList.add('show');
}}

function closeContextMenu() {{
  document.getElementById('contextMenu').classList.remove('show');
  document.getElementById('bgContextMenu').classList.remove('show');
}}

function contextAction(action) {{
  closeContextMenu();
  const sel = getSelectedEntries();
  if (action !== 'paste' && sel.length === 0) return;
  switch(action) {{
    case 'open': sel.forEach(e => {{ if (e.isDir) navigate(e.href); else openPreview(e.name); }}); break;
    case 'download': downloadSelected(); break;
    case 'rename': showRenameDialog(sel[0]); break;
    case 'copy': copySelected(); break;
    case 'move': moveSelected(); break;
    case 'paste': pasteItems(); break;
    case 'delete': showDeleteDialog(); break;
    case 'properties': showProperties(sel[0]); break;
    case 'hexview': openHexView(sel[0]); break;
    case 'batchrename': showBatchRenameDialog(); break;
    case 'bookmark': addBookmark(sel[0]); break;
  }}
}}

document.addEventListener('click', (e) => {{
  if (!e.target.closest('.context-menu')) closeContextMenu();
  if (!e.target.closest('.modal') && !e.target.closest('.modal-overlay')) closeModal();
}});

document.addEventListener('contextmenu', onBgContextMenu);

// ===== File Operations =====
async function downloadSelected() {{
  const sel = getSelectedEntries();
  sel.forEach(e => {{
    if (!e.isDir) window.open(e.href, '_blank');
  }});
}}

function copySelected() {{
  state.clipboard = getSelectedEntries().map(e => e.href);
  state.clipboardOp = 'copy';
  updatePasteVisibility();
  showToast(`Copied ${{state.clipboard.length}} item(s)`);
}}

function moveSelected() {{
  state.clipboard = getSelectedEntries().map(e => e.href);
  state.clipboardOp = 'move';
  updatePasteVisibility();
  showToast(`Cut ${{state.clipboard.length}} item(s)`);
}}

async function pasteItems() {{
  if (state.clipboard.length === 0) return;
  const count = state.clipboard.length;
  for (const src of state.clipboard) {{
    const name = src.split('/').filter(Boolean).pop();
    try {{
      const finalDest = state.path + name;
      await webdavRequest(state.clipboardOp === 'move' ? 'MOVE' : 'COPY', src, {{ headers: {{ Destination: new URL(finalDest, window.location.origin).href, Overwrite: 'T' }} }});
    }} catch (e) {{
      showToast('Paste error: ' + e.message, 'error');
    }}
  }}
  state.clipboard = [];
  updatePasteVisibility();
  await loadDir();
  showToast(`Pasted ${{count}} item(s)`);
}}

function triggerUpload() {{
  const input = document.getElementById('fileInput');
  input.value = '';
  input.click();
}}

function onFileSelected(event) {{
  const files = event.target.files;
  if (files.length === 0) return;
  uploadFiles(files);
}}

async function uploadFiles(files) {{
  for (const file of files) {{
    const id = ++state.uploadId;
    const path = state.path + file.name;
    const pi = addProgress('Uploading: ' + file.name, id);
    try {{
      await webdavRequest('PUT', path, {{ body: await file.arrayBuffer() }});
      pi.complete();
    }} catch (e) {{
      pi.error(e.message);
    }}
  }}
  await loadDir();
  showToast('Upload complete');
}}

let dragCounter = 0;

document.addEventListener('dragenter', (e) => {{
  e.preventDefault();
  dragCounter++;
  document.getElementById('dropZone').classList.add('show');
}});

document.addEventListener('dragover', (e) => {{
  e.preventDefault();
  e.dataTransfer.dropEffect = 'copy';
}});

document.addEventListener('dragleave', (e) => {{
  e.preventDefault();
  dragCounter--;
  if (dragCounter <= 0) {{ dragCounter = 0; document.getElementById('dropZone').classList.remove('show'); }}
}});

document.addEventListener('drop', async (e) => {{
  e.preventDefault();
  dragCounter = 0;
  document.getElementById('dropZone').classList.remove('show');
  const items = e.dataTransfer.items;
  if (items && items.length > 0) {{
    const allFiles = [];
    const entries = [];
    for (let i = 0; i < items.length; i++) {{
      const entry = items[i].webkitGetAsEntry ? items[i].webkitGetAsEntry() : null;
      if (entry) entries.push(entry);
      else {{
        const f = items[i].getAsFile();
        if (f) allFiles.push(f);
      }}
    }}
    if (entries.length > 0) {{
      for (const entry of entries) {{
        await readEntryRecursive(entry, state.path, allFiles);
      }}
    }}
    if (allFiles.length > 0) uploadFiles(allFiles);
  }} else {{
    const files = e.dataTransfer.files;
    if (files.length > 0) uploadFiles(files);
  }}
}});

async function readEntryRecursive(entry, basePath, fileList) {{
  if (entry.isFile) {{
    return new Promise(resolve => {{
      entry.file(f => {{ f._relativePath = basePath; fileList.push(f); resolve(); }});
    }});
  }} else if (entry.isDirectory) {{
    const dirReader = entry.createReader();
    const dirName = entry.name;
    const newBase = basePath + dirName + '/';
    try {{
      await webdavRequest('MKCOL', newBase.replace(/\\/$/, ''));
    }} catch (_) {{}}
    return new Promise(resolve => {{
      const readAll = (reader, cb) => {{
        reader.readEntries(async (entries) => {{
          if (entries.length === 0) {{ cb(); return; }}
          for (const e of entries) await readEntryRecursive(e, newBase, fileList);
          readAll(reader, cb);
        }});
      }};
      readAll(dirReader, resolve);
    }});
  }}
}}

// ===== Dialogs =====
function showModal(title, body, buttons) {{
  document.getElementById('modalTitle').textContent = title;
  document.getElementById('modalBody').innerHTML = body;
  document.getElementById('modalButtons').innerHTML = buttons;
  document.getElementById('modalOverlay').classList.add('show');
}}

function closeModal() {{
  document.getElementById('modalOverlay').classList.remove('show');
}}

function showCreateFolderDialog() {{
  showModal('New Folder', '<input type="text" id="newFolderName" placeholder="Folder name" value="New Folder" onkeydown="if(event.key===\\'Enter\\')document.getElementById(\\'modalOkBtn\\').click()">', `
    <button class="btn btn-secondary" onclick="closeModal()">Cancel</button>
    <button class="btn btn-primary" id="modalOkBtn" onclick="createFolder()">Create</button>
  `);
  setTimeout(() => document.getElementById('newFolderName')?.select(), 100);
}}

async function createFolder() {{
  const name = document.getElementById('newFolderName')?.value.trim();
  if (!name) return;
  closeModal();
  try {{
    await webdavRequest('MKCOL', state.path + name);
    await loadDir();
    showToast('Folder created');
  }} catch (e) {{
    showToast('Error creating folder: ' + e.message, 'error');
  }}
}}

function showCreateFileDialog() {{
  showModal('New File', '<input type="text" id="newFileName" placeholder="filename.txt" value="newfile.txt" onkeydown="if(event.key===\\'Enter\\')document.getElementById(\\'modalOkBtn\\').click()">', `
    <button class="btn btn-secondary" onclick="closeModal()">Cancel</button>
    <button class="btn btn-primary" id="modalOkBtn" onclick="createFile()">Create</button>
  `);
  setTimeout(() => document.getElementById('newFileName')?.select(), 100);
}}

async function createFile() {{
  const name = document.getElementById('newFileName')?.value.trim();
  if (!name) return;
  closeModal();
  try {{
    await webdavRequest('PUT', state.path + name, {{ body: '' }});
    await loadDir();
    showToast('File created');
  }} catch (e) {{
    showToast('Error creating file: ' + e.message, 'error');
  }}
}}

function showRenameDialog(entry) {{
  showModal('Rename', `<input type="text" id="renameInput" value="${{entry.name}}" onkeydown="if(event.key===\\'Enter\\')document.getElementById('modalOkBtn').click()">`, `
    <button class="btn btn-secondary" onclick="closeModal()">Cancel</button>
    <button class="btn btn-primary" id="modalOkBtn" onclick="renameFile()">Rename</button>
  `);
  setTimeout(() => document.getElementById('renameInput')?.select(), 100);
}}

async function renameFile() {{
  const name = document.getElementById('renameInput')?.value.trim();
  if (!name) return;
  closeModal();
  const entry = getSelectedEntries()[0];
  if (!entry) return;
  const dest = state.path + name;
  try {{
    await webdavRequest('MOVE', entry.href, {{ headers: {{ Destination: new URL(dest, window.location.origin).href, Overwrite: 'T' }} }});
    await loadDir();
    showToast('Renamed');
  }} catch (e) {{
    showToast('Error renaming: ' + e.message, 'error');
  }}
}}

function showDeleteDialog() {{
  const count = state.selected.size;
  showModal('Confirm Delete', `<p>Delete ${{count}} item(s)? This action cannot be undone.</p>`, `
    <button class="btn btn-secondary" onclick="closeModal()">Cancel</button>
    <button class="btn btn-danger" id="modalOkBtn" onclick="deleteFiles()">Delete</button>
  `);
}}

async function deleteFiles() {{
  closeModal();
  const entries = getSelectedEntries();
  for (const e of entries) {{
    try {{
      await webdavRequest('DELETE', e.href);
    }} catch (err) {{
      showToast('Error deleting ' + e.name + ': ' + err.message, 'error');
    }}
  }}
  await loadDir();
  showToast('Deleted');
}}

function showProperties(entry) {{
  showModal('Properties', `
    <div style="font-size:13px;line-height:1.8">
      <div><strong>Name:</strong> <span style="color:var(--text2)">${{entry.name}}</span></div>
      <div><strong>Type:</strong> <span style="color:var(--text2)">${{entry.isDir ? 'Folder' : (entry.contentType || 'Unknown')}}</span></div>
      <div><strong>Size:</strong> <span style="color:var(--text2)">${{entry.isDir ? '-' : formatSize(entry.size)}}</span></div>
      <div><strong>Modified:</strong> <span style="color:var(--text2)">${{formatDate(entry.lastModified)}}</span></div>
      <div><strong>Path:</strong> <span style="color:var(--text2);word-break:break-all">${{entry.href}}</span></div>
    </div>`, `
    <button class="btn btn-secondary" onclick="closeModal()">Close</button>
  `);
}}

// ===== Preview =====
async function openPreview(name) {{
  const entries = state.searchResults || state.entries;
  const e = entries.find(ee => ee.name === name);
  if (!e) return;
  const type = guessType(name);
  document.getElementById('previewName').textContent = name;

  if (type === 'image') {{
    document.getElementById('previewBody').innerHTML = `<img src="${{e.href}}" alt="${{name}}">`;
    document.getElementById('previewOverlay').classList.add('show');
    return;
  }}

  try {{
    const res = await webdavRequest('GET', e.href);
    const text = await res.text();
    let body = '';
    if (type === 'audio') {{
      body = `<audio controls style="width:100%;padding:16px"><source src="${{e.href}}" type="${{mimeType(name)}}"></audio>`;
    }} else if (type === 'video') {{
      body = `<video controls style="max-width:100%;max-height:80vh" src="${{e.href}}"></video>`;
    }} else if (type === 'pdf') {{
      body = `<iframe src="${{e.href}}" style="width:100%;height:80vh;border:none"></iframe>`;
    }} else {{
      body = `<pre class="text-preview">${{escHtml(text)}}</pre>`;
    }}
    document.getElementById('previewBody').innerHTML = body;
    document.getElementById('previewOverlay').classList.add('show');
  }} catch (err) {{
    showToast('Preview error: ' + err.message, 'error');
  }}
}}

function closePreview(e) {{
  if (e && e.target !== document.getElementById('previewOverlay') && !e.target.closest('.preview-modal')) return;
  // Check if clicking on overlay (background) closes it
  document.getElementById('previewOverlay').classList.remove('show');
  document.getElementById('previewBody').innerHTML = '';
}}

function closePreviewDirect() {{
  document.getElementById('previewOverlay').classList.remove('show');
  document.getElementById('previewBody').innerHTML = '';
}}

function escHtml(s) {{
  const d = document.createElement('div');
  d.textContent = s;
  return d.innerHTML;
}}

// ===== Progress =====
function addProgress(label, id) {{
  const mgr = document.getElementById('progressManager');
  const el = document.createElement('div');
  el.className = 'progress-item';
  el.id = 'progress-' + id;
  el.innerHTML = `<div class="label"><span>${{escHtml(label)}}</span><span class="cancel-btn" onclick="cancelUpload(${{id}})">\\u00D7</span></div><div class="bar"><div class="bar-fill" id="progress-bar-${{id}}" style="width:0%"></div></div>`;
  mgr.appendChild(el);
  return {{
    update: (pct) => document.getElementById('progress-bar-' + id).style.width = pct + '%',
    complete: () => {{ document.getElementById('progress-bar-' + id).style.width = '100%'; setTimeout(() => el.remove(), 1000); }},
    error: (msg) => {{ el.querySelector('.label span').textContent = 'Failed: ' + msg; el.style.borderColor = 'var(--danger)'; setTimeout(() => el.remove(), 3000); }}
  }};
}}

function cancelUpload(id) {{
  // Remove progress bar (no actual cancel for existing uploads)
  const el = document.getElementById('progress-' + id);
  if (el) el.remove();
}}

// ===== Toast =====
function showToast(msg, type) {{
  const el = document.createElement('div');
  el.className = 'toast' + (type ? ' ' + type : '');
  el.textContent = msg;
  document.body.appendChild(el);
  setTimeout(() => el.remove(), 3000);
}}

// ===== Theme =====
function toggleTheme() {{
  state.theme = state.theme === 'dark' ? 'light' : 'dark';
  document.documentElement.setAttribute('data-theme', state.theme);
  document.getElementById('btnTheme').innerHTML = state.theme === 'dark' ? icons.moon : icons.sun;
  localStorage.setItem('wsaTheme', state.theme);
}}

function initTheme() {{
  const saved = localStorage.getItem('wsaTheme');
  const prefers = window.matchMedia('(prefers-color-scheme:dark)').matches ? 'dark' : 'light';
  state.theme = saved || prefers;
  document.documentElement.setAttribute('data-theme', state.theme);
  document.getElementById('btnTheme').innerHTML = state.theme === 'dark' ? icons.moon : icons.sun;
}}

// ===== View Mode =====
function toggleViewMode() {{
  state.viewMode = state.viewMode === 'grid' ? 'list' : 'grid';
  document.getElementById('btnView').innerHTML = state.viewMode === 'grid' ? icons.list : icons.grid;
  render();
  localStorage.setItem('wsaViewMode', state.viewMode);
}}

function initViewMode() {{
  const saved = localStorage.getItem('wsaViewMode');
  if (saved) state.viewMode = saved;
  document.getElementById('btnView').innerHTML = state.viewMode === 'grid' ? icons.list : icons.grid;
}}

// ===== Sort =====
function toggleSort() {{
  const modes = ['name', 'size', 'date'];
  const idx = modes.indexOf(state.sortBy);
  state.sortBy = modes[(idx + 1) % modes.length];
  sortEntries();
  render();
  showToast('Sorted by: ' + state.sortBy);
}}

function sortEntries() {{
  const entries = state.entries;
  entries.sort((a, b) => {{
    if (a.isDir !== b.isDir) return a.isDir ? -1 : 1;
    let cmp = 0;
    if (state.sortBy === 'name') cmp = a.name.localeCompare(b.name);
    else if (state.sortBy === 'size') cmp = a.size - b.size;
    else if (state.sortBy === 'date') cmp = (a.lastModified || '').localeCompare(b.lastModified || '');
    return state.sortDir === 'asc' ? cmp : -cmp;
  }});
}}

// ===== Keyboard =====
document.addEventListener('keydown', (e) => {{
  const tag = e.target.tagName;
  if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;

  switch(e.key) {{
    case 'ArrowDown': case 'ArrowUp': {{
      e.preventDefault();
      const entries = state.searchResults || state.entries;
      if (entries.length === 0) break;
      let idx = entries.findIndex(e => state.selected.has(e.name));
      if (idx < 0) idx = -1;
      idx += e.key === 'ArrowDown' ? 1 : -1;
      idx = Math.max(0, Math.min(entries.length - 1, idx));
      state.selected.clear();
      state.selected.add(entries[idx].name);
      lastClicked = entries[idx].name;
      render();
      const encName = encodeURIComponent(entries[idx].name);
      document.querySelector('[data-name="' + encName + '"]')?.scrollIntoView({{ block: 'nearest' }});
      break;
    }}
    case 'Enter': {{
      const sel = getSelectedEntries();
      if (sel.length === 1) onItemDblClick(sel[0].name);
      break;
    }}
    case 'Delete': case 'Backspace': {{
      if (state.selected.size > 0) showDeleteDialog();
      break;
    }}
    case 'F2': {{
      const sel = getSelectedEntries();
      if (sel.length === 1) showRenameDialog(sel[0]);
      break;
    }}
    case 'a': case 'A': {{
      if (e.ctrlKey || e.metaKey) {{ e.preventDefault(); selectAll(); }}
      break;
    }}
    case 'c': case 'C': {{
      if (e.ctrlKey || e.metaKey) {{ e.preventDefault(); copySelected(); }}
      break;
    }}
    case 'x': case 'X': {{
      if (e.ctrlKey || e.metaKey) {{ e.preventDefault(); moveSelected(); }}
      break;
    }}
    case 'v': case 'V': {{
      if (e.ctrlKey || e.metaKey) {{ e.preventDefault(); pasteItems(); }}
      break;
    }}
    case 'Escape': {{
      closeContextMenu();
      closeModal();
      closePreviewDirect();
      clearSelection();
      break;
    }}
    case 'v': case 'V': {{
      if (e.ctrlKey || e.metaKey) {{ e.preventDefault(); pasteItems(); }}
      break;
    }}
  }}
}});

// ===== History (popstate) =====
window.addEventListener('popstate', () => loadDir());

// ===== Tabs =====
function addTab() {{
  state.tabs.push({{ path: '/files/', type: 'files', isRoot: false, label: 'User Storage' }});
  switchTab(state.tabs.length - 1);
}}

function switchTab(idx) {{
  if (idx < 0 || idx >= state.tabs.length) return;
  state.activeTab = idx;
  const tab = state.tabs[idx];
  history.pushState(null, '', tab.path);
  loadDir();
  renderTabs();
}}

function closeTab(idx) {{
  if (state.tabs.length <= 1) return;
  state.tabs.splice(idx, 1);
  if (state.activeTab >= state.tabs.length) state.activeTab = state.tabs.length - 1;
  switchTab(state.activeTab);
}}

function renderTabs() {{
  const bar = document.getElementById('tabBar');
  let html = '';
  state.tabs.forEach((tab, i) => {{
    const cls = i === state.activeTab ? 'tab active' : 'tab';
    html += `<div class="${{cls}}" data-tab="${{i}}" onclick="switchTab(${{i}})"><span>${{escHtml(tab.label)}}</span><span class="close-tab" onclick="event.stopPropagation();closeTab(${{i}})">{icons["close"]}</span></div>`;
  }});
  html += '<div class="add-tab" onclick="addTab()" title="New tab">+</div>';
  bar.innerHTML = html;
}}

function updateTabLabel() {{
  const tab = state.tabs[state.activeTab];
  if (!tab) return;
  const parts = state.path.replace(/\\/$/, '').split('/').filter(Boolean);
  tab.label = parts.length > 1 ? parts[parts.length - 1] : (state.type === 'root' ? 'Root' : 'User Storage');
  renderTabs();
}}

// ===== Bookmarks =====
function addBookmark(entry) {{
  const bookmark = {{ name: entry.name, href: entry.href, type: state.type }};
  if (!state.bookmarks.find(b => b.href === bookmark.href)) {{
    state.bookmarks.push(bookmark);
    localStorage.setItem('wsaBookmarks', JSON.stringify(state.bookmarks));
    renderBookmarks();
    showToast('Bookmarked: ' + entry.name);
  }} else {{
    showToast('Already bookmarked');
  }}
}}

function renderBookmarks() {{
  const list = document.getElementById('bookmarkList');
  if (!list) return;
  let html = '';
  state.bookmarks.forEach((b, i) => {{
    html += `<button class="bookmark-item" onclick="navigate('${{b.href}}')"><span>{icons["bookmark"]}</span><span class="label">${{escHtml(b.name)}}</span></button>`;
  }});
  if (state.bookmarks.length === 0) html = '<div style="padding:6px 16px;font-size:11px;color:var(--text3)">No bookmarks yet</div>';
  list.innerHTML = html;
}}

// ===== Terminal =====
function toggleTerminal() {{
  const panel = document.getElementById('terminalPanel');
  panel.classList.toggle('collapsed');
}}

function appendTerminal(text, cls) {{
  const body = document.getElementById('terminalBody');
  const line = document.createElement('div');
  line.className = cls || 'output';
  line.textContent = text;
  body.appendChild(line);
  body.scrollTop = body.scrollHeight;
}}

async function runCommand() {{
  const input = document.getElementById('terminalInput');
  const cmd = input.value.trim();
  if (!cmd) return;
  input.value = '';
  state.terminalHistory.push(cmd);
  state.terminalCmdIdx = state.terminalHistory.length;
  appendTerminal('$ ' + cmd, 'cmd');
  try {{
    const method = cmd.split(' ')[0].toUpperCase();
    const args = cmd.substring(method.length).trim();
    if (method === 'ls' || method === 'dir') {{
      const resp = await propfind(state.path);
      resp.forEach(e => {{
        const prefix = e.isDir ? 'd ' : 'f ';
        const size = e.isDir ? '-' : formatSize(e.size);
        appendTerminal(prefix + size.padStart(10) + '  ' + e.name);
      }});
    }} else if (method === 'cd') {{
      if (args === '..') navUp();
      else if (args.startsWith('/')) navigate(args);
      else navigate(state.path + args + '/');
    }} else if (method === 'pwd') {{
      appendTerminal(state.path);
    }} else if (method === 'mkdir') {{
      await webdavRequest('MKCOL', state.path + args);
      await loadDir();
      appendTerminal('Created: ' + args);
    }} else if (method === 'rm' || method === 'delete') {{
      await webdavRequest('DELETE', state.path + args);
      await loadDir();
      appendTerminal('Deleted: ' + args);
    }} else if (method === 'touch') {{
      await webdavRequest('PUT', state.path + args, {{ body: '' }});
      await loadDir();
      appendTerminal('Created: ' + args);
    }} else if (method === 'cat' || method === 'head') {{
      const res = await webdavRequest('GET', state.path + args);
      const text = await res.text();
      appendTerminal(text.substring(0, 4096));
    }} else if (method === 'help') {{
      appendTerminal('Commands: ls, cd, pwd, mkdir, rm, touch, cat, clear, help');
    }} else if (method === 'clear') {{
      document.getElementById('terminalBody').innerHTML = '';
    }} else {{
      appendTerminal('Unknown command: ' + method + '. Type help for available commands.', 'error');
    }}
  }} catch (e) {{
    appendTerminal('Error: ' + e.message, 'error');
  }}
}}

// ===== Hex Viewer =====
async function openHexView(entry) {{
  if (entry.isDir) {{ showToast('Cannot hex view a directory', 'error'); return; }}
  if (entry.size > 5 * 1024 * 1024) {{ showToast('File too large for hex view (max 5MB)', 'error'); return; }}
  try {{
    const res = await webdavRequest('GET', entry.href);
    const buf = await res.arrayBuffer();
    const bytes = new Uint8Array(buf);
    let hex = '';
    const lines = Math.min(Math.ceil(bytes.length / 16), 4096);
    for (let i = 0; i < lines; i++) {{
      const offset = (i * 16).toString(16).padStart(8, '0');
      let hexPart = '';
      let asciiPart = '';
      for (let j = 0; j < 16; j++) {{
        const idx = i * 16 + j;
        if (idx < bytes.length) {{
          const b = bytes[idx];
          hexPart += b.toString(16).padStart(2, '0') + ' ';
          asciiPart += (b >= 32 && b < 127) ? String.fromCharCode(b) : '.';
        }} else {{
          hexPart += '   ';
          asciiPart += ' ';
        }}
        if (j === 7) hexPart += ' ';
      }}
      hex += `<span class="offset">${{offset}}</span><span class="hex">${{hexPart}}</span><span class="ascii">${{asciiPart}}</span>\\n`;
    }}
    if (bytes.length > lines * 16) hex += `\\n... (${{formatSize(bytes.length - lines * 16)}} more)`;
    document.getElementById('previewName').textContent = entry.name + ' (Hex)';
    document.getElementById('previewBody').innerHTML = `<div class="hex-view">${{hex}}</div>`;
    document.getElementById('previewOverlay').classList.add('show');
  }} catch (e) {{
    showToast('Hex view error: ' + e.message, 'error');
  }}
}}

// ===== Batch Rename =====
function showBatchRenameDialog() {{
  const sel = getSelectedEntries();
  if (sel.length === 0) {{ showToast('Select files first', 'error'); return; }}
  const body = `
    <div style="margin-bottom:8px;font-size:12px;color:var(--text2)">${{sel.length}} file(s) selected</div>
    <div style="display:flex;gap:8px;margin-bottom:8px">
      <select id="batchMode" onchange="updateBatchPreview()" style="width:120px">
        <option value="replace">Find & Replace</option>
        <option value="prefix">Add Prefix</option>
        <option value="suffix">Add Suffix</option>
        <option value="number">Number Sequence</option>
      </select>
    </div>
    <input type="text" id="batchFind" placeholder="Find text" oninput="updateBatchPreview()" style="margin-bottom:8px">
    <input type="text" id="batchReplace" placeholder="Replace with" oninput="updateBatchPreview()" style="margin-bottom:8px">
    <div class="rename-preview" id="batchPreview"></div>
  `;
  showModal('Batch Rename', body, `
    <button class="btn btn-secondary" onclick="closeModal()">Cancel</button>
    <button class="btn btn-primary" onclick="executeBatchRename()">Rename</button>
  `);
  updateBatchPreview();
}}

function updateBatchPreview() {{
  const sel = getSelectedEntries();
  const mode = document.getElementById('batchMode')?.value || 'replace';
  const find = document.getElementById('batchFind')?.value || '';
  const replace = document.getElementById('batchReplace')?.value || '';
  const preview = document.getElementById('batchPreview');
  if (!preview) return;
  let html = '';
  sel.forEach((e, i) => {{
    let newName = e.name;
    if (mode === 'replace' && find) newName = e.name.split(find).join(replace);
    else if (mode === 'prefix') newName = replace + e.name;
    else if (mode === 'suffix') newName = e.name + replace;
    else if (mode === 'number') newName = (replace || '') + String(i + 1).padStart(3, '0') + (find ? '.' + e.name.split('.').pop() : '');
    html += `<div class="rename-row"><span class="old">${{escHtml(e.name)}}</span><span class="arrow">\\u2192</span><span class="new">${{escHtml(newName)}}</span></div>`;
  }});
  preview.innerHTML = html;
}}

async function executeBatchRename() {{
  const sel = getSelectedEntries();
  const mode = document.getElementById('batchMode')?.value || 'replace';
  const find = document.getElementById('batchFind')?.value || '';
  const replace = document.getElementById('batchReplace')?.value || '';
  closeModal();
  let count = 0;
  for (let i = 0; i < sel.length; i++) {{
    const e = sel[i];
    let newName = e.name;
    if (mode === 'replace' && find) newName = e.name.split(find).join(replace);
    else if (mode === 'prefix') newName = replace + e.name;
    else if (mode === 'suffix') newName = e.name + replace;
    else if (mode === 'number') newName = (replace || '') + String(i + 1).padStart(3, '0') + (find ? '.' + e.name.split('.').pop() : '');
    if (newName !== e.name) {{
      try {{
        const dest = state.path + newName;
        await webdavRequest('MOVE', e.href, {{ headers: {{ Destination: new URL(dest, window.location.origin).href, Overwrite: 'T' }} }});
        count++;
      }} catch (err) {{
        showToast('Rename error: ' + e.name + ': ' + err.message, 'error');
      }}
    }}
  }}
  await loadDir();
  showToast(`Renamed ${{count}} file(s)`);
}}

// ===== Enhanced Search =====
function toggleRegex() {{
  state.regexSearch = !state.regexSearch;
  document.getElementById('btnRegex').style.color = state.regexSearch ? 'var(--primary)' : '';
  document.getElementById('btnRegex').style.background = state.regexSearch ? 'var(--surface)' : '';
  performSearch();
}}

function performSearch() {{
  const q = document.getElementById('searchInput').value.trim();
  state.searchQuery = q;
  if (!q) {{ state.searchResults = null; render(); return; }}
  try {{
    const re = state.regexSearch ? new RegExp(q, 'i') : null;
    state.searchResults = state.entries.filter(e => {{
      if (state.regexSearch && re) return re.test(e.name);
      return e.name.toLowerCase().includes(q.toLowerCase());
    }});
  }} catch (e) {{
    state.searchResults = state.entries.filter(e => e.name.toLowerCase().includes(q.toLowerCase()));
  }}
  render();
}}

// ===== Enhanced Properties =====
function showProperties(entry) {{
  const ext = entry.name.split('.').pop().toLowerCase();
  const hexHash = entry.etag ? entry.etag.replace(/"/g, '') : '-';
  const permStr = entry.isDir ? 'drwxr-xr-x' : '-rw-r--r--';
  showModal('Properties', `
    <div style="font-size:13px;line-height:2">
      <div><strong>Name:</strong> <span style="color:var(--text2)">${{escHtml(entry.name)}}</span></div>
      <div><strong>Type:</strong> <span style="color:var(--text2)">${{entry.isDir ? 'Directory' : (guessType(entry.name) + ' (.' + ext + ')')}}</span></div>
      <div><strong>Size:</strong> <span style="color:var(--text2)">${{entry.isDir ? '-' : formatSize(entry.size) + ' (' + entry.size.toLocaleString() + ' bytes)'}}</span></div>
      <div><strong>Modified:</strong> <span style="color:var(--text2)">${{formatDate(entry.lastModified)}}</span></div>
      <div><strong>MIME:</strong> <span style="color:var(--text2)">${{entry.contentType || 'unknown'}}</span></div>
      <div><strong>ETag:</strong> <span style="color:var(--text2);font-family:monospace;font-size:12px">${{hexHash}}</span></div>
      <div><strong>Perms:</strong> <span style="color:var(--text2);font-family:monospace">${{permStr}}</span></div>
      <div><strong>Path:</strong> <span style="color:var(--text2);word-break:break-all;font-size:11px">${{entry.href}}</span></div>
    </div>`, `
    ${{!entry.isDir ? '<button class="btn btn-secondary" onclick="closeModal();openHexView(getSelectedEntries()[0]||state.entries.find(e=>e.name===\\'' + entry.name + '\\'))">Hex View</button>' : ''}}
    <button class="btn btn-secondary" onclick="closeModal()">Close</button>
  `);
}}

// ===== Init =====
async function init() {{
  initTheme();
  initViewMode();
  sortEntries();
  renderTabs();
  renderBookmarks();
  await loadDir();
}}

document.addEventListener('DOMContentLoaded', init);
</script>
</body>
</html>'''
    return html

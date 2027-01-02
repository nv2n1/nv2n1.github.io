---
title: "kdk_KMenuButton(3)"
name: "kdk_kmenubutton"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kmenubutton/"
description: "kdk::KMenuButton – 下拉菜单按钮"
---

<p>kdk::KMenuButton – 下拉菜单按钮</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kmenubutton.h&gt;</code></pre><p>Inherits QToolButton, and ThemeController.</p><h3>Public Member Functions</h3><p>KMenuButton (QWidget *parent=nullptr) QMenu * menu () 获取主菜单 QMenu * themeMenu () 获取主题菜单 QAction * settingAction () 获取设置action QAction * themeAction () 获取主题Action QAction * assistAction () 获取帮助Action QAction * aboutAction () 获取关于Action QAction * feedbackAction () 获取意见反馈Action QAction * quitAction () 获取离开Action QAction * autoAction () 获取跟随主题Action QAction * lightAction () 获取浅色主题Action QAction * darkAction () 获取深色Action</p><h3>Protected Member Functions</h3><p>void changeTheme () override void paintEvent (QPaintEvent *painteEvent) QSize sizeHint () const override</p><h2>Detailed Description</h2>
<p>下拉菜单按钮</p>

<p><b>Since</b></p>
<p>1.0.0</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

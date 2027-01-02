---
title: "kdk_KWindowButtonBar(3)"
name: "kdk_kwindowbuttonbar"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kwindowbuttonbar/"
description: "kdk::KWindowButtonBar – 窗口三联按钮和菜单按钮的集合"
---

<p>kdk::KWindowButtonBar – 窗口三联按钮和菜单按钮的集合</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kwindowbuttonbar.h&gt;</code></pre><p>Inherits QFrame.</p><h3>Signals</h3><p>void doubleClick () 双击会发出双击信号，父widget可以绑定相应槽函数</p><h3>Public Member Functions</h3><p>KWindowButtonBar (QWidget *parent=nullptr) QPushButton * minimumButton () 获取最小化按钮 QPushButton * maximumButton () 获取最大化按钮 QPushButton * closeButton () 获取关闭按钮 KMenuButton * menuButton () 获取菜单按钮 MaximumButtonState maximumButtonState () 获取最大化按钮的状态(最大化/恢复) void setMaximumButtonState (MaximumButtonState state) 设置最大化按钮图标状态（最大化/恢复） void setFollowMode (bool flag) 设置是否遵循模式 bool followMode () 返回是否遵循模式 void setSplitScreenGeometry (QRect rect) setSplitScreenGeometry</p><h3>Protected Member Functions</h3><p>void mouseDoubleClickEvent (QMouseEvent *event) bool eventFilter (QObject *watched, QEvent *event) QSize sizeHint () const override</p><h2>Detailed Description</h2>
<p>窗口三联按钮和菜单按钮的集合</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

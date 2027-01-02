---
title: "kdk_KTitleWindow(3)"
name: "kdk_ktitlewindow"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ktitlewindow/"
description: "kdk::KTitleWindow"
---

<p>kdk::KTitleWindow</p> <h2>SYNOPSIS</h2>
<p>Inherits QWidget.</p><h3>Public Member Functions</h3><p>KTitleWindow (QWidget *parent=nullptr) KPushButton * addButton () 获取添加按钮 QPushButton * colorButton () 获取颜色按钮 QPushButton * menuButton () 获取menu按钮 QWidget * baseWidget () 获取widget void setTitleColor (QColor color) 设置标题颜色</p><h3>Protected Member Functions</h3><pre><code>void resizeEvent (QResizeEvent *event)
void paintEvent (QPaintEvent *event)
bool eventFilter (QObject *watched, QEvent *event)</code></pre><h2>Member Function Documentation</h2> <h3><b>KPushButton</b> * kdk::KTitleWindow::addButton ()</h3>
<p>获取添加按钮</p>
<p><b>Returns</b></p>  <h3>QWidget * kdk::KTitleWindow::baseWidget ()</h3>
<p>获取widget</p>
<p><b>Returns</b></p>  <h3>QPushButton * kdk::KTitleWindow::colorButton ()</h3>
<p>获取颜色按钮</p>
<p><b>Returns</b></p>  <h3>QPushButton * kdk::KTitleWindow::menuButton ()</h3>
<p>获取menu按钮</p>
<p><b>Returns</b></p>  <h3>void kdk::KTitleWindow::setTitleColor (QColor color)</h3>
<p>设置标题颜色</p>
<p><b>Parameters</b></p>
<p><i>color</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

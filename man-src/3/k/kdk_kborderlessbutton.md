---
title: "kdk_KBorderlessButton(3)"
name: "kdk_kborderlessbutton"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kborderlessbutton/"
description: "kdk::KBorderlessButton – 无边框按钮"
---

<p>kdk::KBorderlessButton – 无边框按钮</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kborderlessbutton.h&gt;</code></pre><p>Inherits QPushButton.</p><h3>Public Member Functions</h3><p>KBorderlessButton (QWidget *parent=nullptr) KBorderlessButton (const QString &amp;text, QWidget *parent=nullptr) KBorderlessButton (const QIcon &amp;icon, const QString &amp;text, QWidget *parent=nullptr) KBorderlessButton (const QIcon &amp;icon, QWidget *parent=nullptr) void setIcon (const QIcon &amp;icon) 设置按钮图标</p><h3>Protected Member Functions</h3><p>bool eventFilter (QObject *watched, QEvent *event) void paintEvent (QPaintEvent *event) QSize sizeHint () const</p><h2>Detailed Description</h2>
<p>无边框按钮</p>

<p><b>Since</b></p>
<p>1.0.0</p>
<p><b>Examples</b> <br/> <b>testPushbutton/widget.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

---
title: "kdk_KIconBar(3)"
name: "kdk_kiconbar"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kiconbar/"
description: "kdk::KIconBar – 图标和标题组合控件"
---

<p>kdk::KIconBar – 图标和标题组合控件</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kiconbar.h&gt;</code></pre><p>Inherits QFrame.</p><h3>Signals</h3><p>void doubleClick () 双击会发出双击信号，父widget可以绑定相应槽函数</p><h3>Public Member Functions</h3><p>KIconBar (QWidget *parent=nullptr) KIconBar (const QString &amp;iconName, const QString &amp;text, QWidget *parent=nullptr) void setIcon (const QString &amp;iconName) 设置图标 void setIcon (const QIcon &amp;icon) 设置图标 void setWidgetName (const QString &amp;widgetName) 设置标题 QLabel * nameLabel () 获取标题label QLabel * iconLabel () 获取图标label</p><h3>Protected Member Functions</h3><p>void mouseDoubleClickEvent (QMouseEvent *event) void resizeEvent (QResizeEvent *event) QSize sizeHint () const override</p><h2>Detailed Description</h2>
<p>图标和标题组合控件</p>

<p><b>Since</b></p>
<p>1.0.0</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

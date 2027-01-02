---
title: "kdk_KFileWidget(3)"
name: "kdk_kfilewidget"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kfilewidget/"
description: "kdk::KFileWidget – The KFileWidget class."
---

<p>kdk::KFileWidget – The <b>KFileWidget</b> class.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kfilewidget.h&gt;</code></pre><p>Inherits QWidget.</p><h3>Signals</h3><pre><code>void clicked ()</code></pre><h3>Public Member Functions</h3><p>KFileWidget (QWidget *parent=nullptr) void setMainText (QString str) 设置主要文本 void setSubText (QString str) 设置次级文本 void setIcon (QIcon icon) 设置图片 void setBorderRadius (int radius) 设置圆角 void setBorderRadius (int bottomLeft, int topLeft, int topRight, int bottomRight) 设置圆角</p><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *event)
bool eventFilter (QObject *watched, QEvent *event)</code></pre><h2>Detailed Description</h2>
<p>The <b>KFileWidget</b> class.</p>

<p><b>Since</b></p>
<p>2.4.1.0</p> <h2>Member Function Documentation</h2> <h3>void kdk::KFileWidget::setBorderRadius (int bottomLeft, int topLeft, int topRight, int bottomRight)</h3>
<p>设置圆角</p>
<p><b>Parameters</b></p>
<p><i>bottomLeft</i>
<br/>
<i>topLeft</i>
<br/>
<i>topRight</i>
<br/>
<i>bottomRight</i></p> <h3>void kdk::KFileWidget::setBorderRadius (int radius)</h3>
<p>设置圆角</p>
<p><b>Parameters</b></p>
<p><i>radius</i></p> <h3>void kdk::KFileWidget::setIcon (QIcon icon)</h3>
<p>设置图片</p>
<p><b>Parameters</b></p>
<p><i>icon</i></p> <h3>void kdk::KFileWidget::setMainText (QString str)</h3>
<p>设置主要文本</p>
<p><b>Parameters</b></p>
<p><i>str</i></p> <h3>void kdk::KFileWidget::setSubText (QString str)</h3>
<p>设置次级文本</p>
<p><b>Parameters</b></p>
<p><i>str</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

---
title: "kdk_KAddFileButton(3)"
name: "kdk_kaddfilebutton"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kaddfilebutton/"
description: "kdk::KAddFileButton – 选择文件的按钮"
---

<p>kdk::KAddFileButton – 选择文件的按钮</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kaddfilebutton.h&gt;</code></pre><p>Inherits QPushButton.</p><h3>Public Member Functions</h3><p>KAddFileButton (QWidget *parent=nullptr) void setText (QString str) 设置文本 QFileDialog * fileDialog () 获取filedialog void setNameFilter (const QString &amp;filter) 将文件对话框中使用的过滤器设置为给定的过滤器。 void setNameFilters (const QStringList &amp;filters) 设置文件对话框中使用的过滤器。</p><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *event)
bool eventFilter (QObject *watched, QEvent *event)
void mouseMoveEvent (QMouseEvent *event)
void mousePressEvent (QMouseEvent *event)
void mouseReleaseEvent (QMouseEvent *event)</code></pre><h2>Detailed Description</h2>
<p>选择文件的按钮</p>

<p><b>Since</b></p>
<p>2.4.1.0</p> <h2>Member Function Documentation</h2> <h3>QFileDialog * kdk::KAddFileButton::fileDialog ()</h3>
<p>获取filedialog</p>
<p><b>Returns</b></p>
<p>QFileDialog</p> <h3>void kdk::KAddFileButton::setNameFilter (const QString &amp; filter)</h3>
<p>将文件对话框中使用的过滤器设置为给定的过滤器。</p>
<p><b>Parameters</b></p>
<p><i>filter</i></p> <h3>void kdk::KAddFileButton::setNameFilters (const QStringList &amp; filters)</h3>
<p>设置文件对话框中使用的过滤器。</p>
<p><b>Parameters</b></p>
<p><i>filters</i></p> <h3>void kdk::KAddFileButton::setText (QString str)</h3>
<p>设置文本</p>
<p><b>Parameters</b></p>
<p><i>str</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

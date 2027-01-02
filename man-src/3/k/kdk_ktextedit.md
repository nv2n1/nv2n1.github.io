---
title: "kdk_KTextEdit(3)"
name: "kdk_ktextedit"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ktextedit/"
description: "kdk::KTextEdit – 继承QTextEdit"
---

<p>kdk::KTextEdit – 继承QTextEdit</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ktextedit.h&gt;</code></pre><p>Inherits QTextEdit.</p><h3>Public Member Functions</h3><p>KTextEdit (QWidget *parent=nullptr) void setLabelVisible (bool flag) 设置label是否可见 void setPixmap (const QPixmap &amp;pixmap) 设置图标 const QPixmap * pixmap () const 获取图标 void setLabelText (const QString &amp;text) 设置label文本 void setReadOnly (bool ro) 设置是否可编辑状态</p><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *event)</code></pre><h2>Detailed Description</h2>
<p>继承QTextEdit</p>

<p><b>Since</b></p>
<p>2.4.1.0</p> <h2>Member Function Documentation</h2> <h3>const QPixmap * kdk::KTextEdit::pixmap () const</h3>
<p>获取图标</p>
<p><b>Returns</b></p>  <h3>void kdk::KTextEdit::setLabelText (const QString &amp; text)</h3>
<p>设置label文本</p>
<p><b>Parameters</b></p>
<p><i>text</i></p> <h3>void kdk::KTextEdit::setLabelVisible (bool flag)</h3>
<p>设置label是否可见</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KTextEdit::setPixmap (const QPixmap &amp; pixmap)</h3>
<p>设置图标</p>
<p><b>Parameters</b></p>
<p><i>pixmap</i></p> <h3>void kdk::KTextEdit::setReadOnly (bool ro)</h3>
<p>设置是否可编辑状态</p>
<p><b>Parameters</b></p>
<p><i>ro</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

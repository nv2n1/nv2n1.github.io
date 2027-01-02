---
title: "kdk_KTag(3)"
name: "kdk_ktag"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ktag/"
description: "kdk::KTag – 提供四种样式的标签，响应系统主题色变化"
---

<p>kdk::KTag – 提供四种样式的标签，响应系统主题色变化</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ktag.h&gt;</code></pre><p>Inherits QPushButton.</p><h3>Public Member Functions</h3><p>KTag (QWidget *parent=nullptr) void setClosable (bool) 设置关闭按钮是否可见 bool closable () 返回关闭按钮是否可见 void setText (const QString &amp;) 设置文本 QString text () 获取当前文本 void setTagStyle (TagStyle) 设置tag样式 TagStyle tagStyle () 获取当前tag样式 void setBackgroundColor (QColor color) 设置背景颜色 void setTranslucent (bool flag) 设置半透明 bool translucent () 获取是否启用半透明</p><h3>Protected Member Functions</h3><p>void paintEvent (QPaintEvent *event) QSize sizeHint () const override</p><h2>Detailed Description</h2>
<p>提供四种样式的标签，响应系统主题色变化</p>

<p><b>Since</b></p>
<p>1.0.0</p> <h2>Member Function Documentation</h2> <h3>bool kdk::KTag::closable ()</h3>
<p>返回关闭按钮是否可见</p>
<p><b>Returns</b></p>
<p>bool</p> <h3>void kdk::KTag::setBackgroundColor (QColor color)</h3>
<p>设置背景颜色</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>
<p><b>Since</b></p>
<p>2.4.1.0</p> <h3>void kdk::KTag::setTranslucent (bool flag)</h3>
<p>设置半透明</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>
<p><b>Since</b></p>
<p>2.4.1.0</p> <h3><b>TagStyle</b> kdk::KTag::tagStyle ()</h3>
<p>获取当前tag样式</p>
<p><b>Returns</b></p>
<p>TagStyle</p> <h3>QString kdk::KTag::text ()</h3>
<p>获取当前文本</p>
<p><b>Returns</b></p>
<p>QString</p> <h3>bool kdk::KTag::translucent ()</h3>
<p>获取是否启用半透明</p>
<p><b>Returns</b></p>
<p>bool</p>
<p><b>Since</b></p>
<p>2.4.1.0</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

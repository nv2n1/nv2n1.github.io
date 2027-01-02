---
title: "kdk_KColorButton(3)"
name: "kdk_kcolorbutton"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kcolorbutton/"
description: "kdk::KColorButton – 提供用于设置颜色和样式的按钮，以适用于不同的场景。"
---

<p>kdk::KColorButton – 提供用于设置颜色和样式的按钮，以适用于不同的场景。</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kcolorbutton.h&gt;</code></pre><p>Inherits QPushButton.</p><h3>Public Types</h3><p>enum ButtonType { Circle, RoundedRect, CheckedRect } KColorButton提供三种不同的样式</p><h3>Public Member Functions</h3><p>KColorButton (QWidget *parent=nullptr) void setBackgroundColor (QColor color) 设置colorButton背景色 QColor backgroundColor () 返回colorButton背景色 void setBorderRadius (int radious) 设置圆角(RoundedRect，CheckedRect类型生效) int borderRadius () 返回圆角 void setButtonType (KColorButton::ButtonType type) 设置colorButton类型 KColorButton::ButtonType buttonType () 返回colorButton类型</p><h3>Protected Member Functions</h3><p>void paintEvent (QPaintEvent *) override QSize sizeHint () const override</p><h2>Detailed Description</h2>
<p>提供用于设置颜色和样式的按钮，以适用于不同的场景。</p>

<p><b>Since</b></p>
<p>2.0.2.1</p> <h2>Member Function Documentation</h2> <h3>QColor kdk::KColorButton::backgroundColor ()</h3>
<p>返回colorButton背景色</p>
<p><b>Returns</b></p>  <h3>int kdk::KColorButton::borderRadius ()</h3>
<p>返回圆角</p>
<p><b>Returns</b></p>  <h3><b>KColorButton::ButtonType</b> kdk::KColorButton::buttonType ()</h3>
<p>返回colorButton类型</p>
<p><b>Returns</b></p>  <h3>void kdk::KColorButton::setBackgroundColor (QColor color)</h3>
<p>设置colorButton背景色</p>
<p><b>Parameters</b></p>
<p><i>color</i></p> <h3>void kdk::KColorButton::setBorderRadius (int radious)</h3>
<p>设置圆角(RoundedRect，CheckedRect类型生效)</p>
<p><b>Parameters</b></p>
<p><i>radious</i></p> <h3>void kdk::KColorButton::setButtonType (<b>KColorButton::ButtonType</b> type)</h3>
<p>设置colorButton类型</p>
<p><b>Parameters</b></p>
<p><i>type</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

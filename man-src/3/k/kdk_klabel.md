---
title: "kdk_KLabel(3)"
name: "kdk_klabel"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_klabel/"
description: "kdk::KLabel – 继承qlabel"
---

<p>kdk::KLabel – 继承qlabel</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;klabel.h&gt;</code></pre><p>Inherits QLabel.</p><h3>Signals</h3><p>void enterWidget () 鼠标进入信号 void leaveWidget () 鼠标离开信号 void clicked (bool clicked) 鼠标点击信号 void doubleClicked () 鼠标双击信号</p><h3>Public Member Functions</h3><p>KLabel (QWidget *parent=nullptr) void setLabelType (KLabelType type=KLabelType::DataType) 设置label类型，NormalType和IconAndTextType void setDataHightColor (bool flag) 设置是否启用文本/图标高亮色 void setPixmap (const QPixmap &amp;pixmap) 设置图标pixmap void setPixmap (QIcon icon, int width, int height) 设置图标icon const QPixmap * pixmap () const 获取图标 void setText (const QString &amp;str) 设置文本 QString text () 获取文本 void setBackgroundColor (bool flag, QColor color=Qt::white) 设置背景颜色 void setHighlightBackground (bool flag) 设置是否启用背景高亮色 void setBorderRadius (int bottomLeft, int topLeft, int topRight, int bottomRight) 设置圆角 void setBorderRadius (int radius) 设置圆角 void setWordWrap (bool flag) 设置是否启用换行 bool wordWrap () 获取是否启用换行 void setFontColor (QColor color) 设置字体颜色 void setFontColorRole (QPalette::ColorRole role) 设置字体颜色colorRole void setTristate (bool flag) 设置三态是否开启 bool isTristate () 获取三态是否开启</p><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *event)
QSize sizeHint () const
void resizeEvent (QResizeEvent *event)
virtual void enterEvent (QEvent *event)
virtual void leaveEvent (QEvent *event)
void mousePressEvent (QMouseEvent *event)
void mouseReleaseEvent (QMouseEvent *event)
void mouseDoubleClickEvent (QMouseEvent *event)</code></pre><h2>Detailed Description</h2>
<p>继承qlabel</p>

<p><b>Since</b></p>
<p>2.4.1.0</p> <h2>Member Function Documentation</h2> <h3>void kdk::KLabel::clicked (bool clicked) [signal]<b></b></h3>
<p>鼠标点击信号</p>
<p><b>Parameters</b></p>
<p><i>clicked</i></p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>void kdk::KLabel::doubleClicked () [signal]<b></b></h3>
<p>鼠标双击信号</p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>void kdk::KLabel::enterWidget () [signal]<b></b></h3>
<p>鼠标进入信号</p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>bool kdk::KLabel::isTristate ()</h3>
<p>获取三态是否开启</p>
<p><b>Returns</b></p>  <p><b>Since</b></p>
<p>3.0.1.0</p> <h3>void kdk::KLabel::leaveWidget () [signal]<b></b></h3>
<p>鼠标离开信号</p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>const QPixmap * kdk::KLabel::pixmap () const</h3>
<p>获取图标</p>
<p><b>Returns</b></p>  <h3>void kdk::KLabel::setBackgroundColor (bool flag, QColor color = Qt::white<b>)</b></h3>
<p>设置背景颜色</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KLabel::setBorderRadius (int bottomLeft, int topLeft, int topRight, int bottomRight)</h3>
<p>设置圆角</p>
<p><b>Parameters</b></p>
<p><i>bottomLeft</i>
<br/>
<i>topLeft</i>
<br/>
<i>topRight</i>
<br/>
<i>bottomRight</i></p> <h3>void kdk::KLabel::setBorderRadius (int radius)</h3>
<p>设置圆角</p>
<p><b>Parameters</b></p>
<p><i>radius</i></p> <h3>void kdk::KLabel::setDataHightColor (bool flag)</h3>
<p>设置是否启用文本/图标高亮色</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KLabel::setFontColor (QColor color)</h3>
<p>设置字体颜色</p>
<p><b>Parameters</b></p>
<p><i>color</i></p>
<p><b>Since</b></p>
<p>2.5.2.0</p> <h3>void kdk::KLabel::setFontColorRole (QPalette::ColorRole role)</h3>
<p>设置字体颜色colorRole</p>
<p><b>Parameters</b></p>
<p><i>role</i></p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>void kdk::KLabel::setHighlightBackground (bool flag)</h3>
<p>设置是否启用背景高亮色</p>
<p><b>Since</b></p>
<p>2.5.2.0</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KLabel::setLabelType (KLabelType type = KLabelType::DataType<i>)</i></h3>
<p>设置label类型，NormalType和IconAndTextType</p>
<p><b>Parameters</b></p>
<p><i>type</i></p> <h3>void kdk::KLabel::setPixmap (const QPixmap &amp; pixmap)</h3>
<p>设置图标pixmap</p>
<p><b>Parameters</b></p>
<p><i>pixmap</i></p> <h3>void kdk::KLabel::setPixmap (QIcon icon, int width, int height)</h3>
<p>设置图标icon</p>
<p><b>Parameters</b></p>
<p><i>icon</i></p>
<p><b>Since</b></p>
<p>2.5.2.0-0k0.3</p> <h3>void kdk::KLabel::setText (const QString &amp; str)</h3>
<p>设置文本</p>
<p><b>Since</b></p>
<p>2.5.2.0</p>
<p><b>Parameters</b></p>
<p><i>str</i></p> <h3>void kdk::KLabel::setTristate (bool flag)</h3>
<p>设置三态是否开启</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>void kdk::KLabel::setWordWrap (bool flag)</h3>
<p>设置是否启用换行</p>
<p><b>Since</b></p>
<p>2.5.2.0</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>QString kdk::KLabel::text ()</h3>
<p>获取文本</p>
<p><b>Since</b></p>
<p>2.5.2.0</p>
<p><b>Returns</b></p>
 <h3>bool kdk::KLabel::wordWrap ()</h3>
<p>获取是否启用换行</p>
<p><b>Since</b></p>
<p>2.5.2.0</p>
<p><b>Returns</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

---
title: "kdk_KIntroWidget(3)"
name: "kdk_kintrowidget"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kintrowidget/"
description: "kdk::KIntroWidget"
---

<p>kdk::KIntroWidget</p> <h2>SYNOPSIS</h2>
<p>Inherits QWidget.</p><h3>Signals</h3><pre><code>void rightClick (QPoint point)</code></pre><h3>Public Member Functions</h3><p>KIntroWidget (QWidget *parent=nullptr) void setViewType (ViewType type) 设置视图样式 void setMainLabel (QString str) 设置主文本 void setSubLabel (QString str) 设置次级文本 void setBorderRadius (int radius) 设置圆角 void setBorderRadius (int bottomLeft, int topLeft, int topRight, int bottomRight) 设置圆角 void setTitleColor (QColor color) 设置标题颜色</p><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *event)
bool eventFilter (QObject *watched, QEvent *event)
QSize sizeHint () const override
void mousePressEvent (QMouseEvent *event)
void mouseReleaseEvent (QMouseEvent *event)</code></pre><h2>Member Function Documentation</h2> <h3>void kdk::KIntroWidget::setBorderRadius (int bottomLeft, int topLeft, int topRight, int bottomRight)</h3>
<p>设置圆角</p>
<p><b>Parameters</b></p>
<p><i>bottomLeft</i>
<br/>
<i>topLeft</i>
<br/>
<i>topRight</i>
<br/>
<i>bottomRight</i></p> <h3>void kdk::KIntroWidget::setBorderRadius (int radius)</h3>
<p>设置圆角</p>
<p><b>Parameters</b></p>
<p><i>radius</i></p> <h3>void kdk::KIntroWidget::setMainLabel (QString str)</h3>
<p>设置主文本</p>
<p><b>Parameters</b></p>
<p><i>str</i></p> <h3>void kdk::KIntroWidget::setSubLabel (QString str)</h3>
<p>设置次级文本</p>
<p><b>Parameters</b></p>
<p><i>str</i></p> <h3>void kdk::KIntroWidget::setTitleColor (QColor color)</h3>
<p>设置标题颜色</p>
<p><b>Parameters</b></p>
<p><i>color</i></p> <h3>void kdk::KIntroWidget::setViewType (ViewType type)</h3>
<p>设置视图样式</p>
<p><b>Parameters</b></p>
<p><i>type</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

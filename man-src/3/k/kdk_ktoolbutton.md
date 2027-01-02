---
title: "kdk_KToolButton(3)"
name: "kdk_ktoolbutton"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ktoolbutton/"
description: "kdk::KToolButton – 提供了一个快速访问按钮，暂不支持显示文本"
---

<p>kdk::KToolButton – 提供了一个快速访问按钮，暂不支持显示文本</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ktoolbutton.h&gt;</code></pre><p>Inherits QToolButton.</p><h3>Signals</h3><pre><code>void checkedChanged (bool checked)</code></pre><h3>Public Member Functions</h3><p>KToolButton (QWidget *parent) KToolButtonType type () 返回类型 void setType (KToolButtonType type) 设置类型 void setIcon (const QIcon &amp;icon) 设置Icon void setLoading (bool flag) 设置正在加载状态,仅不带箭头的toolbuttuon支持该状态 bool isLoading () 返回是否正在加载 QIcon icon () 获取Icon void setArrow (bool flag) 设置是否显示向下箭头，默认不显示 bool hasArrow () const 返回是否显示箭头 void setIconColor (bool flag, QColor color) 设置图标颜色 void setBorderRadius (int bottomLeft, int topLeft, int topRight, int bottomRight) setBorderRadius void setBackgroundColorEnabled (bool flag) setBackgroundColorEnabled bool backgroundColorEnabled () backgroundColorEnabled</p><h3>Protected Member Functions</h3><pre><code>bool eventFilter (QObject *watched, QEvent *event)
QSize sizeHint () const
void paintEvent (QPaintEvent *event)</code></pre><h2>Detailed Description</h2>
<p>提供了一个快速访问按钮，暂不支持显示文本</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

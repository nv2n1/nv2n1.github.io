---
title: "kdk_KBallonTip(3)"
name: "kdk_kballontip"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kballontip/"
description: "kdk::KBallonTip – 消息提示框，支持五种样式"
---

<p>kdk::KBallonTip – 消息提示框，支持五种样式</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kballontip.h&gt;</code></pre><p>Inherits QWidget.</p><h3>Public Member Functions</h3><p>KBallonTip (QWidget *parent=nullptr) KBallonTip (const QString &amp;content, const TipType &amp;type, QWidget *parent=nullptr) void showInfo () 显示时间完毕后消失 void setTipType (const TipType &amp;type) 设置类型 TipType tipType () 返回类型 void setText (const QString &amp;text) 设置文本内容 QString text () text void setContentsMargins (int left, int top, int right, int bottom) 设置内容边距 void setContentsMargins (const QMargins &amp;margins) 设置内容边距 void setTipTime (int my_time) 设置持续时间 QHBoxLayout * hBoxLayout () 获取kballontip的水平布局 void setVariableIcon (QIcon icon) 设置可变类型的icon QPixmap variableIcon () 获取可变类型的icon</p><h3>Protected Member Functions</h3><p>void paintEvent (QPaintEvent *event) override</p><h2>Detailed Description</h2>
<p>消息提示框，支持五种样式</p>
<p><b>Examples</b> <br/> <b>testballontip/widget.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

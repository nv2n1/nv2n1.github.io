---
title: "MessageAlertModule(3)"
name: "messagealertmodule"
section: "3"
letter: "m"
url: "/docs/linux/man/3-messagealertmodule/"
description: "MessageAlertModule – MessageAlertModule"
---

<p>MessageAlertModule – MessageAlertModule</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class kdk::KBadge 消息提醒气泡 class kdk::KBallonTip 消息提示框，支持五种样式 class kdk::KSecurityLevelBar 密码安全等级提示条，支持三个安全等级</p><h3>Enumerations</h3><p>enum kdk::TipType { Nothing, Normal, Info, Warning, Error, Variable } 支持五种样式 enum kdk::SecurityLevel { Low, Medium, High } 分为三个安全等级</p><h3>Functions</h3><pre><code>kdk::KBadge::KBadge (QWidget *parent)
int kdk::KBadge::value ()
返回值 void kdk::KBadge::setValue (int value)
设置值，最大显示数值为999，大于999显示'...' void kdk::KBadge::setValueVisiable (bool flag)
设置值是否可见 bool kdk::KBadge::isValueVisiable () const
获取值是否可见 QColor kdk::KBadge::color ()
获取背景色 void kdk::KBadge::setColor (const QColor &amp;color)
设置背景色 int kdk::KBadge::fontSize ()
获取字体大小 void kdk::KBadge::setFontSize (int size)
设置字体大小 void kdk::KBadge::paintEvent (QPaintEvent *event)
void kdk::KBadge::resizeEvent (QResizeEvent *event)
kdk::KBallonTip::KBallonTip (QWidget *parent=nullptr)
kdk::KBallonTip::KBallonTip (const QString &amp;content, const TipType &amp;type, QWidget *parent=nullptr)
void kdk::KBallonTip::showInfo ()
显示时间完毕后消失 void kdk::KBallonTip::setTipType (const TipType &amp;type)
设置类型 TipType kdk::KBallonTip::tipType ()
返回类型 void kdk::KBallonTip::setText (const QString &amp;text)
设置文本内容 QString kdk::KBallonTip::text ()
text void kdk::KBallonTip::setContentsMargins (int left, int top, int right, int bottom)
设置内容边距 void kdk::KBallonTip::setContentsMargins (const QMargins &amp;margins)
设置内容边距 void kdk::KBallonTip::setTipTime (int my_time)
设置持续时间 QHBoxLayout * kdk::KBallonTip::hBoxLayout ()
获取kballontip的水平布局 void kdk::KBallonTip::setVariableIcon (QIcon icon)
设置可变类型的icon QPixmap kdk::KBallonTip::variableIcon ()
获取可变类型的icon void kdk::KBallonTip::paintEvent (QPaintEvent *event) override
kdk::KSecurityLevelBar::KSecurityLevelBar (QWidget *parent=nullptr)
void kdk::KSecurityLevelBar::setSecurityLevel (SecurityLevel level)
设置安全等级 SecurityLevel kdk::KSecurityLevelBar::securityLevel ()
获取安全等级 void kdk::KSecurityLevelBar::paintEvent (QPaintEvent *event)</code></pre> <h2>Enumeration Type Documentation</h2> <h3>enum <b>kdk::SecurityLevel</b></h3>
<p>分为三个安全等级</p>
<p><b>Since</b></p>
<p>1.0.0</p> <h3>enum <b>kdk::TipType</b></h3>
<p>支持五种样式</p>
<p><b>Since</b></p>
<p>1.0.0</p> <h2>Function Documentation</h2> <h3>QColor kdk::KBadge::color ()</h3>
<p>获取背景色</p>
<p><b>Returns</b></p>  <h3>int kdk::KBadge::fontSize ()</h3>
<p>获取字体大小</p>
<p><b>Returns</b></p>  <h3>QHBoxLayout * kdk::KBallonTip::hBoxLayout ()</h3>
<p>获取kballontip的水平布局</p>
<p><b>Returns</b></p>  <p><b>Since</b></p>
<p>2.4.1.0</p> <h3><b>SecurityLevel</b> kdk::KSecurityLevelBar::securityLevel ()</h3>
<p>获取安全等级</p>
<p><b>Returns</b></p>  <h3>void kdk::KBadge::setColor (const QColor &amp; color)</h3>
<p>设置背景色</p>
<p><b>Parameters</b></p>
<p><i>color</i></p> <h3>void kdk::KBallonTip::setContentsMargins (const QMargins &amp; margins)</h3>
<p>设置内容边距</p>
<p><b>Parameters</b></p>
<p><i>margins</i></p> <h3>void kdk::KBallonTip::setContentsMargins (int left, int top, int right, int bottom)</h3>
<p>设置内容边距</p>
<p><b>Parameters</b></p>
<p><i>left</i>
<br/>
<i>top</i>
<br/>
<i>right</i>
<br/>
<i>bottom</i></p> <h3>void kdk::KBadge::setFontSize (int size)</h3>
<p>设置字体大小</p>
<p><b>Parameters</b></p>
<p><i>size</i></p> <h3>void kdk::KSecurityLevelBar::setSecurityLevel (<b>SecurityLevel</b> level)</h3>
<p>设置安全等级</p>
<p><b>Parameters</b></p>
<p><i>level</i></p> <h3>void kdk::KBallonTip::setText (const QString &amp; text)</h3>
<p>设置文本内容</p>
<p><b>Parameters</b></p>
<p><i>text</i></p> <h3>void kdk::KBallonTip::setTipTime (int my_time)</h3>
<p>设置持续时间</p>
<p><b>Since</b></p>
<p>1.2.0</p> <h3>void kdk::KBallonTip::setTipType (const <b>TipType</b> &amp; type)</h3>
<p>设置类型</p>
<p><b>Parameters</b></p>
<p><i>type</i></p> <h3>void kdk::KBadge::setValue (int value)</h3>
<p>设置值，最大显示数值为999，大于999显示'...'</p>
<p><b>Parameters</b></p>
<p><i>value</i></p> <h3>void kdk::KBadge::setValueVisiable (bool flag)</h3>
<p>设置值是否可见</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KBallonTip::setVariableIcon (QIcon icon)</h3>
<p>设置可变类型的icon</p>
<p><b>Parameters</b></p>
<p><i>icon</i></p>
<p><b>Since</b></p>
<p>2.5.2.0</p> <h3>void kdk::KBallonTip::showInfo ()</h3>
<p>显示时间完毕后消失</p>
<p><b>Since</b></p>
<p>1.2.0</p> <h3>QString kdk::KBallonTip::text ()</h3>
<p>text</p>
<p><b>Returns</b></p>  <h3><b>TipType</b> kdk::KBallonTip::tipType ()</h3>
<p>返回类型</p>
<p><b>Returns</b></p>  <h3>int kdk::KBadge::value ()</h3>
<p>返回值</p>
<p><b>Returns</b></p>  <h3>QPixmap kdk::KBallonTip::variableIcon ()</h3>
<p>获取可变类型的icon</p>
<p><b>Returns</b></p>  <p><b>Since</b></p>
<p>2.5.2.0</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

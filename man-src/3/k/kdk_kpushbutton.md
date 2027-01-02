---
title: "kdk_KPushButton(3)"
name: "kdk_kpushbutton"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kpushbutton/"
description: "kdk::KPushButton – 1.提供半透明效果 2.可以设置按钮圆角、背景色、图标是否跟随系统高亮 3.可以设置按钮类型，分为正常类型和圆形（需要设置大小实现正圆），其余同QPushButton"
---

<p>kdk::KPushButton – 1.提供半透明效果 2.可以设置按钮圆角、背景色、图标是否跟随系统高亮 3.可以设置按钮类型，分为正常类型和圆形（需要设置大小实现正圆），其余同QPushButton</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kpushbutton.h&gt;</code></pre><p>Inherits QPushButton.</p><h3>Public Types</h3><p>enum ButtonType { NormalType, CircleType, GrayType, ShadowType } 支持两种样式的按钮 enum ArrowDirection { ArrowTop, ArrowBottom, ArrowLeft, ArrowRight }</p><h3>Public Member Functions</h3><p>KPushButton (QWidget *parent=nullptr) void setBorderRadius (int radius) 设置按钮圆角 通过圆角半径设置按钮圆角（每个圆角相同） void setBorderRadius (int bottomLeft, int topLeft, int topRight, int bottomRight) 设置按钮圆角 通过四个点来设置圆角 int borderRadius () 获取按钮圆角 void setBackgroundColor (QColor color) 设置按钮背景色 QColor backgroundColor () 获取按钮背景色 void setButtonType (ButtonType type) 设置KPushButton的类型 ButtonType buttonType () 获取KPushButton的类型 void setTranslucent (bool flag) 设置KPushButton是否为半透明 bool isTranslucent () 判断KPushButton是否为半透明 void setIconHighlight (bool flag) 设置图标是否跟随系统高亮色，默认不跟随 bool isIconHighlight () 判断图标是否跟随系统高亮色 void setIconColor (QColor color) 设置按钮添加图标的颜色 QColor IconColor () 获取按钮添加图标的颜色 void setBackgroundColorHighlight (bool flag) 设置按钮背景色是否跟随系统高亮色，默认不跟随 bool isBackgroundColorHighlight () 判断按钮背景色是否跟随系统高亮色 void setArrow (bool flag, ArrowDirection arrowDirection=ArrowBottom) 设置是否显示箭头flag，设置箭头方向arrowDirection bool hasArrow () const 返回是否显示箭头 void setLoaingStatus (bool flag) 设置加载样式 bool isLoading () 返回加载样式</p><h3>Protected Member Functions</h3><pre><code>bool eventFilter (QObject *watched, QEvent *event)
void paintEvent (QPaintEvent *event)</code></pre><h2>Detailed Description</h2>
<p>1.提供半透明效果 2.可以设置按钮圆角、背景色、图标是否跟随系统高亮 3.可以设置按钮类型，分为正常类型和圆形（需要设置大小实现正圆），其余同QPushButton</p>

<p><b>Since</b></p>
<p>1.2.0</p> <h2>Member Function Documentation</h2> <h3>QColor kdk::KPushButton::backgroundColor ()</h3>
<p>获取按钮背景色</p>
<p><b>Returns</b></p>
<p>color</p> <h3>int kdk::KPushButton::borderRadius ()</h3>
<p>获取按钮圆角</p>
<p><b>Returns</b></p>
<p>radius</p> <h3><b>ButtonType</b> kdk::KPushButton::buttonType ()</h3>
<p>获取KPushButton的类型</p>
<p><b>Returns</b></p>  <h3>bool kdk::KPushButton::hasArrow () const</h3>
<p>返回是否显示箭头</p>
<p><b>Returns</b></p>
<p>bool</p>
<p><b>Since</b></p>
<p>2.4.1.0</p> <h3>QColor kdk::KPushButton::IconColor ()</h3>
<p>获取按钮添加图标的颜色</p>
<p><b>Returns</b></p>  <h3>bool kdk::KPushButton::isBackgroundColorHighlight ()</h3>
<p>判断按钮背景色是否跟随系统高亮色</p>
<p><b>Returns</b></p>  <h3>bool kdk::KPushButton::isIconHighlight ()</h3>
<p>判断图标是否跟随系统高亮色</p>
<p><b>Returns</b></p>  <h3>bool kdk::KPushButton::isLoading ()</h3>
<p>返回加载样式</p>
<p><b>Returns</b></p>  <p><b>Since</b></p>
<p>2.5.2.0</p> <h3>bool kdk::KPushButton::isTranslucent ()</h3>
<p>判断KPushButton是否为半透明</p>
<p><b>Returns</b></p>  <h3>void kdk::KPushButton::setArrow (bool flag, ArrowDirection arrowDirection = ArrowBottom<b>)</b></h3>
<p>设置是否显示箭头flag，设置箭头方向arrowDirection</p>
<p><b>Parameters</b></p>
<p><i>flag</i>
<br/>
<i>arrowDirection</i></p>
<p><b>Since</b></p>
<p>2.4.1.0</p> <h3>void kdk::KPushButton::setBackgroundColor (QColor color)</h3>
<p>设置按钮背景色</p>
<p><b>Parameters</b></p>
<p><i>color</i></p> <h3>void kdk::KPushButton::setBackgroundColorHighlight (bool flag)</h3>
<p>设置按钮背景色是否跟随系统高亮色，默认不跟随</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KPushButton::setBorderRadius (int bottomLeft, int topLeft, int topRight, int bottomRight)</h3>
<p>设置按钮圆角 通过四个点来设置圆角</p>
<p><b>Parameters</b></p>
<p><i>bottomLeft（左下）</i>
<br/>
<i>topLeft（左上）</i>
<br/>
<i>topRight（右上）</i>
<br/>
<i>bottomRight（右下）</i></p> <h3>void kdk::KPushButton::setBorderRadius (int radius)</h3>
<p>设置按钮圆角 通过圆角半径设置按钮圆角（每个圆角相同）</p>
<p><b>Parameters</b></p>
<p><i>radius</i></p> <h3>void kdk::KPushButton::setButtonType (<b>ButtonType</b> type)</h3>
<p>设置KPushButton的类型</p>
<p><b>Parameters</b></p>
<p><i>type</i></p> <h3>void kdk::KPushButton::setIconColor (QColor color)</h3>
<p>设置按钮添加图标的颜色</p>
<p><b>Parameters</b></p>
<p><i>color</i></p> <h3>void kdk::KPushButton::setIconHighlight (bool flag)</h3>
<p>设置图标是否跟随系统高亮色，默认不跟随</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KPushButton::setLoaingStatus (bool flag)</h3>
<p>设置加载样式</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>
<p><b>Since</b></p>
<p>2.5.2.0</p> <h3>void kdk::KPushButton::setTranslucent (bool flag)</h3>
<p>设置KPushButton是否为半透明</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

---
title: "kdk_KButtonBox(3)"
name: "kdk_kbuttonbox"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kbuttonbox/"
description: "kdk::KButtonBox – 提供了一个按钮类容器"
---

<p>kdk::KButtonBox – 提供了一个按钮类容器</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kbuttonbox.h&gt;</code></pre><p>Inherits QWidget.</p><h3>Signals</h3><pre><code>void buttonClicked (QAbstractButton *)
void buttonPressed (QAbstractButton *)
void buttonReleased (QAbstractButton *)
void buttonToggled (QAbstractButton *, bool)</code></pre><h3>Public Member Functions</h3><p>KButtonBox (QWidget *parent=nullptr) Qt::Orientation orientation () 获取KButtonBox的布局类型 void setOrientation (Qt::Orientation orientation) 设置KButtonBox的布局类型,包括水平类型和垂直类型 void addButton (KPushButton *button, int i=-1) 添加按钮 void removeButton (KPushButton *button) 删除按钮 void removeButton (int i) 按id删除指定按钮 void setButtonList (const QList&lt; KPushButton * &gt; &amp;list) 以列表形式向KButtonBox中添加按钮 QList&lt; KPushButton * &gt; buttonList () 获取KButtonBox中的按钮列表 void setBorderRadius (int radius) 设置KButtonBox首尾部分按钮的圆角 int borderRadius () 获取KButtonBox首尾部分按钮的圆角 void setId (KPushButton *button, int id) 设置按钮id int id (KPushButton *button) 获取按钮id KPushButton * checkedButton () 返回已选中的按钮 KPushButton * button (int id) 通过按钮id获取按钮 int checkedId () 返回已选中按钮的id void setExclusive (bool) 设置KButtonBox按钮间是否互斥 bool exclusive () 返回KButtonBox按钮间是否互斥 void setCheckable (bool flag) 设置KButtonBox中的按钮是否可选中 bool isCheckable () 返回KButtonBox中的按钮是否可选中 void setShadow (bool flag) 设置是否启动阴影效果 bool shadow () 获取是否启用阴影效果</p><h2>Detailed Description</h2>
<p>提供了一个按钮类容器</p>

<p><b>Since</b></p>
<p>2.0.2.1</p> <h2>Member Function Documentation</h2> <h3>void kdk::KButtonBox::addButton (<b>KPushButton</b> * button, int i = -1<b>)</b></h3>
<p>添加按钮</p>
<p><b>Parameters</b></p>
<p><i>button</i></p> <h3>int kdk::KButtonBox::borderRadius ()</h3>
<p>获取KButtonBox首尾部分按钮的圆角</p>
<p><b>Returns</b></p>  <h3><b>KPushButton</b> * kdk::KButtonBox::button (int id)</h3>
<p>通过按钮id获取按钮</p>
<p><b>Parameters</b></p>
<p><i>id</i></p>
<p><b>Returns</b></p>
 <h3>QList&lt; <b>KPushButton</b> * &gt; kdk::KButtonBox::buttonList ()</h3>
<p>获取KButtonBox中的按钮列表</p>
<p><b>Returns</b></p>  <h3><b>KPushButton</b> * kdk::KButtonBox::checkedButton ()</h3>
<p>返回已选中的按钮</p>
<p><b>Returns</b></p>  <h3>int kdk::KButtonBox::checkedId ()</h3>
<p>返回已选中按钮的id</p>
<p><b>Returns</b></p>  <h3>bool kdk::KButtonBox::exclusive ()</h3>
<p>返回KButtonBox按钮间是否互斥</p>
<p><b>Returns</b></p>  <h3>int kdk::KButtonBox::id (<b>KPushButton</b> * button)</h3>
<p>获取按钮id</p>
<p><b>Parameters</b></p>
<p><i>button</i></p>
<p><b>Returns</b></p>
 <h3>bool kdk::KButtonBox::isCheckable ()</h3>
<p>返回KButtonBox中的按钮是否可选中</p>
<p><b>Returns</b></p>  <h3>Qt::Orientation kdk::KButtonBox::orientation ()</h3>
<p>获取KButtonBox的布局类型</p>
<p><b>Returns</b></p>  <h3>void kdk::KButtonBox::removeButton (int i)</h3>
<p>按id删除指定按钮</p>
<p><b>Parameters</b></p>
<p><i>i</i></p> <h3>void kdk::KButtonBox::removeButton (<b>KPushButton</b> * button)</h3>
<p>删除按钮</p>
<p><b>Parameters</b></p>
<p><i>button</i></p> <h3>void kdk::KButtonBox::setBorderRadius (int radius)</h3>
<p>设置KButtonBox首尾部分按钮的圆角</p>
<p><b>Parameters</b></p>
<p><i>radius</i></p> <h3>void kdk::KButtonBox::setButtonList (const QList&lt; <b>KPushButton</b> * &gt; &amp; list)</h3>
<p>以列表形式向KButtonBox中添加按钮</p>
<p><b>Parameters</b></p>
<p><i>list</i>
<br/>
<i>checkable</i></p> <h3>void kdk::KButtonBox::setId (<b>KPushButton</b> * button, int id)</h3>
<p>设置按钮id</p>
<p><b>Parameters</b></p>
<p><i>button</i>
<br/>
<i>id</i></p> <h3>void kdk::KButtonBox::setOrientation (Qt::Orientation orientation)</h3>
<p>设置KButtonBox的布局类型,包括水平类型和垂直类型</p>
<p><b>Parameters</b></p>
<p><i>orientation</i></p> <h3>void kdk::KButtonBox::setShadow (bool flag)</h3>
<p>设置是否启动阴影效果</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>
<p><b>Since</b></p>
<p>2.4.1.0</p> <h3>bool kdk::KButtonBox::shadow ()</h3>
<p>获取是否启用阴影效果</p>
<p><b>Returns</b></p>
<p>bool</p>
<p><b>Since</b></p>
<p>2.4.1.0</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

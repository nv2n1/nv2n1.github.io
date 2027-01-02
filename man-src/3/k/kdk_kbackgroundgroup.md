---
title: "kdk_KBackgroundGroup(3)"
name: "kdk_kbackgroundgroup"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kbackgroundgroup/"
description: "kdk::KBackgroundGroup – 提供了一个用于存储部件的容器"
---

<p>kdk::KBackgroundGroup – 提供了一个用于存储部件的容器</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kbackgroundgroup.h&gt;</code></pre><p>Inherits QFrame.</p><h3>Signals</h3><p>void clicked (QWidget *) 点击会发出信号</p><h3>Public Member Functions</h3><p>KBackgroundGroup (QWidget *parent=nullptr) void addWidget (QWidget *widget) 添加一个widget控件 void addWidgetList (QList&lt; QWidget * &gt; list) 添加一个widget list void removeWidgetAt (int i) 删除一个指定index的widget void removeWidget (QWidget *widget) 删除一个widget void removeWidgetList (QList&lt; QWidget * &gt; list) 删除一个widget list void insertWidgetAt (int index, QWidget *widget) 指定位置插入一个widget void insertWidgetList (int index, QList&lt; QWidget * &gt; list) 指定位置插入一个widget list void setBorderRadius (int radius) 设置KBackgroundGroup的圆角 int borderRadius () 返回KBackgroundGroup的圆角 void setBackgroundRole (QPalette::ColorRole role) 设置背景颜色 QPalette::ColorRole backgroundRole () const 返回背景颜色 void setStateEnable (QWidget *widget, bool flag) 设置窗体是否可以响应三态 QList&lt; QWidget * &gt; widgetList () 返回widget列表 void setBorderVisible (bool flag) 设置边框是否可见</p><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *event)
bool eventFilter (QObject *watched, QEvent *event)</code></pre><h2>Detailed Description</h2>
<p>提供了一个用于存储部件的容器</p>

<p><b>Since</b></p>
<p>2.0.2.1</p> <h2>Member Function Documentation</h2> <h3>void kdk::KBackgroundGroup::addWidget (QWidget * widget)</h3>
<p>添加一个widget控件</p>
<p><b>Parameters</b></p>
<p><i>widget</i></p> <h3>void kdk::KBackgroundGroup::addWidgetList (QList&lt; QWidget * &gt; list)</h3>
<p>添加一个widget list</p>
<p><b>Parameters</b></p>
<p><i>list</i></p> <h3>QPalette::ColorRole kdk::KBackgroundGroup::backgroundRole () const</h3>
<p>返回背景颜色</p>
<p><b>Returns</b></p>  <h3>int kdk::KBackgroundGroup::borderRadius ()</h3>
<p>返回KBackgroundGroup的圆角</p>
<p><b>Returns</b></p>  <h3>void kdk::KBackgroundGroup::insertWidgetAt (int index, QWidget * widget)</h3>
<p>指定位置插入一个widget</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>widget</i></p> <h3>void kdk::KBackgroundGroup::insertWidgetList (int index, QList&lt; QWidget * &gt; list)</h3>
<p>指定位置插入一个widget list</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>list</i></p> <h3>void kdk::KBackgroundGroup::removeWidget (QWidget * widget)</h3>
<p>删除一个widget</p>
<p><b>Parameters</b></p>
<p><i>widget</i></p> <h3>void kdk::KBackgroundGroup::removeWidgetAt (int i)</h3>
<p>删除一个指定index的widget</p>
<p><b>Parameters</b></p>
<p><i>i</i></p> <h3>void kdk::KBackgroundGroup::removeWidgetList (QList&lt; QWidget * &gt; list)</h3>
<p>删除一个widget list</p>
<p><b>Parameters</b></p>
<p><i>list</i></p> <h3>void kdk::KBackgroundGroup::setBackgroundRole (QPalette::ColorRole role)</h3>
<p>设置背景颜色</p>
<p><b>Parameters</b></p>
<p><i>role</i></p> <h3>void kdk::KBackgroundGroup::setBorderRadius (int radius)</h3>
<p>设置KBackgroundGroup的圆角</p>
<p><b>Parameters</b></p>
<p><i>radius</i></p> <h3>void kdk::KBackgroundGroup::setBorderVisible (bool flag)</h3>
<p>设置边框是否可见</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>void kdk::KBackgroundGroup::setStateEnable (QWidget * widget, bool flag)</h3>
<p>设置窗体是否可以响应三态</p>
<p><b>Parameters</b></p>
<p><i>flag</i>
<br/>
<i>widget</i></p> <h3>QList&lt; QWidget * &gt; kdk::KBackgroundGroup::widgetList ()</h3>
<p>返回widget列表</p>
<p><b>Returns</b></p>  
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

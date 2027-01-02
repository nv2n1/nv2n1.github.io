---
title: "kdk_KColorComboBox(3)"
name: "kdk_kcolorcombobox"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kcolorcombobox/"
description: "kdk::KColorComboBox – 颜色选择框"
---

<p>kdk::KColorComboBox – 颜色选择框</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kcolorcombobox.h&gt;</code></pre><p>Inherits QComboBox.</p><h3>Public Types</h3><p>enum ComboType { Circle, RoundedRect } 指定显示样式，圆形或者圆角矩形</p><h3>Signals</h3><pre><code>void activated (const QColor &amp;color)
void currentColorChanged (const QColor &amp;color)
void highlighted (const QColor &amp;color)</code></pre><h3>Public Member Functions</h3><p>KColorComboBox (QWidget *parent=nullptr) void setColorList (const QList&lt; QColor &gt; &amp;list) 以列表形式添加颜色选项 QList&lt; QColor &gt; colorList () 获取颜色列表 void addColor (const QColor &amp;color) 添加颜色选项 void setComboType (const ComboType &amp;type) 设置显示样式 ComboType comboType () 获取显示样式 void setPopupItemSize (const QSize &amp;size) 设置item尺寸 QSize popupItemSzie () 返回item尺寸</p><h3>Protected Member Functions</h3><p>void paintEvent (QPaintEvent *event) override void resizeEvent (QResizeEvent *event) override</p><h2>Detailed Description</h2>
<p>颜色选择框</p>

<p><b>Since</b></p>
<p>2.0.2.1</p> <h2>Member Function Documentation</h2> <h3>void kdk::KColorComboBox::addColor (const QColor &amp; color)</h3>
<p>添加颜色选项</p>
<p><b>Parameters</b></p>
<p><i>color</i></p> <h3>QList&lt; QColor &gt; kdk::KColorComboBox::colorList ()</h3>
<p>获取颜色列表</p>
<p><b>Returns</b></p>  <h3><b>ComboType</b> kdk::KColorComboBox::comboType ()</h3>
<p>获取显示样式</p>
<p><b>Returns</b></p>  <h3>QSize kdk::KColorComboBox::popupItemSzie ()</h3>
<p>返回item尺寸</p>
<p><b>Returns</b></p>  <h3>void kdk::KColorComboBox::setColorList (const QList&lt; QColor &gt; &amp; list)</h3>
<p>以列表形式添加颜色选项</p>
<p><b>Parameters</b></p>
<p><i>list</i></p> <h3>void kdk::KColorComboBox::setComboType (const <b>ComboType</b> &amp; type)</h3>
<p>设置显示样式</p>
<p><b>Parameters</b></p>
<p><i>type</i></p> <h3>void kdk::KColorComboBox::setPopupItemSize (const QSize &amp; size)</h3>
<p>设置item尺寸</p>
<p><b>Parameters</b></p>
<p><i>size</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

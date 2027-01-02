---
title: "kdk_KComboBoxWidget(3)"
name: "kdk_kcomboboxwidget"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kcomboboxwidget/"
description: "kdk::KComboBoxWidget"
---

<p>kdk::KComboBoxWidget</p> <h2>SYNOPSIS</h2>
<p>Inherits QWidget.</p><h3>Signals</h3><pre><code>void comBoxWidgetClicked ()</code></pre><h3>Public Member Functions</h3><p>KComboBoxWidget (QWidget *parent=nullptr) void setStringList (QStringList list) 设置combobox的选项列表 QStringList getChosenList () 获取选中的列表 void setMainText (QString text) 设置主文本 QMenu * menu () 获取弹出菜单</p><h3>Protected Member Functions</h3><pre><code>void mouseReleaseEvent (QMouseEvent *event)
void mousePressEvent (QMouseEvent *event)
void leaveEvent (QEvent *e)
void enterEvent (QEvent *e)
void paintEvent (QPaintEvent *event)</code></pre><h2>Member Function Documentation</h2> <h3>QStringList kdk::KComboBoxWidget::getChosenList ()</h3>
<p>获取选中的列表</p>
<p><b>Returns</b></p>  <h3>QMenu * kdk::KComboBoxWidget::menu ()</h3>
<p>获取弹出菜单</p>
<p><b>Returns</b></p>  <h3>void kdk::KComboBoxWidget::setMainText (QString text)</h3>
<p>设置主文本</p>
<p><b>Parameters</b></p>
<p><i>text</i></p> <h3>void kdk::KComboBoxWidget::setStringList (QStringList list)</h3>
<p>设置combobox的选项列表</p>
<p><b>Parameters</b></p>
<p><i>list</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

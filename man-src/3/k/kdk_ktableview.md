---
title: "kdk_KTableView(3)"
name: "kdk_ktableview"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ktableview/"
description: "kdk::KTableView"
---

<p>kdk::KTableView</p> <h2>SYNOPSIS</h2>
<p>Inherits QTableView.</p><h3>Signals</h3><pre><code>void hoverIndexChanged (QModelIndex index)</code></pre><h3>Public Member Functions</h3><p>KTableView (QWidget *parent=nullptr) void setHorizontalTitle (QStringList list) 设置水平标题 KTableHeaderView * headerView () 返回水平标题栏 QList&lt; int &gt; selectList () 返回所有选中item的行索引</p><h3>Protected Member Functions</h3><pre><code>void mouseMoveEvent (QMouseEvent *event)
bool eventFilter (QObject *object, QEvent *event)</code></pre><h2>Member Function Documentation</h2> <h3><b>KTableHeaderView</b> * kdk::KTableView::headerView ()</h3>
<p>返回水平标题栏</p>
<p><b>Returns</b></p>  <h3>QList&lt; int &gt; kdk::KTableView::selectList ()</h3>
<p>返回所有选中item的行索引</p>
<p><b>Returns</b></p>  <h3>void kdk::KTableView::setHorizontalTitle (QStringList list)</h3>
<p>设置水平标题</p>
<p><b>Parameters</b></p>
<p><i>list</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

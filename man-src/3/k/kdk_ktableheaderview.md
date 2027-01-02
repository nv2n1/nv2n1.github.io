---
title: "kdk_KTableHeaderView(3)"
name: "kdk_ktableheaderview"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ktableheaderview/"
description: "kdk::KTableHeaderView"
---

<p>kdk::KTableHeaderView</p> <h2>SYNOPSIS</h2>
<p>Inherits QHeaderView.</p><h3>Public Slots</h3><pre><code>void checkStateChangeSlot (int iState)</code></pre><h3>Signals</h3><pre><code>void checkStateChange (int state)
void clickedHeader (int column)</code></pre><h3>Public Member Functions</h3><p>KTableHeaderView (Qt::Orientation orientation, QWidget *parent=nullptr) KTableHeaderView 构造函数 void setTitle (QStringList list) 设置水平标题 void setMenu (QMenu *menu, int column) 设置menu</p><h3>Protected Member Functions</h3><pre><code>void paintSection (QPainter *painter, const QRect &amp;rect, int logicalIndex) const
void mousePressEvent (QMouseEvent *e)
void mouseReleaseEvent (QMouseEvent *e)
bool event (QEvent *e)</code></pre><h2>Constructor &amp; Destructor Documentation</h2> <h3>kdk::KTableHeaderView::KTableHeaderView (Qt::Orientation orientation, QWidget * parent = nullptr<b>)</b></h3>
<p><b>KTableHeaderView</b> 构造函数</p>
<p><b>Parameters</b></p>
<p><i>orientation</i> 方向
<br/>
<i>parent</i> 父类对象</p> <h2>Member Function Documentation</h2> <h3>void kdk::KTableHeaderView::setMenu (QMenu * menu, int column)</h3>
<p>设置menu</p>
<p><b>Parameters</b></p>
<p><i>menu</i>
<br/>
<i>column</i></p> <h3>void kdk::KTableHeaderView::setTitle (QStringList list)</h3>
<p>设置水平标题</p>
<p><b>Parameters</b></p>
<p><i>list</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

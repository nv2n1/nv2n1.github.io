---
title: "kdk_KNavigationBar(3)"
name: "kdk_knavigationbar"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_knavigationbar/"
description: "kdk::KNavigationBar – 导航栏控件"
---

<p>kdk::KNavigationBar – 导航栏控件</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;knavigationbar.h&gt;</code></pre><p>Inherits QScrollArea.</p><h3>Public Types</h3><p>enum NavigationBarDataType { ValueRole = Qt::UserRole + 1, StringRole = Qt::UserRole + 2, boolRole = Qt::UserRole + 3 }</p><h3>Signals</h3><pre><code>void addTagClicked (QString str)</code></pre><h3>Public Member Functions</h3><p>KNavigationBar (QWidget *parent) void addItem (QStandardItem *item) 增加常规Item void addSubItem (QStandardItem *subItem) 增加次级Item void addGroupItems (QList&lt; QStandardItem * &gt; items, const QString &amp;tag) 成组增加Item,在导航栏中会显示tag void insertGroupItems (QString tag, int row, QStandardItem *item) 在指定tag组中指定位置row插入item void removeGroupItem (QString tag, QStandardItem *item) 在指定组中删除item void addTag (const QString &amp;tag) 添加tag QStandardItemModel * model () 获取model QListView * listview () 获取view void setTabValue (QStandardItem *item, QString value) 设置tabvalue void setTabValueVisible (bool visible) 设置tabvalue是否可见 void setAddIcon (QString tag, QIcon icon) tag 添加add图标 void setAddTagVisible (QString tag, bool visible) 设置tag add图标是否可见 void setExtendTagVisible (QString tag, bool visible) 设置折叠图标是否可见</p><h2>Detailed Description</h2>
<p>导航栏控件</p>

<p><b>Since</b></p>
<p>1.0.0</p>
<p><b>Examples</b> <br/> <b>testnavigationbar/widget.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

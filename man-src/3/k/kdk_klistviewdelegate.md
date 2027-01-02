---
title: "kdk_KListViewDelegate(3)"
name: "kdk_klistviewdelegate"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_klistviewdelegate/"
description: "kdk::KListViewDelegate – 配合KListview可以提供一个图片两行文字的显示效果，若只有一行文字，则对于 icon 居中显示 。"
---

<p>kdk::KListViewDelegate – 配合KListview可以提供一个图片两行文字的显示效果，若只有一行文字，则对于 icon 居中显示 。</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;klistviewdelegate.h&gt;</code></pre><p>Inherits QStyledItemDelegate, and ThemeController.</p><h3>Public Member Functions</h3><pre><code>KListViewDelegate (QAbstractItemView *parent)</code></pre><h3>Protected Member Functions</h3><p>void paint (QPainter *painter, const QStyleOptionViewItem &amp;option, const QModelIndex &amp;index) const override virtual QSize sizeHint (const QStyleOptionViewItem &amp;option, const QModelIndex &amp;index) const</p><h2>Detailed Description</h2>
<p>配合KListview可以提供一个图片两行文字的显示效果，若只有一行文字，则对于 icon 居中显示 。</p>

<p><b>Since</b></p>
<p>1.2.0</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

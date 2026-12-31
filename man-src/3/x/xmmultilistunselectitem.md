---
title: "xmmultilistunselectitem(3)"
name: "xmmultilistunselectitem"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmultilistunselectitem/"
description: "XmMultiListUnselectItem – An MultiList function that deselects the specified item of the list \"XmMultiListUnselectItem\" \"Extended List functions\" \"XmMultiListUnselectItem\""
---

<p><b>XmMultiListUnselectItem</b> – An MultiList function that deselects the specified item of the list &quot;XmMultiListUnselectItem&quot; &quot;Extended List functions&quot; &quot;XmMultiListUnselectItem&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MultiList.h&gt;
void XmMultiListUnselectItem(
Widget widget,
XmMultiListRowInfo *row_info);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMultiListUnselectItem</b> unselects the row designated by row_info of the passed MultiList widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the MultiList from whose list an item is unselected.</dd> 
<dt><i>row_info</i></dt> 
<dd>Specified the pointer to the row which is to be unselected.</dd>
</dl>
<p>For a complete definition of MultiList and its associated resources, see <b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p>

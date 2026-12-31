---
title: "xmlistdeleteitemspos(3)"
name: "xmlistdeleteitemspos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistdeleteitemspos/"
description: "XmListDeleteItemsPos – A List function that deletes items from the list starting at the given position \"XmListDeleteItemsPos\" \"List functions\" \"XmListDeleteItemsPos\""
---

<p><b>XmListDeleteItemsPos</b> – A List function that deletes items from the list starting at the given position &quot;XmListDeleteItemsPos&quot; &quot;List functions&quot; &quot;XmListDeleteItemsPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListDeleteItemsPos(
Widget widget,
int item_count,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListDeleteItemsPos</b> deletes the specified number of items from the list starting at the specified position.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List from whose list an item is deleted.</dd> 
<dt><i>item_count</i></dt> 
<dd>Specifies the number of items to be deleted. This number must be nonnegative.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position in the list of the first item to be deleted. A value of 1 indicates that the first deleted item is the first item in the list; a value of 2 indicates that it is the second item; and so on.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

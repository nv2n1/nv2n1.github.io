---
title: "xmlistdeleteitems(3)"
name: "xmlistdeleteitems"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistdeleteitems/"
description: "XmListDeleteItems – A List function that deletes items from the list \"XmListDeleteItems\" \"List functions\" \"XmListDeleteItems\""
---

<p><b>XmListDeleteItems</b> – A List function that deletes items from the list &quot;XmListDeleteItems&quot; &quot;List functions&quot; &quot;XmListDeleteItems&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListDeleteItems(
Widget widget,
XmString *items,
int item_count);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListDeleteItems</b> deletes the specified items from the list. For each element of <i>items</i>, the first item in the list that matches that element is deleted. A warning message appears if any of the items do not exist.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List from whose list an item is deleted</dd> 
<dt><i>items</i></dt> 
<dd>Specifies a pointer to items to be deleted from the list</dd> 
<dt><i>item_count</i></dt> 
<dd>Specifies the number of elements in <i>items</i> This number must be nonnegative.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

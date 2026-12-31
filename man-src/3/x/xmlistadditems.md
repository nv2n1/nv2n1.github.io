---
title: "xmlistadditems(3)"
name: "xmlistadditems"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistadditems/"
description: "XmListAddItems – A List function that adds items to the list \"XmListAddItems\" \"List functions\" \"XmListAddItems\""
---

<p><b>XmListAddItems</b> – A List function that adds items to the list &quot;XmListAddItems&quot; &quot;List functions&quot; &quot;XmListAddItems&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListAddItems(
Widget widget,
XmString *items,
int item_count,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListAddItems</b> adds the specified items to the list at the given position. The first <i>item_count</i> items of the <i>items</i> array are added to the list. When the items are inserted into the list, they are compared with the current <b>XmNselectedItems</b> list. If any of the new items matches an item on the selected list, it appears selected.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List to which an item is added.</dd> 
<dt><i>items</i></dt> 
<dd>Specifies a pointer to the items to be added to the list.</dd> 
<dt><i>item_count</i></dt> 
<dd>Specifies the number of items in <i>items</i>. This number must be nonnegative.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the first new item in the list. A value of 1 makes the first new item the first item in the list; a value of 2 makes it the second item; and so on. A value of 0 (zero) makes the first new item follow the last item in the list.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

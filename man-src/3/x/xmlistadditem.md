---
title: "xmlistadditem(3)"
name: "xmlistadditem"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistadditem/"
description: "XmListAddItem – A List function that adds an item to the list \"XmListAddItem\" \"List functions\" \"XmListAddItem\""
---

<p><b>XmListAddItem</b> – A List function that adds an item to the list &quot;XmListAddItem&quot; &quot;List functions&quot; &quot;XmListAddItem&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListAddItem(
Widget widget,
XmString item,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListAddItem</b> adds an item to the list at the given position. When the item is inserted into the list, it is compared with the current <b>XmNselectedItems</b> list. If the new item matches an item on the selected list, it appears selected.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List to which an item is added.</dd> 
<dt><i>item</i></dt> 
<dd>Specifies the item to be added to the list.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the new item in the list. A value of 1 makes the new item the first item in the list; a value of 2 makes it the second item; and so on. A value of 0 (zero) makes the new item the last item in the list.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

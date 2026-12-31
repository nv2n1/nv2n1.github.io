---
title: "xmlistadditemunselected(3)"
name: "xmlistadditemunselected"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistadditemunselected/"
description: "XmListAddItemUnselected – A List function that adds an item to the list \"XmListAddItemUnselected\" \"List functions\" \"XmListAddItemUnselected\""
---

<p><b>XmListAddItemUnselected</b> – A List function that adds an item to the list &quot;XmListAddItemUnselected&quot; &quot;List functions&quot; &quot;XmListAddItemUnselected&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListAddItemUnselected(
Widget widget,
XmString item,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListAddItemUnselected</b> adds an item to the list at the given position. The item does not appear selected, even if it matches an item in the current <b>XmNselectedItems</b> list.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List from whose list an item is added.</dd> 
<dt><i>item</i></dt> 
<dd>Specifies the item to be added to the list.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the new item in the list. A value of 1 makes the new item the first item in the list; a value of 2 makes it the second item; and so on. A value of 0 (zero) makes the new item the last item in the list.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

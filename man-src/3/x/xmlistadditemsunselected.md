---
title: "xmlistadditemsunselected(3)"
name: "xmlistadditemsunselected"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistadditemsunselected/"
description: "XmListAddItemsUnselected – A List function that adds items to a list \"XmListAddItemsUnselected\" \"List functions\" \"XmListAddItemsUnselected\""
---

<p><b>XmListAddItemsUnselected</b> – A List function that adds items to a list &quot;XmListAddItemsUnselected&quot; &quot;List functions&quot; &quot;XmListAddItemsUnselected&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListAddItemsUnselected(
Widget widget,
XmString *items,
int item_count,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListAddItemsUnselected</b> adds the specified items to the list at the given position. The inserted items remain unselected, even if they currently appear in the <b>XmNselectedItems</b> list.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget to add items to.</dd> 
<dt><i>items</i></dt> 
<dd>Specifies a pointer to the items to be added to the list.</dd> 
<dt><i>item_count</i></dt> 
<dd>Specifies the number of elements in <i>items</i>. This number must be nonnegative.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the first new item in the list. A value of 1 makes the first new item the first item in the list; a value of 2 makes it the second item; and so on. A value of 0 (zero) makes the first new item follow the last item of the list.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

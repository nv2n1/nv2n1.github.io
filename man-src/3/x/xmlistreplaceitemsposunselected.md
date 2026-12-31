---
title: "xmlistreplaceitemsposunselected(3)"
name: "xmlistreplaceitemsposunselected"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistreplaceitemsposunselected/"
description: "XmListReplaceItemsPosUnselected – A List function that replaces items in a list without selecting the replacement items \"XmListReplaceItemsPosUn\\%selected\" \"List functions\" \"XmListReplaceItemsPosUn\\%selected\""
---

<p><b>XmListReplaceItemsPosUnselected</b> – A List function that replaces items in a list without selecting the replacement items &quot;XmListReplaceItemsPosUn\%selected&quot; &quot;List functions&quot; &quot;XmListReplaceItemsPosUn\%selected&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListReplaceItemsPosUnselected(
Widget widget,
XmString *new_items,
int item_count,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListReplaceItemsPosUnselected</b> replaces the specified number of items in the list with new items, starting at the given position. The replacement items remain unselected, even if they currently appear in the <b>XmNselectedItems</b> list.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget to replace items in.</dd> 
<dt><i>new_items</i></dt> 
<dd>Specifies a pointer to the replacement items.</dd> 
<dt><i>item_count</i></dt> 
<dd>Specifies the number of elements in <i>new_items</i> and the number of items in the list to replace. This number must be nonnegative.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the first item in the list to be replaced. A value of 1 indicates that the first item replaced is the first item in the list; a value of 2 indicates that it is the second item; and so on.</dd> 
 
<dd>Beginning with the item specified in <i>position</i>, <i>item_count</i> items in the list are replaced with the corresponding elements from <i>new_items</i>. That is, the item at <i>position</i> is replaced with the first element of <i>new_items</i>; the item after <i>position</i> is replaced with the second element of <i>new_items</i>; and so on, until <i>item_count</i> is reached.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

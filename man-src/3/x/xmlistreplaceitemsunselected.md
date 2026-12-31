---
title: "xmlistreplaceitemsunselected(3)"
name: "xmlistreplaceitemsunselected"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistreplaceitemsunselected/"
description: "XmListReplaceItemsUnselected – A List function that replaces items in a list \"XmListReplaceItemsUn\\%selected\" \"List functions\" \"XmListReplaceItemsUn\\%selected\""
---

<p><b>XmListReplaceItemsUnselected</b> – A List function that replaces items in a list &quot;XmListReplaceItemsUn\%selected&quot; &quot;List functions&quot; &quot;XmListReplaceItemsUn\%selected&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListReplaceItemsUnselected(
Widget widget,
XmString *old_items,
int item_count,
XmString *new_items);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListReplaceItemsUnselected</b> replaces each specified item in the list with a corresponding new item. The replacement items remain unselected, even if they currently appear in the <b>XmNselectedItems</b> list.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget to replace items in.</dd> 
<dt><i>old_items</i></dt> 
<dd>Specifies a pointer to the list items to be replaced.</dd> 
<dt><i>item_count</i></dt> 
<dd>Specifies the number of elements in <i>old_items</i> and <i>new_items</i>. This number must be nonnegative.</dd> 
<dt><i>new_items</i></dt> 
<dd>Specifies a pointer to the replacement items. Every occurrence of each element of <i>old_items</i> is replaced with the corresponding element from <i>new_items</i>. That is, the first element of <i>old_items</i> is replaced with the first element of <i>new_items</i>. The second element of <i>old_items</i> is replaced with the second element of <i>new_items</i>, and so on until <i>item_count</i> is reached. If an element in <i>old_items</i> does not exist in the list, the corresponding entry in <i>new_items</i> is skipped.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

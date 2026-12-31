---
title: "xmlistreplaceitems(3)"
name: "xmlistreplaceitems"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistreplaceitems/"
description: "XmListReplaceItems – A List function that replaces the specified elements in the list \"XmListReplaceItems\" \"List functions\" \"XmListReplaceItems\""
---

<p><b>XmListReplaceItems</b> – A List function that replaces the specified elements in the list &quot;XmListReplaceItems&quot; &quot;List functions&quot; &quot;XmListReplaceItems&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListReplaceItems(
Widget widget,
XmString *old_items,
int item_count,
XmString *new_items);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListReplaceItems</b> replaces each specified item of the list with a corresponding new item. When the items are inserted into the list, they are compared with the current <b>XmNselectedItems</b> list. If any of the new items matches an item on the selected list, it appears selected.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget.</dd> 
<dt><i>old_items</i></dt> 
<dd>Specifies the items to be replaced.</dd> 
<dt><i>item_count</i></dt> 
<dd>Specifies the number of items in <i>old_items</i> and <i>new_items</i>. This number must be nonnegative.</dd> 
<dt><i>new_items</i></dt> 
<dd>Specifies the replacement items.</dd>
</dl>
<p>Every occurrence of each element of <i>old_items</i> is replaced with the corresponding element from <i>new_items</i>. That is, the first element of <i>old_items</i> is replaced with the first element of <i>new_items</i>. The second element of <i>old_items</i> is replaced with the second element of <i>new_items</i>, and so on until <i>item_count</i> is reached.</p>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

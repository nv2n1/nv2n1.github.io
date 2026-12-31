---
title: "xmlistdeleteitem(3)"
name: "xmlistdeleteitem"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistdeleteitem/"
description: "XmListDeleteItem – A List function that deletes an item from the list \"XmListDeleteItem\" \"List functions\" \"XmListDeleteItem\""
---

<p><b>XmListDeleteItem</b> – A List function that deletes an item from the list &quot;XmListDeleteItem&quot; &quot;List functions&quot; &quot;XmListDeleteItem&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListDeleteItem(
Widget widget,
XmString item);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListDeleteItem</b> deletes the first item in the list that matches <i>item</i>. A warning message appears if the item does not exist.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List from whose list an item is deleted.</dd> 
<dt><i>item</i></dt> 
<dd>Specifies the text of the item to be deleted from the list. If <i>item</i> appears more than once in the List, only the first occurrence is matched.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

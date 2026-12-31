---
title: "xmlistdeselectitem(3)"
name: "xmlistdeselectitem"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistdeselectitem/"
description: "XmListDeselectItem – A List function that deselects the specified item from the selected list \"XmListDeselectItem\" \"List functions\" \"XmListDeselectItem\""
---

<p><b>XmListDeselectItem</b> – A List function that deselects the specified item from the selected list &quot;XmListDeselectItem&quot; &quot;List functions&quot; &quot;XmListDeselectItem&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListDeselectItem(
Widget widget,
XmString item);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListDeselectItem</b> unhighlights and removes from the selected list the first item in the list that matches <i>item</i>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List from whose list an item is deselected.</dd> 
<dt><i>item</i></dt> 
<dd>Specifies the item to be deselected from the list. If <i>item</i> appears more than once in the List, only the first occurrence is matched.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

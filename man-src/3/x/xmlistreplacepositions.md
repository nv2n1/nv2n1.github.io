---
title: "xmlistreplacepositions(3)"
name: "xmlistreplacepositions"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistreplacepositions/"
description: "XmListReplacePositions – A List function that replaces items in a list based on position \"XmListReplacePositions\" \"List functions\" \"XmListReplacePositions\""
---

<p><b>XmListReplacePositions</b> – A List function that replaces items in a list based on position &quot;XmListReplacePositions&quot; &quot;List functions&quot; &quot;XmListReplacePositions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListReplacePositions(
Widget widget,
int *position_list,
XmString *item_list,
int item_count;);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListReplacePositions</b> replaces noncontiguous items in a list. The item at each position specified in <i>position_list</i> is replaced with the corresponding entry in <i>item_list</i>. When the items are inserted into the list, they are compared with the current <b>XmNselectedItems</b> list. Any of the new items that match items on the selected list appear selected. A warning message is displayed if a specified position is invalid; that is, the value is 0 (zero), a negative integer, or a number greater than the number of items in the list.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget.</dd> 
<dt><i>position_list</i></dt> 
<dd>Specifies an array of the positions of items to be replaced. The position of the first item in the list is 1; the position of the second item is 2; and so on.</dd> 
<dt><i>item_list</i></dt> 
<dd>Specifies an array of the replacement items.</dd> 
<dt><i>item_count</i></dt> 
<dd>Specifies the number of elements in <i>position_list</i> and <i>item_list</i>. This number must be nonnegative.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

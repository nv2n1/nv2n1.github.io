---
title: "xmlistdeletepositions(3)"
name: "xmlistdeletepositions"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistdeletepositions/"
description: "XmListDeletePositions – A List function that deletes items from a list based on an array of positions \"XmListDeletePositions\" \"List functions\" \"XmListDeletePositions\""
---

<p><b>XmListDeletePositions</b> – A List function that deletes items from a list based on an array of positions &quot;XmListDeletePositions&quot; &quot;List functions&quot; &quot;XmListDeletePositions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListDeletePositions(
Widget widget,
int *position_list,
int position_count);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListDeletePositions</b> deletes noncontiguous items from a list. The function deletes all items whose corresponding positions appear in the <i>position_list</i> array. A warning message is displayed if a specified position is invalid; that is, the value is 0, a negative integer, or a number greater than the number of items in the list.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget</dd> 
<dt><i>position_list</i></dt> 
<dd>Specifies an array of the item positions to be deleted. The position of the first item in the list is 1; the position of the second item is 2; and so on.</dd> 
<dt><i>position_count</i></dt> 
<dd>Specifies the number of elements in the <i>position_list</i>.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

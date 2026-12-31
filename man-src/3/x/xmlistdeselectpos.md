---
title: "xmlistdeselectpos(3)"
name: "xmlistdeselectpos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistdeselectpos/"
description: "XmListDeselectPos – A List function that deselects an item at a specified position in the list \"XmListDeselectPos\" \"List functions\" \"XmListDeselectPos\""
---

<p><b>XmListDeselectPos</b> – A List function that deselects an item at a specified position in the list &quot;XmListDeselectPos&quot; &quot;List functions&quot; &quot;XmListDeselectPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListDeselectPos(
Widget widget,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListDeselectPos</b> unhighlights the item at the specified position and deletes it from the list of selected items.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the item to be deselected. A value of 1 indicates that the first item in the list is deselected; a value of 2 indicates that the second item is deselected; and so on. A value of 0 (zero) indicates that the last item in the list is deselected.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

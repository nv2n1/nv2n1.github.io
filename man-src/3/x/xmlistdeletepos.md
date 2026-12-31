---
title: "xmlistdeletepos(3)"
name: "xmlistdeletepos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistdeletepos/"
description: "XmListDeletePos – A List function that deletes an item from a list at a specified position \"XmListDeletePos\" \"List functions\" \"XmListDeletePos\""
---

<p><b>XmListDeletePos</b> – A List function that deletes an item from a list at a specified position &quot;XmListDeletePos&quot; &quot;List functions&quot; &quot;XmListDeletePos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListDeletePos(
Widget widget,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListDeletePos</b> deletes an item at a specified position. A warning message appears if the position does not exist.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List from which an item is to be deleted.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the item to be deleted. A value of 1 indicates that the first item in the list is deleted; a value of 2 indicates that the second item is deleted; and so on. A value of 0 (zero) indicates that the last item in the list is deleted.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

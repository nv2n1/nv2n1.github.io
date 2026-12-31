---
title: "xmlistgetselectedpos(3)"
name: "xmlistgetselectedpos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistgetselectedpos/"
description: "XmListGetSelectedPos – A List function that returns the position of every selected item in the list \"XmListGetSelectedPos\" \"List functions\" \"XmListGetSelectedPos\""
---

<p><b>XmListGetSelectedPos</b> – A List function that returns the position of every selected item in the list &quot;XmListGetSelectedPos&quot; &quot;List functions&quot; &quot;XmListGetSelectedPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
Boolean XmListGetSelectedPos(
Widget widget,
int **position_list,
int *position_count);</code></pre><h2>DESCRIPTION</h2>
<p>This routine is obsolete. It is replaced by calling <b>XtGetValues</b> for the List resources <b>XmNselectedPositions</b> and <b>XmNselectedPositionCount</b>. <b>XmListGetSelectedPos</b> is a Boolean function that returns an array of the positions of the selected items in a List.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget.</dd> 
<dt><i>position_list</i></dt> 
<dd>Returns an array of the positions of the selected items in the List. The position of the first item in the list is 1; the position of the second item is 2; and so on. When the return value is True, <b>XmListGetSelectedPos</b> allocates memory for this array. The caller is responsible for freeing this memory. The caller can recover the allocated memory by calling <b>XtFree</b>.</dd> 
<dt><i>position_count</i></dt> 
<dd>Returns the number of elements in the <i>position_list</i>.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns True if the list has any selected items, and False if it does not.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

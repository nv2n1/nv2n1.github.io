---
title: "xmlistgetmatchpos(3)"
name: "xmlistgetmatchpos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistgetmatchpos/"
description: "XmListGetMatchPos – A List function that returns all instances of an item in the list \"XmListGetMatchPos\" \"List functions\" \"XmListGetMatchPos\""
---

<p><b>XmListGetMatchPos</b> – A List function that returns all instances of an item in the list &quot;XmListGetMatchPos&quot; &quot;List functions&quot; &quot;XmListGetMatchPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
Boolean XmListGetMatchPos(
Widget widget,
XmString item,
int **position_list,
int *position_count);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListGetMatchPos</b> is a Boolean function that returns an array of positions where a specified item is found in a List.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget.</dd> 
<dt><i>item</i></dt> 
<dd>Specifies the item to search for.</dd> 
<dt><i>position_list</i></dt> 
<dd>Returns an array of positions at which the item occurs in the List. The position of the first item in the list is 1; the position of the second item is 2; and so on. When the return value is True, <b>XmListGetMatchPos</b> allocates memory for this array. The caller is responsible for freeing this memory. The caller can recover the allocated memory by calling <b>XtFree</b>.</dd> 
<dt><i>position_count</i></dt> 
<dd>Returns the number of elements in the <i>position_list</i>.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns True if the specified item is present in the list, and False if it is not.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

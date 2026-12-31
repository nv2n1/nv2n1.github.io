---
title: "xmlistpostobounds(3)"
name: "xmlistpostobounds"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistpostobounds/"
description: "XmListPosToBounds – A List function that returns the bounding box of an item at a specified position in a list \"XmListPosToBounds\" \"List functions\" \"XmListPosToBounds\""
---

<p><b>XmListPosToBounds</b> – A List function that returns the bounding box of an item at a specified position in a list &quot;XmListPosToBounds&quot; &quot;List functions&quot; &quot;XmListPosToBounds&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
Boolean XmListPosToBounds(
Widget widget,
int position,
Position *x,
Position *y,
Dimension *width,
Dimension *height);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListPosToBounds</b> returns the coordinates of an item within a list and the dimensions of its bounding box. The function returns the associated x and y-coordinates of the upper left corner of the bounding box relative to the upper left corner of the List widget, as well as the width and the height of the box. The caller can pass a NULL value for the <i>x</i>, <i>y</i>, <i>width</i>, or <i>height</i> parameters to indicate that the return value for that parameter is not requested.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the specified item. A value of 1 indicates the first item in the list; a value of 2 indicates the second item; and so on. A value of 0 (zero) specifies the last item in the list.</dd> 
<dt><i>x</i></dt> 
<dd>Specifies a pointer to the returned x-coordinate of the item.</dd> 
<dt><i>y</i></dt> 
<dd>Specifies the pointer to the returned y-coordinate of the item.</dd> 
<dt><i>width</i></dt> 
<dd>Specifies the pointer to the returned width of the item.</dd> 
<dt><i>height</i></dt> 
<dd>Specifies the pointer to the returned height of the item.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RETURN</h2>
<p>If the item at the specified position is not visible, returns False, and the returned values (if any) are undefined. Otherwise, this function returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3) and <b><a href="/docs/linux/man/3-xmlistytopos/">XmListYToPos</a></b>(3).</p>

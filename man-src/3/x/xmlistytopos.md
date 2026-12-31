---
title: "xmlistytopos(3)"
name: "xmlistytopos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistytopos/"
description: "XmListYToPos – A List function that returns the position of the item at a specified y-coordinate \"XmListYToPos\" \"List functions\" \"XmListYToPos\""
---

<p><b>XmListYToPos</b> – A List function that returns the position of the item at a specified y-coordinate &quot;XmListYToPos&quot; &quot;List functions&quot; &quot;XmListYToPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
int XmListYToPos(
Widget widget,
Position y);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListYToPos</b> returns the position of the item at the given y-coordinate within the list.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget</dd> 
<dt><i>y</i></dt> 
<dd>Specifies the y-coordinate in the list's coordinate system</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the position of the item at the specified y coordinate. A value of 1 indicates the first item in the list; a value of 2 indicates the second item; and so on. A value of 0 (zero) indicates that no item exists at the specified y coordinate.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3) and <b><a href="/docs/linux/man/3-xmlistpostobounds/">XmListPosToBounds</a></b>(3).</p>

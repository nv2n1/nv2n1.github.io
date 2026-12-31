---
title: "xmlistgetkbditempos(3)"
name: "xmlistgetkbditempos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistgetkbditempos/"
description: "XmListGetKbdItemPos – A List function that returns the position of the item at the location cursor \"XmListGetKbdItemPos\" \"List functions\" \"XmListGetKbdItemPos\""
---

<p><b>XmListGetKbdItemPos</b> – A List function that returns the position of the item at the location cursor &quot;XmListGetKbdItemPos&quot; &quot;List functions&quot; &quot;XmListGetKbdItemPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
int XmListGetKbdItemPos(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListGetKbdItemPos</b> returns the position of the list item at the location cursor.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the position of the current keyboard item. A value of 1 indicates that the location cursor is at the first item of the list; a value of 2 indicates that it is at the second item; and so on. A value of 0 (zero) indicates the List widget is empty.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

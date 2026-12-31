---
title: "xmlistsetpos(3)"
name: "xmlistsetpos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistsetpos/"
description: "XmListSetPos – A List function that makes the item at the given position the first visible position in the list \"XmListSetPos\" \"List functions\" \"XmListSetPos\""
---

<p><b>XmListSetPos</b> – A List function that makes the item at the given position the first visible position in the list &quot;XmListSetPos&quot; &quot;List functions&quot; &quot;XmListSetPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListSetPos(
Widget widget,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListSetPos</b> makes the item at the given position the first visible position in the list.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the item to be made the first visible item in the list. A value of 1 indicates that the first item in the list is the first visible item; a value of 2 indicates that the second item is the first visible item; and so on. A value of 0 (zero) indicates that the last item in the list is the first visible item.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

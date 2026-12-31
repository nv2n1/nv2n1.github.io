---
title: "xmlistitempos(3)"
name: "xmlistitempos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistitempos/"
description: "XmListItemPos – A List function that returns the position of an item in the list \"XmListItemPos\" \"List functions\" \"XmListItemPos\""
---

<p><b>XmListItemPos</b> – A List function that returns the position of an item in the list &quot;XmListItemPos&quot; &quot;List functions&quot; &quot;XmListItemPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
int XmListItemPos(
Widget widget,
XmString item);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListItemPos</b> returns the position of the first instance of the specified item in a list.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget</dd> 
<dt><i>item</i></dt> 
<dd>Specifies the item whose position is returned</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the position in the list of the first instance of the specified item. The position of the first item in the list is 1; the position of the second item is 2; and so on. This function returns 0 (zero) if the item is not found.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

---
title: "xmlistsetitem(3)"
name: "xmlistsetitem"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistsetitem/"
description: "XmListSetItem – A List function that makes an existing item the first visible item in the list \"XmListSetItem\" \"List functions\" \"XmListSetItem\""
---

<p><b>XmListSetItem</b> – A List function that makes an existing item the first visible item in the list &quot;XmListSetItem&quot; &quot;List functions&quot; &quot;XmListSetItem&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListSetItem(
Widget widget,
XmString item);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListSetItem</b> makes the first item in the list that matches <i>item</i> the first visible item in the list.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget from whose list an item is made the first visible</dd> 
<dt><i>item</i></dt> 
<dd>Specifies the item</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

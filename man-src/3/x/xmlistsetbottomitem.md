---
title: "xmlistsetbottomitem(3)"
name: "xmlistsetbottomitem"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistsetbottomitem/"
description: "XmListSetBottomItem – A List function that makes an existing item the last visible item in the list \"XmListSetBottomItem\" \"List functions\" \"XmListSetBottomItem\""
---

<p><b>XmListSetBottomItem</b> – A List function that makes an existing item the last visible item in the list &quot;XmListSetBottomItem&quot; &quot;List functions&quot; &quot;XmListSetBottomItem&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListSetBottomItem(
Widget widget,
XmString item);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListSetBottomItem</b> makes the first item in the list that matches <i>item</i> the last visible item in the list.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget from whose list an item is made the last visible</dd> 
<dt><i>item</i></dt> 
<dd>Specifies the item</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

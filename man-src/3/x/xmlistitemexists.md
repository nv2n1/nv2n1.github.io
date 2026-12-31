---
title: "xmlistitemexists(3)"
name: "xmlistitemexists"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistitemexists/"
description: "XmListItemExists – A List function that checks if a specified item is in the list \"XmListItemExists\" \"List functions\" \"XmListItemExists\""
---

<p><b>XmListItemExists</b> – A List function that checks if a specified item is in the list &quot;XmListItemExists&quot; &quot;List functions&quot; &quot;XmListItemExists&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
Boolean XmListItemExists(
Widget widget,
XmString item);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListItemExists</b> is a Boolean function that checks if a specified item is present in the list.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget</dd> 
<dt><i>item</i></dt> 
<dd>Specifies the item whose presence is checked</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns True if the specified item is present in the list.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

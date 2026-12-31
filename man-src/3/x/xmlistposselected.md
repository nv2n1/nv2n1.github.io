---
title: "xmlistposselected(3)"
name: "xmlistposselected"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistposselected/"
description: "XmListPosSelected – A List function that determines if the list item at a specified position is selected \"XmListPosSelected\" \"List functions\" \"XmListPosSelected\""
---

<p><b>XmListPosSelected</b> – A List function that determines if the list item at a specified position is selected &quot;XmListPosSelected&quot; &quot;List functions&quot; &quot;XmListPosSelected&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
Boolean XmListPosSelected(
Widget widget,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmPosSelected</b> determines if the list item at the specified position is selected or not.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the list item. A value of 1 indicates the first item in the list; a value of 2 indicates the second item; and so on. A value of 0 (zero) specifies the last item in the list.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns True if the list item is selected; otherwise, returns False if the item is not selected or the specified position is invalid.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

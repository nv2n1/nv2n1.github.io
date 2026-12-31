---
title: "xmlistsetkbditempos(3)"
name: "xmlistsetkbditempos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistsetkbditempos/"
description: "XmListSetKbdItemPos – A List function that sets the location cursor at a specified position \"XmListSetKbdItemPos\" \"List functions\" \"XmListSetKbdItemPos\""
---

<p><b>XmListSetKbdItemPos</b> – A List function that sets the location cursor at a specified position &quot;XmListSetKbdItemPos&quot; &quot;List functions&quot; &quot;XmListSetKbdItemPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
Boolean XmListSetKbdItemPos(
Widget widget,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListSetKbdItemPos</b> sets the location cursor at the item specified by <i>position</i>. This function does not determine if the item at the specified position is selected or not.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the item at which the location cursor is set. A value of 1 indicates the first item in the list; a value of 2 indicates the second item; and so on. A value of 0 (zero) sets the location cursor at the last item in the list.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns False if no item exists at the specified position or if the list is empty; otherwise, returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

---
title: "xmlistsetbottompos(3)"
name: "xmlistsetbottompos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistsetbottompos/"
description: "XmListSetBottomPos – A List function that makes a specified item the last visible item in the list \"XmListSetBottomPos\" \"List functions\" \"XmListSetBottomPos\""
---

<p><b>XmListSetBottomPos</b> – A List function that makes a specified item the last visible item in the list &quot;XmListSetBottomPos&quot; &quot;List functions&quot; &quot;XmListSetBottomPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListSetBottomPos(
Widget widget,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListSetBottomPos</b> makes the item at the specified position the last visible item in the List.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the item to be made the last visible item in the list. A value of 1 indicates that the first item in the list is the last visible item; a value of 2 indicates that the second item is the last visible item; and so on. A value of 0 (zero) indicates that the last item in the list is the last visible item.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>

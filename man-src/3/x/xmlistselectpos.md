---
title: "xmlistselectpos(3)"
name: "xmlistselectpos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistselectpos/"
description: "XmListSelectPos – A List function that selects an item at a specified position in the list \"XmListSelectPos\" \"List functions\" \"XmListSelectPos\""
---

<p><b>XmListSelectPos</b> – A List function that selects an item at a specified position in the list &quot;XmListSelectPos&quot; &quot;List functions&quot; &quot;XmListSelectPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListSelectPos(
Widget widget,
int position,
Boolean notify);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListSelectPos</b> highlights a List item at the specified position and adds it to the list of selected items.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the item to be selected. A value of 1 indicates that the first item in the list is selected; a value of 2 indicates that the second item is selected; and so on. A value of 0 (zero) indicates that the last item in the list is selected.</dd> 
<dt><i>notify</i></dt> 
<dd>Specifies a Boolean value that when TRUE invokes the selection callback for the current mode. From an application interface view, calling this function with <i>notify</i> True is indistinguishable from a user-initiated selection action. When <i>notify</i> is FALSE, no callbacks are called.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3) and <b><a href="/docs/linux/man/3-xmlistselectitem/">XmListSelectItem</a></b>(3).</p>

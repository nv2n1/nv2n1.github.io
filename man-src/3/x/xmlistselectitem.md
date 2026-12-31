---
title: "xmlistselectitem(3)"
name: "xmlistselectitem"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistselectitem/"
description: "XmListSelectItem – A List function that selects an item in the list \"XmListSelectItem\" \"List functions\" \"XmListSelectItem\""
---

<p><b>XmListSelectItem</b> – A List function that selects an item in the list &quot;XmListSelectItem&quot; &quot;List functions&quot; &quot;XmListSelectItem&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListSelectItem(
Widget widget,
XmString item,
Boolean notify);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListSelectItem</b> highlights and adds to the selected list the first item in the list that matches <i>item</i>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget from whose list an item is selected.</dd> 
<dt><i>item</i></dt> 
<dd>Specifies the item to be selected in the List widget. If <i>item</i> appears more than once in the List, only the first occurrence is matched.</dd> 
<dt><i>notify</i></dt> 
<dd>Specifies a Boolean value that when TRUE invokes the selection callback for the current mode. From an application interface view, calling this function with <i>notify</i> True is indistinguishable from a user-initiated selection action. When <i>notify</i> is FALSE, no callbacks are called.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3) and <b><a href="/docs/linux/man/3-xmlistselectpos/">XmListSelectPos</a></b>(3).</p>

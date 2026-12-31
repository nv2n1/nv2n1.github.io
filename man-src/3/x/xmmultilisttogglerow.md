---
title: "xmmultilisttogglerow(3)"
name: "xmmultilisttogglerow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmultilisttogglerow/"
description: "XmMultiListToggleRow – An MultiList function that toggles the selection state of a specified row \"XmMultiListToggleRow\" \"Extended List functions\" \"XmMultiListToggleRow\""
---

<p><b>XmMultiListToggleRow</b> – An MultiList function that toggles the selection state of a specified row &quot;XmMultiListToggleRow&quot; &quot;Extended List functions&quot; &quot;XmMultiListToggleRow&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MultiList.h&gt;
void XmMultiListToggleRow(
Widget widget,
short row);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMultiListToggleRow</b> toggles the selection state of a row designated by row argument of the passed MultiList widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the MultiList from whose list an item is unselected.</dd> 
<dt><i>row</i></dt> 
<dd>Specified the number of row to toggle.</dd>
</dl>
<p>For a complete definition of MultiList and its associated resources, see <b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p>

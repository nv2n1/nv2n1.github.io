---
title: "xmmultilistdeselectrow(3)"
name: "xmmultilistdeselectrow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmultilistdeselectrow/"
description: "XmMultiListDeselectRow – A MultiList function that deselects a row in the list \"XmMultiListSelectRow\" \"MultiList functions\" \"XmMultiListSelectRow\""
---

<p><b>XmMultiListDeselectRow</b> – A MultiList function that deselects a row in the list &quot;XmMultiListSelectRow&quot; &quot;MultiList functions&quot; &quot;XmMultiListSelectRow&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MultiList.h&gt;
void XmMultiListDeselectRow(
Widget widget,
XmString row);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMultiListDeselectRow</b> unhighlights the specified row in the MultiList widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the MultiList widget from whose list an item is deselected.</dd> 
<dt><i>row</i></dt> 
<dd>Specifies the row number (starting from 0) to be deselected in the MultiList widget.</dd>
</dl>
<p>For a complete definition of MultiList and its associated resources, see <b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p>

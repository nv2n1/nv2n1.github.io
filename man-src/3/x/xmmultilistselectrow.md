---
title: "xmmultilistselectrow(3)"
name: "xmmultilistselectrow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmultilistselectrow/"
description: "XmMultiListSelectRow – A MultiList function that selects a row in the list \"XmMultiListSelectRow\" \"MultiList functions\" \"XmMultiListSelectRow\""
---

<p><b>XmMultiListSelectRow</b> – A MultiList function that selects a row in the list &quot;XmMultiListSelectRow&quot; &quot;MultiList functions&quot; &quot;XmMultiListSelectRow&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MultiList.h&gt;
void XmMultiListSelectRow(
Widget widget,
XmString row,
Boolean notify);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMultiListSelectRow</b> highlights the specified row in the MultiList widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the MultiList widget from whose list an item is selected.</dd> 
<dt><i>row</i></dt> 
<dd>Specifies the row number (starting from 0) to be selected in the MultiList widget.</dd> 
<dt><i>notify</i></dt> 
<dd>Specifies a Boolean value that when TRUE invokes the selection callback for the current mode. From an application interface view, calling this function with <i>notify</i> True is indistinguishable from a user-initiated selection action. When <i>notify</i> is FALSE, no callbacks are called.</dd>
</dl>
<p>For a complete definition of MultiList and its associated resources, see <b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p>

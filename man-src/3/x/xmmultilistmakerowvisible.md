---
title: "xmmultilistmakerowvisible(3)"
name: "xmmultilistmakerowvisible"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmultilistmakerowvisible/"
description: "XmMultiListMakeRowVisible – A MultiList function that shifts the visible list rows as desired \"XmMultiListSelectRow\" \"MultiList functions\" \"XmMultiListSelectRow\""
---

<p><b>XmMultiListMakeRowVisible</b> – A MultiList function that shifts the visible list rows as desired &quot;XmMultiListSelectRow&quot; &quot;MultiList functions&quot; &quot;XmMultiListSelectRow&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MultiList.h&gt;
void XmMultiListMakeRowVisible(
Widget widget,
int row);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMultiListMakeRowVisible</b> makes specified row visible.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the MultiList widget from whose list an item is selected.</dd> 
<dt><i>row</i></dt> 
<dd>Specifies the row number (starting from 0) to be visible in the MultiList widget.</dd>
</dl>
<p>For a complete definition of MultiList and its associated resources, see <b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p>

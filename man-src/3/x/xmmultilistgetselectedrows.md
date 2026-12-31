---
title: "xmmultilistgetselectedrows(3)"
name: "xmmultilistgetselectedrows"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmultilistgetselectedrows/"
description: "XmMultiListGetSelectedRows – an MultiList function that returns the rows that currently are selected. \"XmMultiListGetSelectedRows\" \"List functions\" \"XmMultiListGetSelectedRows\""
---

<p><b>XmMultiListGetSelectedRows</b> – an MultiList function that returns the rows that currently are selected. &quot;XmMultiListGetSelectedRows&quot; &quot;List functions&quot; &quot;XmMultiListGetSelectedRows&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MultiList.h&gt;
XmMultiListRowInfo ** XmMultiListGetSelectedRows(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p>Use this routine to find the rows that currently are selected in an MultiList widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the MultiList widget.</dd>
</dl>
<p>For a complete definition of MultiList and its associated resources, see <b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p> <h2>RETURN</h2>
<p>The XmMultiListRowInfo ** returned by this function contains a NULL terminated array of XmMultiListRowInfo pointers. The calling routine is responsible for freeing the returned pointer with XtFree(). The function will return NULL if no elements are selected.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p>

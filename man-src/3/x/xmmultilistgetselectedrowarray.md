---
title: "xmmultilistgetselectedrowarray(3)"
name: "xmmultilistgetselectedrowarray"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmultilistgetselectedrowarray/"
description: "XmMultiListGetSelectedRowArray – an MultiList function that returns an array of integers which are selected row numbers. \"XmMultiListGetSelectedRowArray\" \"List functions\" \"XmMultiListGetSelectedRowArray\""
---

<p><b>XmMultiListGetSelectedRowArray</b> – an MultiList function that returns an array of integers which are selected row numbers. &quot;XmMultiListGetSelectedRowArray&quot; &quot;List functions&quot; &quot;XmMultiListGetSelectedRowArray&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MultiList.h&gt;
int * XmMultiListGetSelectedRowArray(
Widget widget,
int * num_rows);</code></pre><h2>DESCRIPTION</h2>
<p>This routine creates an array of integers which are selected row numbers in the MultiList widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the MultiList widget.</dd> 
<dt><i>num_rows</i></dt> 
<dd>Specifies pointer to the integer indicates number of returned row numbers.</dd>
</dl>
<p>For a complete definition of MultiList and its associated resources, see <b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p> <h2>RETURN</h2>
<p>The <b>int *</b> returned by this function contains a selected rows numbers array. The calling routine is responsible for freeing the returned pointer with XtFree(). The function will return NULL if no elements are selected.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p>

---
title: "xmmultilistdeselectitems(3)"
name: "xmmultilistdeselectitems"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmultilistdeselectitems/"
description: "XmMultiListDeselectItems – A MultiList function that deselects items in the list by matching column entries \"XmMultiListDeselectItems\" \"List functions\" \"XmMultiListDeselectItems\""
---

<p><b>XmMultiListDeselectItems</b> – A MultiList function that deselects items in the list by matching column entries &quot;XmMultiListDeselectItems&quot; &quot;List functions&quot; &quot;XmMultiListDeselectItems&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MultiList.h&gt;
void XmMultiListDeselectItems(
Widget widget,
XmString item,
int column);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMultiListDeselectItems</b> unhighlights rows in the list where column number <i>column</i> matches <i>item</i>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the MultiList widget from whose list an item is selected.</dd> 
<dt><i>item</i></dt> 
<dd>Specifies XmString to use as selection key.</dd> 
<dt><i>column</i></dt> 
<dd>Specifies a column number (starting from 0) to match, or XmANY_COLUMN for looking for any column.</dd>
</dl>
<p>For a complete definition of MultiList and its associated resources, see <b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p>

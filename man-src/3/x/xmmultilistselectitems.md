---
title: "xmmultilistselectitems(3)"
name: "xmmultilistselectitems"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmultilistselectitems/"
description: "XmMultiListSelectItems – A MultiList function that selects items in the list by matching column entries \"XmMultiListSelectItems\" \"List functions\" \"XmMultiListSelectItems\""
---

<p><b>XmMultiListSelectItems</b> – A MultiList function that selects items in the list by matching column entries &quot;XmMultiListSelectItems&quot; &quot;List functions&quot; &quot;XmMultiListSelectItems&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MultiList.h&gt;
void XmMultiListSelectItems(
Widget widget,
XmString item,
int column,
Boolean notify);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMultiListSelectItems</b> highlights rows in the list where column number <i>column</i> matches <i>item</i>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the MultiList widget from whose list an item is selected.</dd> 
<dt><i>item</i></dt> 
<dd>Specifies XmString to use as selection key.</dd> 
<dt><i>column</i></dt> 
<dd>Specifies a column number (starting from 0) to match, or XmANY_COLUMN for looking for any column.</dd> 
<dt><i>notify</i></dt> 
<dd>Specifies a Boolean value that when TRUE invokes the selection callback for the current mode. From an application interface view, calling this function with <i>notify</i> True is indistinguishable from a user-initiated selection action. When <i>notify</i> is FALSE, no callbacks are called.</dd>
</dl>
<p>For a complete definition of MultiList and its associated resources, see <b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3) and <b>XmMultiListGetSelectRows</b>(3).</p>

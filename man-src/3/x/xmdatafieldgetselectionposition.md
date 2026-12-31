---
title: "xmdatafieldgetselectionposition(3)"
name: "xmdatafieldgetselectionposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdatafieldgetselectionposition/"
description: "XmDataFieldGetSelectionPosition – A DataField function that accesses the position of the primary selection \"XmDataFieldGetSelection\\%Position\" \"DataField functions\" \"XmDataFieldGetSelection\\%Position\""
---

<p><b>XmDataFieldGetSelectionPosition</b> – A DataField function that accesses the position of the primary selection &quot;XmDataFieldGetSelection\%Position&quot; &quot;DataField functions&quot; &quot;XmDataFieldGetSelection\%Position&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
Boolean XmDataFieldGetSelectionPosition(
Widget widget,
XmTextPosition *left,
XmTextPosition *right);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDataFieldGetSelectionPosition</b> accesses the left and right position of the primary selection in the text buffer of the DataField widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DataField widget ID</dd> 
<dt><i>left</i></dt> 
<dd>Specifies the pointer in which the position of the left boundary of the primary selection is returned. This is an integer number of characters from the beginning of the buffer. The first character position is 0 (zero).</dd> 
<dt><i>right</i></dt> 
<dd>Specifies the pointer in which the position of the right boundary of the primary selection is returned. This is an integer number of characters from the beginning of the buffer. The first character position is 0 (zero).</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns True if the widget owns the primary selection; otherwise, it returns False.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p>

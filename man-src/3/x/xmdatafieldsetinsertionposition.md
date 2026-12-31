---
title: "xmdatafieldsetinsertionposition(3)"
name: "xmdatafieldsetinsertionposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdatafieldsetinsertionposition/"
description: "XmDataFieldSetInsertionPosition – A DataField function that sets the position of the insertion cursor \"XmDataFieldSetInsertion\\%Position\" \"DataField functions\" \"XmDataFieldSetInsertion\\%Position\""
---

<p><b>XmDataFieldSetInsertionPosition</b> – A DataField function that sets the position of the insertion cursor &quot;XmDataFieldSetInsertion\%Position&quot; &quot;DataField functions&quot; &quot;XmDataFieldSetInsertion\%Position&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
void XmDataFieldSetInsertionPosition(
Widget widget,
XmDataPosition position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDataFieldSetInsertionPosition</b> sets the insertion cursor position of the DataField widget. This routine also calls the widget's <b>XmNmotionVerifyCallback</b> callbacks if the insertion cursor position changes.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DataField widget ID</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the insert cursor. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p>

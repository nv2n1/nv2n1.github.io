---
title: "xmdatafieldsetselection(3)"
name: "xmdatafieldsetselection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdatafieldsetselection/"
description: "XmDataFieldSetSelection – A DataField function that sets the primary selection of the text \"XmDataFieldSetSelection\" \"DataField functions\" \"XmDataFieldSetSelection\""
---

<p><b>XmDataFieldSetSelection</b> – A DataField function that sets the primary selection of the text &quot;XmDataFieldSetSelection&quot; &quot;DataField functions&quot; &quot;XmDataFieldSetSelection&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
void XmDataFieldSetSelection(
Widget widget,
XmTextPosition first,
XmTextPosition last,
Time time);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDataFieldSetSelection</b> sets the primary selection of the text in the widget. It also sets the insertion cursor position to the last position of the selection and calls the widget's <b>XmNmotionVerifyCallback</b> callbacks. <b>XmDataFieldSetSelection</b> always generates an <b>XmNgainPrimaryCallback</b> unless it fails to take ownership of the primary text selection.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DataField widget ID</dd> 
<dt><i>first</i></dt> 
<dd>Marks the first character position of the text to be selected</dd> 
<dt><i>last</i></dt> 
<dd>Marks the last position of the text to be selected</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time at which the selection value is desired. This should be the same as the time of the event that triggered this request. One source of a valid time stamp is the function <b>XtLastTimestampProcessed</b>.</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p>

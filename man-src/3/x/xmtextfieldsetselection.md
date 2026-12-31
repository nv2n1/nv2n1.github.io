---
title: "xmtextfieldsetselection(3)"
name: "xmtextfieldsetselection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldsetselection/"
description: "XmTextFieldSetSelection – A TextField function that sets the primary selection of the text \"XmTextFieldSetSelection\" \"TextField functions\" \"XmTextFieldSetSelection\""
---

<p><b>XmTextFieldSetSelection</b> – A TextField function that sets the primary selection of the text &quot;XmTextFieldSetSelection&quot; &quot;TextField functions&quot; &quot;XmTextFieldSetSelection&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
void XmTextFieldSetSelection(
Widget widget,
XmTextPosition first,
XmTextPosition last,
Time time);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldSetSelection</b> sets the primary selection of the text in the widget. It also sets the insertion cursor position to the last position of the selection and calls the widget's <b>XmNmotionVerifyCallback</b> callbacks. <b>XmTextFieldSetSelection</b> always generates an <b>XmNgainPrimaryCallback</b> unless it fails to take ownership of the primary text selection.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>first</i></dt> 
<dd>Marks the first character position of the text to be selected</dd> 
<dt><i>last</i></dt> 
<dd>Marks the last position of the text to be selected</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time at which the selection value is desired. This should be the same as the time of the event that triggered this request. One source of a valid time stamp is the function <b>XtLastTimestampProcessed</b>.</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>

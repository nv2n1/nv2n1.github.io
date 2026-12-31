---
title: "xmtextsetselection(3)"
name: "xmtextsetselection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextsetselection/"
description: "XmTextSetSelection – A Text function that sets the primary selection of the text \"XmTextSetSelection\" \"Text functions\" \"XmTextSetSelection\""
---

<p><b>XmTextSetSelection</b> – A Text function that sets the primary selection of the text &quot;XmTextSetSelection&quot; &quot;Text functions&quot; &quot;XmTextSetSelection&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextSetSelection(
Widget widget,
XmTextPosition first,
XmTextPosition last,
Time time);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextSetSelection</b> sets the primary selection of the text in the widget. It also sets the insertion cursor position to the last position of the selection and calls the widget's <b>XmNmotionVerifyCallback</b> callbacks.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>first</i></dt> 
<dd>Marks the first character position of the text to be selected</dd> 
<dt><i>last</i></dt> 
<dd>Marks the last position of the text to be selected</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time at which the selection value is desired. This should be the same as the time of the event that triggered this request. request. One source of a valid time stamp is the function <b>XtLastTimestampProcessed</b>.</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>

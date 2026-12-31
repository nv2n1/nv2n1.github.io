---
title: "xmtextfieldclearselection(3)"
name: "xmtextfieldclearselection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldclearselection/"
description: "XmTextFieldClearSelection – A TextField function that clears the primary selection \"XmTextFieldClearSelection\" \"TextField functions\" \"XmTextFieldClearSelection\""
---

<p><b>XmTextFieldClearSelection</b> – A TextField function that clears the primary selection &quot;XmTextFieldClearSelection&quot; &quot;TextField functions&quot; &quot;XmTextFieldClearSelection&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
void XmTextFieldClearSelection(
Widget widget,
Time time);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldClearSelection</b> clears the primary selection in the TextField widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time at which the selection value is desired. This should be the time of the event that triggered this request.</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>

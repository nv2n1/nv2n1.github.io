---
title: "xmtextfieldseteditable(3)"
name: "xmtextfieldseteditable"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldseteditable/"
description: "XmTextFieldSetEditable – A TextField function that sets the edit permission \"XmTextFieldSetEditable\" \"TextField functions\" \"XmTextFieldSetEditable\""
---

<p><b>XmTextFieldSetEditable</b> – A TextField function that sets the edit permission &quot;XmTextFieldSetEditable&quot; &quot;TextField functions&quot; &quot;XmTextFieldSetEditable&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
void XmTextFieldSetEditable(
Widget widget,
Boolean editable);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldSetEditable</b> sets the edit permission state of the TextField widget. When set to True, the text string can be edited.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>editable</i></dt> 
<dd>Specifies a Boolean value that when True allows text string edits</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>

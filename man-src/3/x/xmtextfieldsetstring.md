---
title: "xmtextfieldsetstring(3)"
name: "xmtextfieldsetstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldsetstring/"
description: "XmTextFieldSetString – A TextField function that sets the string value \"XmTextFieldSetString\" \"TextField functions\" \"XmTextFieldSetString\""
---

<p><b>XmTextFieldSetString</b> – A TextField function that sets the string value &quot;XmTextFieldSetString&quot; &quot;TextField functions&quot; &quot;XmTextFieldSetString&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
void XmTextFieldSetString(
Widget widget,
char * value);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldSetString</b> sets the string value of the TextField widget. This routine calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks. It also sets the insertion cursor position to the beginning of the string and calls the widget's <b>XmNmotionVerifyCallback</b> callbacks.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the character pointer to the string value and places the string into the text edit window</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextfieldsetstringwcs/">XmTextFieldSetStringWcs</a></b>(3).</p>

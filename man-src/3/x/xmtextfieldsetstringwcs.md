---
title: "xmtextfieldsetstringwcs(3)"
name: "xmtextfieldsetstringwcs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldsetstringwcs/"
description: "XmTextFieldSetStringWcs – A TextField function that sets a wide character string value \"XmTextFieldSetStringWcs\" \"TextField functions\" \"XmTextFieldSetStringWcs\""
---

<p><b>XmTextFieldSetStringWcs</b> – A TextField function that sets a wide character string value &quot;XmTextFieldSetStringWcs&quot; &quot;TextField functions&quot; &quot;XmTextFieldSetStringWcs&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
void XmTextFieldSetStringWcs(
Widget widget,
wchar_t *wcstring);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldSetStringWcs</b> sets the wide character string value of the TextField widget. This routine calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks. It also sets the insertion cursor position to the beginning of the string and calls the widget's <b>XmNmotionVerifyCallback</b> callbacks.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>wcstring</i></dt> 
<dd>Specifies the wide character string value</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextfieldsetstring/">XmTextFieldSetString</a></b>(3).</p>

---
title: "xmtextfieldreplacewcs(3)"
name: "xmtextfieldreplacewcs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldreplacewcs/"
description: "XmTextFieldReplaceWcs – A TextField function that replaces part of a wide character string in a TextField widget \"XmTextFieldReplaceWcs\" \"TextField functions\" \"XmTextFieldReplaceWcs\""
---

<p><b>XmTextFieldReplaceWcs</b> – A TextField function that replaces part of a wide character string in a TextField widget &quot;XmTextFieldReplaceWcs&quot; &quot;TextField functions&quot; &quot;XmTextFieldReplaceWcs&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
void XmTextFieldReplaceWcs(
Widget widget,
XmTextPosition from_pos,
XmTextPosition to_pos,
wchar_t *wcstring);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldReplaceWcs</b> replaces part of the wide character string in the TextField widget. The character positions begin at 0 (zero) and are numbered sequentially from the beginning of the text.</p>
<p>An example text replacement would be to replace the second and third characters in the text string. To accomplish this, the parameter <i>from_pos</i> must be 1 and <i>to_pos</i> must be 3. To insert a string after the fourth character, both parameters, <i>from_pos</i> and <i>to_pos</i>, must be 4.</p>
<p>This routine calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks. If the <b>XmNcursorPosition</b> resource is greater than or is the same value as <i>from_pos</i>, the <b>XmNmotionVerifyCallback</b> is called.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>from_pos</i></dt> 
<dd>Specifies the start position of the text to be replaced</dd> 
<dt><i>to_pos</i></dt> 
<dd>Specifies the end position of the text to be replaced</dd> 
<dt><i>wcstring</i></dt> 
<dd>Specifies the wide character string value to be added to the TextField widget</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextfieldreplace/">XmTextFieldReplace</a></b>(3).</p>

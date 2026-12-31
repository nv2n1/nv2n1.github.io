---
title: "xmtextfieldreplace(3)"
name: "xmtextfieldreplace"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldreplace/"
description: "XmTextFieldReplace – A TextField function that replaces part of a text string \"XmTextFieldReplace\" \"TextField functions\" \"XmTextFieldReplace\""
---

<p><b>XmTextFieldReplace</b> – A TextField function that replaces part of a text string &quot;XmTextFieldReplace&quot; &quot;TextField functions&quot; &quot;XmTextFieldReplace&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
void XmTextFieldReplace(
Widget widget,
XmTextPosition from_pos,
XmTextPosition to_pos,
char * value);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldReplace</b> replaces part of the text string in the TextField widget. The character positions begin at 0 (zero) and are numbered sequentially from the beginning of the text.</p>
<p>An example text replacement would be to replace the second and third characters in the text string. To accomplish this, the parameter <i>from_pos</i> must be 1 and <i>to_pos</i> must be 3. To insert a string after the fourth character, both parameters, <i>from_pos</i> and <i>to_pos</i>, must be 4.</p>
<p>This routine calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks. The <b>XmNmotionVerifyCallback</b> is generated if <i>to_pos</i> is less than or equal to the cursor position and the length of <i>value</i> is not the same as the length of the text being replaced, or if the cursor position is between <i>from_pos</i> and <i>to_pos</i>, and the distance from the cursor position to <i>from_pos</i> is greater than the length of <i>value</i>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>from_pos</i></dt> 
<dd>Specifies the start position of the text to be replaced</dd> 
<dt><i>to_pos</i></dt> 
<dd>Specifies the end position of the text to be replaced</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the character string value to be added to the text widget</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3). <b><a href="/docs/linux/man/3-xmtextfieldreplacewcs/">XmTextFieldReplaceWcs</a></b>(3).</p>

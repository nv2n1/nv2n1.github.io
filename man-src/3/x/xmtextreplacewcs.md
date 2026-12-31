---
title: "xmtextreplacewcs(3)"
name: "xmtextreplacewcs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextreplacewcs/"
description: "XmTextReplaceWcs – A Text function that replaces part of a wide character string in a Text widget \"XmTextReplaceWcs\" \"Text functions\" \"XmTextReplaceWcs\""
---

<p><b>XmTextReplaceWcs</b> – A Text function that replaces part of a wide character string in a Text widget &quot;XmTextReplaceWcs&quot; &quot;Text functions&quot; &quot;XmTextReplaceWcs&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextReplaceWcs(
Widget widget,
XmTextPosition from_pos,
XmTextPosition to_pos,
wchar_t *wcstring);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextReplaceWcs</b> replaces part of the wide character string in the Text widget. The character positions begin at zero and are numbered sequentially from the beginning of the text.</p>
<p>An example text replacement would be to replace the second and third characters in the text string. To accomplish this, the <i>from_pos</i> parameter must be 1 and the <i>to_pos</i> parameter must be 3. To insert a string after the fourth character, both the <i>from_pos</i> and <i>to_pos</i> parameters must be 4.</p>
<p>This routine calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks. This routine calls the widget's <b>XmNmotionVerifyCallback</b> callback when <i>from_pos</i> is less than or equal to the cursor position.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>from_pos</i></dt> 
<dd>Specifies the start position of the text to be replaced</dd> 
<dt><i>to_pos</i></dt> 
<dd>Specifies the end position of the text to be replaced</dd> 
<dt><i>wcstring</i></dt> 
<dd>Specifies the wide character string value to be added to the Text widget</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextreplace/">XmTextReplace</a></b>(3).</p>

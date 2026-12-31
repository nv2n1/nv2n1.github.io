---
title: "xmtextinsertwcs(3)"
name: "xmtextinsertwcs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextinsertwcs/"
description: "XmTextInsertWcs – A Text function that inserts a wide character string into a Text widget \"XmTextInsertWcs\" \"Text functions\" \"XmTextInsertWcs\""
---

<p><b>XmTextInsertWcs</b> – A Text function that inserts a wide character string into a Text widget &quot;XmTextInsertWcs&quot; &quot;Text functions&quot; &quot;XmTextInsertWcs&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextInsertWcs(
Widget widget,
XmTextPosition position,
wchar_t *wcstring);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextInsertWcs</b> inserts a wide character string into the Text widget at a specified location. The character positions begin at 0 (zero) and are numbered sequentially from the beginning of the text. For example, to insert a string after the fourth character, the <i>position</i> parameter must be 4.</p>
<p>This routine calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks. If the <b>XmNcursorPosition</b> resource is greater than or is the same value as <i>position</i>, the <b>XmNmotionVerifyCallback</b> is called.</p>
<p>Note that, if <i>value</i> is a null string, no callbacks will be generated, since no modifications will have been made.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position in the text string where the new character string is to be inserted</dd> 
<dt><i>wcstring</i></dt> 
<dd>Specifies the wide character string value to be added to the Text widget</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextinsert/">XmTextInsert</a></b>(3).</p>

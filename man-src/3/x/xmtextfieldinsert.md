---
title: "xmtextfieldinsert(3)"
name: "xmtextfieldinsert"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldinsert/"
description: "XmTextFieldInsert – A TextField function that inserts a character string into a text string \"XmTextFieldInsert\" \"TextField functions\" \"XmTextFieldInsert\""
---

<p><b>XmTextFieldInsert</b> – A TextField function that inserts a character string into a text string &quot;XmTextFieldInsert&quot; &quot;TextField functions&quot; &quot;XmTextFieldInsert&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
void XmTextFieldInsert(
Widget widget,
XmTextPosition position,
char * value);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldInsert</b> inserts a character string into the text string in the TextField widget. The character positions begin at 0 (zero) and are numbered sequentially from the beginning of the text. For example, to insert a string after the fourth character, the <i>position</i> parameter must be 4.</p>
<p>This routine calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks. If the <b>XmNcursorPosition</b> resource is greater than or is the same value as <i>position</i>, the <b>XmNmotionVerifyCallback</b> is called.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position in the text string where the character string is to be inserted</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the character string value to be added to the text widget</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextfieldinsertwcs/">XmTextFieldInsertWcs</a></b>(3).</p>

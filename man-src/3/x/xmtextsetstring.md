---
title: "xmtextsetstring(3)"
name: "xmtextsetstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextsetstring/"
description: "XmTextSetString – A Text function that sets the string value \"XmTextSetString\" \"Text functions\" \"XmTextSetString\""
---

<p><b>XmTextSetString</b> – A Text function that sets the string value &quot;XmTextSetString&quot; &quot;Text functions&quot; &quot;XmTextSetString&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextSetString(
Widget widget,
char * value);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextSetString</b> sets the string value of the Text widget. This routine calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks. This function also sets the insertion cursor position to the beginning of the string and calls the widget's <b>XmNmotionVerifyCallback</b> callbacks.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the character pointer to the string value and places the string into the text edit window</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextsetstringwcs/">XmTextSetStringWcs</a></b>(3).</p>

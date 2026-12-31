---
title: "xmtextsetstringwcs(3)"
name: "xmtextsetstringwcs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextsetstringwcs/"
description: "XmTextSetStringWcs – A Text function that sets a wide character string value \"XmTextSetStringWcs\" \"Text functions\" \"XmTextSetStringWcs\""
---

<p><b>XmTextSetStringWcs</b> – A Text function that sets a wide character string value &quot;XmTextSetStringWcs&quot; &quot;Text functions&quot; &quot;XmTextSetStringWcs&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextSetStringWcs(
Widget widget,
wchar_t *wcstring);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextSetStringWcs</b> sets the wide character string value of the Text widget. This routine calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks. This function also sets the insertion cursor position to the beginning of the string and calls the widget's <b>XmNmotionVerifyCallback</b> callbacks.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the wide character string value</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextsetstring/">XmTextSetString</a></b>(3).</p>

---
title: "xmtextfieldremove(3)"
name: "xmtextfieldremove"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldremove/"
description: "XmTextFieldRemove – A TextField function that deletes the primary selection \"XmTextFieldRemove\" \"TextField functions\" \"XmTextFieldRemove\""
---

<p><b>XmTextFieldRemove</b> – A TextField function that deletes the primary selection &quot;XmTextFieldRemove&quot; &quot;TextField functions&quot; &quot;XmTextFieldRemove&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
Boolean XmTextFieldRemove(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldRemove</b> deletes the primary selected text. If there is a selection, this routine also calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks. This function may also call the <b>XmNmotionVerifyCallback</b> callback.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID.</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns False if the primary selection is NULL or if the <i>widget</i> does not own the primary selection. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>

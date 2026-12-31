---
title: "xmtextremove(3)"
name: "xmtextremove"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextremove/"
description: "XmTextRemove – A Text function that deletes the primary selection \"XmTextRemove\" \"Text functions\" \"XmTextRemove\""
---

<p><b>XmTextRemove</b> – A Text function that deletes the primary selection &quot;XmTextRemove&quot; &quot;Text functions&quot; &quot;XmTextRemove&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
Boolean XmTextRemove(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextRemove</b> deletes the primary selected text. If there is a selection, this routine also calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks. This function may also call the <b>XmNmotionVerifyCallback</b> callback.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID.</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns False if the primary selection is NULL or if the <i>widget</i> does not own the primary selection. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>

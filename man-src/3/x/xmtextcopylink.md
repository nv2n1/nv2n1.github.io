---
title: "xmtextcopylink(3)"
name: "xmtextcopylink"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextcopylink/"
description: "XmTextCopyLink – A Text function that copies a link to the primary selection to the clipboard \"XmTextCopyLink\" \"Text functions\" \"XmTextCopyLink\""
---

<p><b>XmTextCopyLink</b> – A Text function that copies a link to the primary selection to the clipboard &quot;XmTextCopyLink&quot; &quot;Text functions&quot; &quot;XmTextCopyLink&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
Boolean XmTextCopyLink(
Widget widget,
Time time);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextCopyLink</b> copies a link to the primary selected text to the clipboard. This routine calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, with the <i>selection</i> member of the <b>XmConvertCallbackStruct</b> set to <b>CLIPBOARD</b> and with the <i>parm</i> member set to <b>XmLINK</b>. The Text widget itself does not copy any links; <b>XmNconvertCallback</b> procedures are responsible for copying the link to the clipboard and for taking any related actions.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time of the transfer. This should be the time of the event which triggered this request. One source of a valid time stamp is the function <b>XtLastTimestampProcessed</b>.</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns False if the primary selection is NULL, if the <i>widget</i> does not own the primary selection, if the function is unable to gain ownership of the clipboard selection, or if no data is placed on the clipboard. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>

---
title: "xmtextfieldcopylink(3)"
name: "xmtextfieldcopylink"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldcopylink/"
description: "XmTextFieldCopyLink – A TextField function that copies a link to the primary selection to the clipboard \"XmTextFieldCopyLink\" \"TextField functions\" \"XmTextFieldCopyLink\""
---

<p><b>XmTextFieldCopyLink</b> – A TextField function that copies a link to the primary selection to the clipboard &quot;XmTextFieldCopyLink&quot; &quot;TextField functions&quot; &quot;XmTextFieldCopyLink&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
Boolean XmTextFieldCopyLink(
Widget widget,
Time time);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldCopyLink</b> copies a link to the primary selected text to the clipboard. This routine calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, with the <i>selection</i> member of the <b>XmConvertCallbackStruct</b> set to <b>CLIPBOARD</b> and with the <i>parm</i> member set to <b>XmLINK</b>. The TextField widget itself does not copy any links; <b>XmNconvertCallback</b> procedures are responsible for copying the link to the clipboard and for taking any related actions.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time of the transfer. This should be the time of the event which triggered this request. One source of a valid time stamp is the function <b>XtLastTimestampProcessed</b>.</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns False if the primary selection is NULL, if the <i>widget</i> does not own the primary selection, if the function is unable to gain ownership of the clipboard selection, or if no data is placed on the clipboard. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>

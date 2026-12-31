---
title: "xmtextpastelink(3)"
name: "xmtextpastelink"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextpastelink/"
description: "XmTextPasteLink – A Text function that inserts a link to the clipboard selection \"XmTextPasteLink\" \"Text functions\" \"XmTextPasteLink\""
---

<p><b>XmTextPasteLink</b> – A Text function that inserts a link to the clipboard selection &quot;XmTextPasteLink&quot; &quot;Text functions&quot; &quot;XmTextPasteLink&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
Boolean XmTextPasteLink(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextPasteLink</b> inserts a link to the clipboard selection at the insertion cursor. This routine calls the widget's <b>XmNdestinationCallback</b> procedures with the <i>selection</i> member of the <b>XmDestinationCallbackStruct</b> set to <b>CLIPBOARD</b> and with the <i>operation</i> member set to <b>XmLINK</b>. The Text widget itself performs no transfers; the <b>XmNdestinationCallback</b> procedures are responsible for inserting the link to the clipboard selection and for taking any related actions.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID.</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns False if no transfers take place. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>

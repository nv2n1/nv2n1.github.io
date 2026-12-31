---
title: "xmtextfieldpastelink(3)"
name: "xmtextfieldpastelink"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldpastelink/"
description: "XmTextFieldPasteLink – A TextField function that inserts a link to the clipboard selection \"XmTextFieldPasteLink\" \"TextField functions\" \"XmTextFieldPasteLink\""
---

<p><b>XmTextFieldPasteLink</b> – A TextField function that inserts a link to the clipboard selection &quot;XmTextFieldPasteLink&quot; &quot;TextField functions&quot; &quot;XmTextFieldPasteLink&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
Boolean XmTextFieldPasteLink(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldPasteLink</b> inserts a link to the clipboard selection at the insertion cursor. This routine calls the widget's <b>XmNdestinationCallback</b> procedures with the <i>selection</i> member of the <b>XmDestinationCallbackStruct</b> set to <b>CLIPBOARD</b> and with the <i>operation</i> member set to <b>XmLINK</b>. The TextField widget itself performs no transfers; the <b>XmNdestinationCallback</b> procedures are responsible for inserting the link to the clipboard selection and for taking any related actions.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID.</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns False if no transfers take place. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>

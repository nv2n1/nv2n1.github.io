---
title: "xmtextfieldpaste(3)"
name: "xmtextfieldpaste"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldpaste/"
description: "XmTextFieldPaste – A TextField function that inserts the clipboard selection \"XmTextFieldPaste\" \"TextField functions\" \"XmTextFieldPaste\""
---

<p><b>XmTextFieldPaste</b> – A TextField function that inserts the clipboard selection &quot;XmTextFieldPaste&quot; &quot;TextField functions&quot; &quot;XmTextFieldPaste&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
Boolean XmTextFieldPaste(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldPaste</b> inserts the clipboard selection at the insertion cursor of the destination widget. If <b>XmNpendingDelete</b> is True and the insertion cursor is inside the current selection, the clipboard selection replaces the selected text.</p>
<p>This routine calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks.</p>
<p>This routine calls the widget's <b>XmNdestinationCallback</b> procedures with the <i>selection</i> member of the <b>XmDestinationCallbackStruct</b> set to <b>CLIPBOARD</b> and with the <i>operation</i> member set to <b>XmCOPY</b>. If the <b>XmNcursorPosition</b> resource is greater than or is the same value as the position where the selection is to be inserted, the <b>XmNmotionVerifyCallback</b> is called.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID.</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns False if no transfers take place. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>

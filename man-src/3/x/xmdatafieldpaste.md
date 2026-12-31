---
title: "xmdatafieldpaste(3)"
name: "xmdatafieldpaste"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdatafieldpaste/"
description: "XmDataFieldPaste – A DataField function that inserts the clipboard selection \"XmDataFieldPaste\" \"DataField functions\" \"XmDataFieldPaste\""
---

<p><b>XmDataFieldPaste</b> – A DataField function that inserts the clipboard selection &quot;XmDataFieldPaste&quot; &quot;DataField functions&quot; &quot;XmDataFieldPaste&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
Boolean XmDataFieldPaste(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDataFieldPaste</b> inserts the clipboard selection at the insertion cursor of the destination widget. If <b>XmNpendingDelete</b> is True and the insertion cursor is inside the current selection, the clipboard selection replaces the selected text.</p>
<p>This routine calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks.</p>
<p>This routine calls the widget's <b>XmNdestinationCallback</b> procedures with the <i>selection</i> member of the <b>XmDestinationCallbackStruct</b> set to <b>CLIPBOARD</b> and with the <i>operation</i> member set to <b>XmCOPY</b>. If the <b>XmNcursorPosition</b> resource is greater than or is the same value as the position where the selection is to be inserted, the <b>XmNmotionVerifyCallback</b> is called.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DataField widget ID.</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns False if no transfers take place. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p>

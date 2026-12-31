---
title: "xmdatafieldcut(3)"
name: "xmdatafieldcut"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdatafieldcut/"
description: "XmDataFieldCut – A DataField function that copies the primary selection to the clipboard and deletes the selected text \"XmDataFieldCut\" \"DataField functions\" \"XmDataFieldCut\""
---

<p><b>XmDataFieldCut</b> – A DataField function that copies the primary selection to the clipboard and deletes the selected text &quot;XmDataFieldCut&quot; &quot;DataField functions&quot; &quot;XmDataFieldCut&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
Boolean XmDataFieldCut(
Widget widget,
Time time);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDataFieldCut</b> copies the primary selected text to the clipboard and then deletes the primary selected text. This routine calls the widget's <b>XmNvalueChangedCallback</b> and verification callbacks, either <b>XmNmodifyVerifyCallback</b> or <b>XmNmodifyVerifyCallbackWcs</b>, or both. If both verification callback lists are registered, the procedures of the <b>XmNmodifyVerifyCallback</b> list are executed first and the resulting data is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callbacks.</p>
<p>This routine calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, with the <i>selection</i> member of the <b>XmConvertCallbackStruct</b> set to <b>CLIPBOARD</b> and with the <i>parm</i> member set to <b>XmMOVE</b>. If the transfer is successful, this routine then calls the <b>XmNconvertCallback</b> procedures for the <b>CLIPBOARD</b> selection and the <b>DELETE</b> target.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DataField widget ID.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time at which the selection value is to be modified. This should be the time of the event that triggered this request.</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns False if the primary selection is NULL, if the <i>widget</i> does not own the primary selection, if the function is unable to gain ownership of the clipboard selection, or if no data is placed on the clipboard. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p>

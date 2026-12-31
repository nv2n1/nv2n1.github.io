---
title: "xmdatafieldcopy(3)"
name: "xmdatafieldcopy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdatafieldcopy/"
description: "XmDataFieldCopy – A DataField function that copies the primary selection to the clipboard \"XmDataFieldCopy\" \"DataField functions\" \"XmDataFieldCopy\""
---

<p><b>XmDataFieldCopy</b> – A DataField function that copies the primary selection to the clipboard &quot;XmDataFieldCopy&quot; &quot;DataField functions&quot; &quot;XmDataFieldCopy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
Boolean XmDataFieldCopy(
Widget widget,
Time time);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDataFieldCopy</b> copies the primary selected text to the clipboard.</p>
<p>This routine calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, with the <i>selection</i> member of the <b>XmConvertCallbackStruct</b> set to <b>CLIPBOARD</b> and with the <i>parm</i> member set to <b>XmCOPY</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DataField widget ID.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time at which the selection value is to be modified. This should be the time of the event that triggered this request.</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns False if the primary selection is NULL, if the <i>widget</i> does not own the primary selection, if the function is unable to gain ownership of the clipboard selection, or if no data is placed on the clipboard. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p>

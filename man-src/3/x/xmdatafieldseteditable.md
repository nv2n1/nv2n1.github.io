---
title: "xmdatafieldseteditable(3)"
name: "xmdatafieldseteditable"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdatafieldseteditable/"
description: "XmDataFieldSetEditable – A DataField function that sets the edit permission \"XmDataFieldSetEditable\" \"DataField functions\" \"XmDataFieldSetEditable\""
---

<p><b>XmDataFieldSetEditable</b> – A DataField function that sets the edit permission &quot;XmDataFieldSetEditable&quot; &quot;DataField functions&quot; &quot;XmDataFieldSetEditable&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
void XmDataFieldSetEditable(
Widget widget,
Boolean editable);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDataFieldSetEditable</b> sets the edit permission state of the DataField widget. When set to True, the text string can be edited.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DataField widget ID</dd> 
<dt><i>editable</i></dt> 
<dd>Specifies a Boolean value that when True allows text string edits</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p>

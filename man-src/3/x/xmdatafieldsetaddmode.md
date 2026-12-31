---
title: "xmdatafieldsetaddmode(3)"
name: "xmdatafieldsetaddmode"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdatafieldsetaddmode/"
description: "XmDataFieldSetAddMode – A DataField function that sets the state of Add mode \"XmDataFieldSetAddMode\" \"DataField functions\" \"XmDataFieldSetAddMode\""
---

<p><b>XmDataFieldSetAddMode</b> – A DataField function that sets the state of Add mode &quot;XmDataFieldSetAddMode&quot; &quot;DataField functions&quot; &quot;XmDataFieldSetAddMode&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
void XmDataFieldSetAddMode(
Widget widget,
Boolean state);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDataFieldSetAddMode</b> controls whether or not the DataField widget is in Add mode. When the widget is in Add mode, the insert cursor can be moved without disturbing the primary selection.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DataField widget ID</dd> 
<dt><i>state</i></dt> 
<dd>Specifies whether or not the widget is in Add mode. A value of True turns on Add mode; a value of False turns off Add mode.</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p>

---
title: "xmdatafieldgetstring(3)"
name: "xmdatafieldgetstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdatafieldgetstring/"
description: "XmDataFieldGetString – A DataField function that accesses the string value \"XmDataFieldGetString\" \"DataField functions\" \"XmDataFieldGetString\""
---

<p><b>XmDataFieldGetString</b> – A DataField function that accesses the string value &quot;XmDataFieldGetString&quot; &quot;DataField functions&quot; &quot;XmDataFieldGetString&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
char * XmDataFieldGetString(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDataFieldGetString</b> accesses the string value of the DataField widget. The application is responsible for freeing the storage associated with the string by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DataField widget ID</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns a character pointer to the string value of the DataField widget. This returned value is a copy of the value of the <b>XmNvalue</b> resource. Returns an empty string if the length of the DataField widget's string is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3) and <b><a href="/docs/linux/man/3-xmdatafieldgetstringwcs/">XmDataFieldGetStringWcs</a></b>(3).</p>

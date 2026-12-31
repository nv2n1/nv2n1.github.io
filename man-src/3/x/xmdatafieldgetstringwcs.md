---
title: "xmdatafieldgetstringwcs(3)"
name: "xmdatafieldgetstringwcs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdatafieldgetstringwcs/"
description: "XmDataFieldGetStringWcs – A DataField function that retrieves a copy of the wide character string value of a DataField widget \"XmDataFieldGetStringWcs\" \"DataField functions\" \"XmDataFieldGetStringWcs\""
---

<p><b>XmDataFieldGetStringWcs</b> – A DataField function that retrieves a copy of the wide character string value of a DataField widget &quot;XmDataFieldGetStringWcs&quot; &quot;DataField functions&quot; &quot;XmDataFieldGetStringWcs&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
wchar_t * XmDataFieldGetStringWcs(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDataFieldGetStringWcs</b> retrieves a copy of the wide character string value of the DataField widget. The application is responsible for freeing the storage associated with the string by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DataField widget ID</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the wide character string value of the DataField widget. The function returns an empty string if the length of the DataField widget's string is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3) and <b><a href="/docs/linux/man/3-xmdatafieldgetstring/">XmDataFieldGetString</a></b>(3).</p>

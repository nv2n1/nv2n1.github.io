---
title: "xmdatafieldgetselection(3)"
name: "xmdatafieldgetselection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdatafieldgetselection/"
description: "XmDataFieldGetSelection – A DataField function that retrieves the value of the primary selection \"XmDataFieldGetSelection\" \"DataField functions\" \"XmDataFieldGetSelection\""
---

<p><b>XmDataFieldGetSelection</b> – A DataField function that retrieves the value of the primary selection &quot;XmDataFieldGetSelection&quot; &quot;DataField functions&quot; &quot;XmDataFieldGetSelection&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
char * XmDataFieldGetSelection(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDataFieldGetSelection</b> retrieves the value of the primary selection. It returns a NULL pointer if no text is selected in the widget. The application is responsible for freeing the storage associated with the string by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DataField widget ID</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns a character pointer to the string that is associated with the primary selection.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3) and <b>XmDataFieldGetSelectionWcs</b>(3).</p>

---
title: "xmrendertablecvttoprop(3)"
name: "xmrendertablecvttoprop"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmrendertablecvttoprop/"
description: "XmRenderTableCvtToProp – A render table function that converts a render table to a string representation \"XmRenderTableCvtToProp\" \"render table functions\" \"XmRenderTableCvtToProp\""
---

<p><b>XmRenderTableCvtToProp</b> – A render table function that converts a render table to a string representation &quot;XmRenderTableCvtToProp&quot; &quot;render table functions&quot; &quot;XmRenderTableCvtToProp&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
unsigned int XmRenderTableCvtToProp(
Widget widget,
XmRenderTable table,
char **prop_return);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRenderTableCvtToProp</b> converts a render table to a string of characters representing the render table. This routine is typically used by the source of a data transfer operation to produce a representation for transferring a render table to a destination.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget that is the source of the render table</dd> 
<dt><i>table</i></dt> 
<dd>Specifies a render table to be converted</dd> 
<dt><i>prop_return</i></dt> 
<dd>Specifies a pointer to a string that is created and returned by this function. The function allocates space to hold the returned string. The application is responsible for managing this allocated space. The application can recover this allocated space by calling <b>XtFree</b>.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the number of bytes in the string representation.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmrendertable/">XmRenderTable</a></b>(3) and <b><a href="/docs/linux/man/3-xmrendertablecvtfromprop/">XmRenderTableCvtFromProp</a></b>(3).</p>

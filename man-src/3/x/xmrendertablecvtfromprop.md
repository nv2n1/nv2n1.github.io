---
title: "xmrendertablecvtfromprop(3)"
name: "xmrendertablecvtfromprop"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmrendertablecvtfromprop/"
description: "XmRenderTableCvtFromProp – A render table function that converts from a string representation to a render table \"XmRenderTableCvtFromProp\" \"render table functions\" \"XmRenderTableCvtFromProp\""
---

<p><b>XmRenderTableCvtFromProp</b> – A render table function that converts from a string representation to a render table &quot;XmRenderTableCvtFromProp&quot; &quot;render table functions&quot; &quot;XmRenderTableCvtFromProp&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmRenderTable XmRenderTableCvtFromProp(
Widget widget,
char *property,
unsigned int length);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRenderTableCvtFromProp</b> converts a string of characters representing a render table to a render table. This routine is typically used by the destination of a data transfer operation to produce a render table from a transferred representation.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget that is the destination for the render table</dd> 
<dt><i>property</i></dt> 
<dd>Specifies a string of characters representing a render table</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the number of bytes in <i>property</i></dd>
</dl> <h2>RETURN</h2>
<p>Returns a render table. The function allocates space to hold the returned render table. The application is responsible for managing this allocated space. The application can recover this allocated space by calling <b>XmRenderTableFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmrendertable/">XmRenderTable</a></b>(3), <b><a href="/docs/linux/man/3-xmrendertablecvttoprop/">XmRenderTableCvtToProp</a></b>(3), and <b><a href="/docs/linux/man/3-xmrendertablefree/">XmRenderTableFree</a></b>(3).</p>

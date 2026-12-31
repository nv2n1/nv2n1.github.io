---
title: "xmrendertablecopy(3)"
name: "xmrendertablecopy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmrendertablecopy/"
description: "XmRenderTableCopy – A render table function that copies renditions \"XmRenderTableCopy\""
---

<p><b>XmRenderTableCopy</b> – A render table function that copies renditions &quot;XmRenderTableCopy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmRenderTable XmRenderTableCopy(
XmRenderTable table,
XmStringTag *tags,
int tag_count);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRenderTableCopy</b> creates a new render table which will contain the renditions of the <i>table</i> whose tags match those in <i>tags</i>.</p>
<dl> 
<dt><i>table</i></dt> 
<dd>Specifies the table containing the renditions to be copied.</dd> 
<dt><i>tags</i></dt> 
<dd>Specifies an array of tags, whose corresponding renditions are to be copied. NULL indicates that the complete table should be copied.</dd> 
<dt><i>tag_count</i></dt> 
<dd>Specifies the number of tags in <i>tags</i>.</dd>
</dl> <h2>RETURN</h2>
<p>Returns NULL if <i>table</i> is NULL. Otherwise, this function returns the new render table. This function allocates space to hold the new render table. The application is responsible for managing this allocated space. The application can recover this allocated space by calling <b>XmRenderTableFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmrendition/">XmRendition</a></b>(3) and <b><a href="/docs/linux/man/3-xmrendertablefree/">XmRenderTableFree</a></b>(3).</p>

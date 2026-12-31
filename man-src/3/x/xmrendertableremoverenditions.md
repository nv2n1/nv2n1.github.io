---
title: "xmrendertableremoverenditions(3)"
name: "xmrendertableremoverenditions"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmrendertableremoverenditions/"
description: "XmRenderTableRemoveRenditions – A convenience function that removes renditions \"XmRenderTableRemoveRenditions\""
---

<p><b>XmRenderTableRemoveRenditions</b> – A convenience function that removes renditions &quot;XmRenderTableRemoveRenditions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmRenderTable XmRenderTableRemoveRenditions(
XmRenderTable oldtable,
XmStringTag *tags,
int tag_count);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRenderTableRemoveRenditions</b> removes from <i>oldtable</i> the renditions whose tags match the tags specified in <i>tags</i>, then places the remaining renditions in a newly created render table.</p>
<dl> 
<dt><i>oldtable</i></dt> 
<dd>Specifies the render table from which renditions are to be removed. This function deallocates the original render table and the matching renditions after extracting the required information.</dd> 
<dt><i>tags</i></dt> 
<dd>Specifies an array of tags, whose corresponding renditions are to be removed from <i>oldtable</i>.</dd> 
<dt><i>tag_count</i></dt> 
<dd>Specifies the number of tags in <i>tags</i>.</dd>
</dl> <h2>RETURN</h2>
<p>If <i>oldtable</i> or <i>tags</i> is NULL, or <i>tag_count</i> is 0 (zero), or no renditions are removed from <i>oldtable</i>, this function returns <i>oldtable</i>. Otherwise, it returns a newly allocated <b>XmRenderTable</b>. The application is responsible for managing this allocated render table. The application can recover this allocated space by calling <b>XmRenderTableFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmrendition/">XmRendition</a></b>(3) and <b><a href="/docs/linux/man/3-xmrendertablefree/">XmRenderTableFree</a></b>(3).</p>

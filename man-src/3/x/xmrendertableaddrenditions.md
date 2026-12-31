---
title: "xmrendertableaddrenditions(3)"
name: "xmrendertableaddrenditions"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmrendertableaddrenditions/"
description: "XmRenderTableAddRenditions – Creates a new render table \"XmRenderTableAddRenditions\""
---

<p><b>XmRenderTableAddRenditions</b> – Creates a new render table &quot;XmRenderTableAddRenditions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmRenderTable XmRenderTableAddRenditions(
XmRenderTable oldtable,
XmRendition *renditions,
Cardinal rendition_count,
XmMergeMode merge_mode);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRenderTableAddRenditions</b> is a function to create a new render table that includes the renditions listed in <i>oldtable</i>, if there is one. This function also copies specified renditions (<i>renditions</i>) to the new render table. The first <i>rendition_count</i> renditions of the <i>renditions</i> array are added to the new table. If a rendition is tagged with a tag that matches a tag already in <i>oldtable</i>, then the existing rendition using that tag is either modified or freed and replaced with the new rendition, depending on the value of <i>merge_mode</i>. If <i>oldtable</i> is NULL, <b>XmRenderTableAddRenditions</b> creates a new render table containing only the specified renditions.</p>
<p>This function deallocates the original render table after extracting the required information. It is the responsibility of the caller to free the renditions of the <i>renditions</i> array by calling the <b>XmRenditionFree</b> function.</p>
<dl> 
<dt><i>oldtable</i></dt> 
<dd>Specifies the render table to be added to.</dd> 
<dt><i>renditions</i></dt> 
<dd>Specifies an array of renditions to be added.</dd> 
<dt><i>rendition_count</i></dt> 
<dd>Specifies the number of renditions from <i>renditions</i> to be added.</dd> 
<dt><i>merge_mode</i></dt> 
<dd>Specifies what to do if the <b>XmNtag</b> of a rendition matches that of one that already exists in <i>oldtable</i>. The possible values are as follows:</dd>
</dl> <dl> 
<dt><b>XmMERGE_REPLACE</b></dt> 
<dd>Completely replaces the old rendition with the new one.</dd> 
<dt><b>XmMERGE_OLD</b></dt> 
<dd>Replaces any unspecified values of the old rendition with the corresponding values from the new rendition.</dd> 
<dt><b>XmMERGE_NEW</b></dt> 
<dd>Replaces the old rendition with the new rendition, replacing any unspecified values of the new rendition with the corresponding values from the old rendition.</dd> 
<dt><b>XmSKIP</b></dt> 
<dd>Skips over the new rendition, leaving the old rendition intact.</dd>
</dl> <h2>RETURN</h2>
<p>If <i>renditions</i> is NULL or <i>rendition_count</i> is 0 (zero), this function returns <i>oldtable</i>. Otherwise, the function returns a new <b>XmRenderTable</b>. The function allocates space to hold this new render table. The application is responsible for managing this allocated space. The application can recover the allocated space by calling <b>XmRenderTableFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmrendition/">XmRendition</a></b>(3) and <b><a href="/docs/linux/man/3-xmrendertablefree/">XmRenderTableFree</a></b>(3).</p>

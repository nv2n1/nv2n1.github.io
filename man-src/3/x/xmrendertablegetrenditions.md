---
title: "xmrendertablegetrenditions(3)"
name: "xmrendertablegetrenditions"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmrendertablegetrenditions/"
description: "XmRenderTableGetRenditions – A convenience function that matches rendition tags \"XmRenderTableGetRenditions\""
---

<p><b>XmRenderTableGetRenditions</b> – A convenience function that matches rendition tags &quot;XmRenderTableGetRenditions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmRendition *XmRenderTableGetRenditions(
XmRenderTable table,
XmStringTag *tags,
Cardinal tag_count);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRenderTableGetRenditions</b> searches <i>table</i> and returns an array of copies of the renditions whose <b>XmNtag</b> resources match a tag in <i>tags</i>. If no renditions match, then NULL is returned. The size of the returned array is <i>tag_count</i>. The <b>XmNtag</b> resource of each rendition will match the corresponding tag in <i>tags</i>. If no match is found for a particular tag, the corresponding slot in the return value will be NULL.</p>
<p>It is the responsibility of the caller to call the <b>XmRenditionFree</b> function to free the new renditions, and the <b>XtFree</b> function to free the array.</p>
<dl> 
<dt><i>table</i></dt> 
<dd>Specifies the table containing renditions to be searched.</dd> 
<dt><i>tags</i></dt> 
<dd>Specifies the tags to search for.</dd> 
<dt><i>tag_count</i></dt> 
<dd>Specifies the number of tags in <i>tags</i>.</dd>
</dl> <h2>RETURN</h2>
<p>Returns NULL if there is no match; otherwise, this function returns an array of new <b>XmRendition</b>s.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmrendertablegetrendition/">XmRenderTableGetRendition</a></b>(3), <b><a href="/docs/linux/man/3-xmrendertablegettags/">XmRenderTableGetTags</a></b>(3), and <b><a href="/docs/linux/man/3-xmrendition/">XmRendition</a></b>(3).</p>

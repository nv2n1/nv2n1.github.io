---
title: "xmrendertablegetrendition(3)"
name: "xmrendertablegetrendition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmrendertablegetrendition/"
description: "XmRenderTableGetRendition – A convenience function that matches a rendition tag \"XmRenderTableGetRendition\""
---

<p><b>XmRenderTableGetRendition</b> – A convenience function that matches a rendition tag &quot;XmRenderTableGetRendition&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmRendition XmRenderTableGetRendition(
XmRenderTable table,
XmStringTag tag);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRenderTableGetRendition</b> searches <i>table</i> and returns a copy of the rendition whose <b>XmNtag</b> resource matches <i>tag</i>. If no rendition matches, then NULL is returned. This function is to be used for just one rendition match.</p>
<p>It is the responsibility of the caller to free the returned rendition with the <b>XmRenditionFree</b> function.</p>
<dl> 
<dt><i>table</i></dt> 
<dd>Specifies the table containing renditions to be searched.</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies the tag to search for.</dd>
</dl> <h2>RETURN</h2>
<p>Returns NULL if there is no match; otherwise, this function returns a new <b>XmRendition</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmrendertablegetrenditions/">XmRenderTableGetRenditions</a></b>(3), <b><a href="/docs/linux/man/3-xmrendertablegettags/">XmRenderTableGetTags</a></b>(3), and <b><a href="/docs/linux/man/3-xmrendition/">XmRendition</a></b>(3).</p>

---
title: "xmstringputrendition(3)"
name: "xmstringputrendition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringputrendition/"
description: "XmStringPutRendition – A convenience function that places renditions around strings \"XmStringPutRendition\""
---

<p><b>XmStringPutRendition</b> – A convenience function that places renditions around strings &quot;XmStringPutRendition&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringPutRendition(
XmString string,
XmStringTag rendition);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringPutRendition</b> places matching <b>Xm_STRING_COMPONENT_RENDITION_BEGIN</b> and <b>XmSTRING_COMPONENT_RENDITION_END</b> components containing <i>rendition</i> around <i>string</i>. The original string is preserved.</p>
<dl> 
<dt><i>string</i></dt> 
<dd>Specifies the compound string to which begin and end rendition components should be added.</dd> 
<dt><i>rendition</i></dt> 
<dd>Specifies the rendition tag to be used in an <b>XmSTRING_COMPONENT_RENDITION_BEGIN</b> component which will begin the returned string and in an <b>XmSTRING_COMPONENT_RENDITION_END</b> component which will end it.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a new compound string. The function allocates space to hold this returned compound string. When the application no longer needs the returned compound string, the application should call <b>XmStringFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3).</p>

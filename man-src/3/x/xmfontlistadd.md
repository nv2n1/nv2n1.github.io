---
title: "xmfontlistadd(3)"
name: "xmfontlistadd"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistadd/"
description: "XmFontListAdd – A font list function that creates a new font list \"XmFontListAdd\" \"font list functions\" \"XmFontListAdd\""
---

<p><b>XmFontListAdd</b> – A font list function that creates a new font list &quot;XmFontListAdd&quot; &quot;font list functions&quot; &quot;XmFontListAdd&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmFontList XmFontListAdd(
XmFontList oldlist,
XFontStruct *font,
XmStringCharSet charset);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListAdd</b> creates a new font list consisting of the contents of <i>oldlist</i> and the new font list element being added. This function deallocates <i>oldlist</i> after extracting the required information; therefore, do not reference <i>oldlist</i> thereafter.</p>
<p><b>NOTE:</b> This function is obsolete and exists for compatibility with previous releases. It has been replaced by <b>XmFontListAppendEntry</b>.</p>
<dl> 
<dt><i>oldlist</i></dt> 
<dd>Specifies a pointer to the font list to which an entry will be added.</dd> 
<dt><i>font</i></dt> 
<dd>Specifies a pointer to a font structure for which the new font list is generated. This is the structure returned by the XLib <b>XLoadQueryFont</b> function.</dd> 
<dt><i>charset</i></dt> 
<dd>Specifies the character set identifier for the font. This can be <b>XmSTRING_DEFAULT_CHARSET</b>, but this value does not comply with the AES, and it may be removed in future versions of Motif. If the value is <b>XmSTRING_DEFAULT_CHARSET</b>, the routine derives the character set from the current language environment.</dd>
</dl> <h2>RETURN</h2>
<p>Returns NULL if <i>oldlist</i> is NULL; returns <i>oldlist</i> if <i>font</i> or <i>charset</i> is NULL; otherwise, returns a new font list.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3) and <b><a href="/docs/linux/man/3-xmfontlistappendentry/">XmFontListAppendEntry</a></b>(3).</p>

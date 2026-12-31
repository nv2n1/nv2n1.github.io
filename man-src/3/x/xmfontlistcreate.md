---
title: "xmfontlistcreate(3)"
name: "xmfontlistcreate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistcreate/"
description: "XmFontListCreate – A font list function that creates a font list \"XmFontListCreate\" \"font list functions\" \"XmFontListCreate\""
---

<p><b>XmFontListCreate</b> – A font list function that creates a font list &quot;XmFontListCreate&quot; &quot;font list functions&quot; &quot;XmFontListCreate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmFontList XmFontListCreate(
XFontStruct * font,
XmStringCharSet charset);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListCreate</b> creates a new font list with a single element specified by the provided font and character set. It also allocates the space for the font list.</p>
<p><b>NOTE:</b> This function is obsolete and exists for compatibility with previous releases. It is replaced by <b>XmFontListAppendEntry</b>.</p>
<dl> 
<dt><i>font</i></dt> 
<dd>Specifies a pointer to a font structure for which the new font list is generated. This is the structure returned by the XLib <b>XLoadQueryFont</b> function.</dd> 
<dt><i>charset</i></dt> 
<dd>Specifies the character set identifier for the font. This can be <b>XmSTRING_DEFAULT_CHARSET</b>, but this value does not comply with the AES, and it may be removed in future versions of Motif. If the value is <b>XmSTRING_DEFAULT_CHARSET</b>, the routine derives the character set from the current language environment.</dd>
</dl> <h2>RETURN</h2>
<p>Returns NULL if <i>font</i> or <i>charset</i> is NULL; otherwise, returns a new font list.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3) and <b><a href="/docs/linux/man/3-xmfontlistappendentry/">XmFontListAppendEntry</a></b>(3).</p>

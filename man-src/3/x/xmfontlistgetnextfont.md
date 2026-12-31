---
title: "xmfontlistgetnextfont(3)"
name: "xmfontlistgetnextfont"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistgetnextfont/"
description: "XmFontListGetNextFont – A font list function that allows applications to access the fonts and character sets in a font list \"XmFontListGetNextFont\" \"font list functions\" \"XmFontListGetNextFont\""
---

<p><b>XmFontListGetNextFont</b> – A font list function that allows applications to access the fonts and character sets in a font list &quot;XmFontListGetNextFont&quot; &quot;font list functions&quot; &quot;XmFontListGetNextFont&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmFontListGetNextFont(
XmFontContext context,
XmStringCharSet *charset,
XFontStruct **font);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListGetNextFont</b> accesses the character set and font for the next entry of the font list. The application first uses the <b>XmFontListInitFontContext</b> routine to create a font list context. The application then calls <b>XmFontListGetNextFont</b> repeatedly with the same context. Each succeeding call accesses the next element of the font list. When finished, the application calls <b>XmFontListFreeFontContext</b> to free the allocated font list context.</p>
<p>This routine allocates memory for the character set string that must be freed by the application. The function allocates memory for <i>charset</i>. The application is responsible for managing the allocated memory. The application can recover the allocated memory by calling <b>XtFree</b>.</p>
<p>This function is obsolete and exists for compatibility with previous releases. It is replaced by <b>XmFontListNextEntry</b>. If <b>XmFontListGetNextFont</b> is passed a context that contains a font set entry, it will return the first font of the font set. The next call to the function will move to the next entry in the font list.</p>
<dl> 
<dt><i>context</i></dt> 
<dd>Specifies the font list context</dd> 
<dt><i>charset</i></dt> 
<dd>Specifies a pointer to a character set string; the routine returns the character set for the current font list element</dd> 
<dt><i>font</i></dt> 
<dd>Specifies a pointer to a pointer to a font structure; the routine returns the font for the current font list element</dd>
</dl> <h2>RETURN</h2>
<p>Returns True if the returned values are valid; otherwise, returns False.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3) and <b><a href="/docs/linux/man/3-xmfontlistnextentry/">XmFontListNextEntry</a></b>(3).</p>

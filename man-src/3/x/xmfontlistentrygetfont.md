---
title: "xmfontlistentrygetfont(3)"
name: "xmfontlistentrygetfont"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistentrygetfont/"
description: "XmFontListEntryGetFont – A font list function that retrieves font information from a font list entry \"XmFontListEntryGetFont\" \"font list functions\" \"XmFontListEntryGetFont\""
---

<p><b>XmFontListEntryGetFont</b> – A font list function that retrieves font information from a font list entry &quot;XmFontListEntryGetFont&quot; &quot;font list functions&quot; &quot;XmFontListEntryGetFont&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XtPointer XmFontListEntryGetFont(
XmFontListEntry entry,
XmFontType *type_return);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListEntryGetFont</b> retrieves font information for a specified font list entry. If the font list entry contains a font, <i>type_return</i> returns <b>XmFONT_IS_FONT</b> and the function returns a pointer to an <b>XFontStruct</b>. If the font list entry contains a font set, <i>type_return</i> returns <b>XmFONT_IS_FONTSET</b> and the function returns the <b>XFontSet</b>.</p>
<dl> 
<dt><i>entry</i></dt> 
<dd>Specifies the font list entry.</dd> 
<dt><i>type_return</i></dt> 
<dd>Specifies a pointer to the type of the font element for the current entry. Valid values are <b>XmFONT_IS_FONT</b> and <b>XmFONT_IS_FONTSET</b>.</dd>
</dl>
<p>The returned <b>XFontSet</b> or <b>XFontStruct</b> is not a copy of the toolkit data and must not be freed.</p> <h2>RETURN</h2>
<p>Returns an <b>XFontSet</b> or a pointer to an <b>XFontStruct</b> structure.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrycreate/">XmFontListEntryCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrygettag/">XmFontListEntryGetTag</a></b>(3) <b><a href="/docs/linux/man/3-xmfontlistentryload/">XmFontListEntryLoad</a></b>(3), and <b><a href="/docs/linux/man/3-xmfontlistnextentry/">XmFontListNextEntry</a></b>(3).</p>

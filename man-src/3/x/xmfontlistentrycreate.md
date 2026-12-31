---
title: "xmfontlistentrycreate(3)"
name: "xmfontlistentrycreate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistentrycreate/"
description: "XmFontListEntryCreate – A font list function that creates a font list entry \"XmFontListEntryCreate\" \"font list functions\" \"XmFontListEntryCreate\""
---

<p><b>XmFontListEntryCreate</b> – A font list function that creates a font list entry &quot;XmFontListEntryCreate&quot; &quot;font list functions&quot; &quot;XmFontListEntryCreate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmFontListEntry XmFontListEntryCreate(
char *tag,
XmFontType type,
XtPointer font);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListEntryCreate</b> creates a font list entry that contains either a font or font set and is identified by a tag.</p>
<dl> 
<dt><i>tag</i></dt> 
<dd>Specifies a NULL terminated string for the tag of the font list entry. The tag may be specified as <b>XmFONTLIST_DEFAULT_TAG</b>, which is used to identify the default font list element in a font list.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies whether the <i>font</i> argument is a font structure or a font set. Valid values are <b>XmFONT_IS_FONT</b> and <b>XmFONT_IS_FONTSET</b>.</dd> 
<dt><i>font</i></dt> 
<dd>Specifies either an <b>XFontSet</b> returned by <b>XCreateFontSet</b> or a pointer to an <b>XFontStruct</b> returned by <b>XLoadQueryFont</b>.</dd>
</dl>
<p>The toolkit does not copy the X Font structure specified by the <i>font</i> argument. Therefore, an application programmer must not free <b>XFontStruct</b> or <b>XFontSet</b> until all font lists and/or font entries that reference it have been freed.</p> <h2>RETURN</h2>
<p>Returns a font list entry. The function allocates space to hold the returned font list entry. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmFontListEntryFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistappendentry/">XmFontListAppendEntry</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentryfree/">XmFontListEntryFree</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrygetfont/">XmFontListEntryGetFont</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrygettag/">XmFontListEntryGetTag</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentryload/">XmFontListEntryLoad</a></b>(3), and <b><a href="/docs/linux/man/3-xmfontlistremoveentry/">XmFontListRemoveEntry</a></b>(3).</p>

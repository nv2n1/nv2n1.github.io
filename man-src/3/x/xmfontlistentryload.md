---
title: "xmfontlistentryload(3)"
name: "xmfontlistentryload"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistentryload/"
description: "XmFontListEntryLoad – A font list function that loads a font or creates a font set and creates an accompanying font list entry \"XmFontListEntryLoad\" \"font list functions\" \"XmFontListEntryLoad\""
---

<p><b>XmFontListEntryLoad</b> – A font list function that loads a font or creates a font set and creates an accompanying font list entry &quot;XmFontListEntryLoad&quot; &quot;font list functions&quot; &quot;XmFontListEntryLoad&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmFontListEntry XmFontListEntryLoad(
Display *display,
char *font_name,
XmFontType type,
char *tag);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListEntryLoad</b> loads a font or creates a font set based on the value of the <i>type</i> argument. It creates and returns a font list entry that contains the font or font set and the specified tag.</p>
<p>If the value of <i>type</i> is <b>XmFONT_IS_FONT</b>, the function uses the <b>XtCvtStringToFontStruct</b> routine to convert the value of <i>font_name</i> to a font struct. If the value of <i>type</i> is <b>XmFONT_IS_FONTSET</b>, the function uses the <b>XtCvtStringToFontSet</b> converter to create a font set in the current locale. <b>XmFontListEntryLoad</b> creates a font list entry that contains the font or font set derived from the converter. For more information about <b>XtCvtStringToFontStruct</b> and <b>XtCvtStringToFontSet</b>, see <i>X Toolkit Intrinsics—C Language</i> <i>Interface.</i></p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the display where the font list will be used.</dd> 
<dt><i>font_name</i></dt> 
<dd>Specifies an X Logical Font Description (XLFD) string, which is interpreted either as a font name or as a base font name list. A base font name list is a comma-separated and NULL-terminated string.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies whether the <i>font_name</i> argument refers to a font name or to a base font name list. Valid values are <b>XmFONT_IS_FONT</b> and <b>XmFONT_IS_FONTSET</b>.</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies the tag of the font list entry to be created. The tag may be specified as <b>XmFONTLIST_DEFAULT_TAG</b>, which is used to identify the default font list element in a font list when specified as part of a resource.</dd>
</dl> <h2>RETURN</h2>
<p>If the specified font is not found, or if the specified font set cannot be created, then either an implementation-defined font will be opened or a font set will be created, and a warning message will be generated. If no suitable font can be found or a font set cannot be created, then another message will be generated and the function will return NULL; otherwise the function returns a font list entry. If the function returns a font list entry, the function allocates space to hold the font list entry. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmFontListEntryFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistappendentry/">XmFontListAppendEntry</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrycreate/">XmFontListEntryCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentryfree/">XmFontListEntryFree</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrygetfont/">XmFontListEntryGetFont</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrygettag/">XmFontListEntryGetTag</a></b>(3), and <b><a href="/docs/linux/man/3-xmfontlistremoveentry/">XmFontListRemoveEntry</a></b>(3).</p>

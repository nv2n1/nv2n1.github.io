---
title: "xmfontlistentrygettag(3)"
name: "xmfontlistentrygettag"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistentrygettag/"
description: "XmFontListEntryGetTag – A font list function that retrieves the tag of a font list entry \"XmFontListEntryGetTag\" \"font list functions\" \"XmFontListEntryGetTag\""
---

<p><b>XmFontListEntryGetTag</b> – A font list function that retrieves the tag of a font list entry &quot;XmFontListEntryGetTag&quot; &quot;font list functions&quot; &quot;XmFontListEntryGetTag&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
char* XmFontListEntryGetTag(
XmFontListEntry entry);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListEntryGetTag</b> retrieves a copy of the tag of the specified font list entry. This routine allocates memory for the tag string that must be freed by the application.</p>
<dl> 
<dt><i>entry</i></dt> 
<dd>Specifies the font list entry</dd>
</dl> <h2>RETURN</h2>
<p>Returns the tag for the font list entry. The function allocates space to hold the returned tag. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XtFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrycreate/">XmFontListEntryCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrygetfont/">XmFontListEntryGetFont</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentryload/">XmFontListEntryLoad</a></b>(3), and <b><a href="/docs/linux/man/3-xmfontlistnextentry/">XmFontListNextEntry</a></b>(3).</p>

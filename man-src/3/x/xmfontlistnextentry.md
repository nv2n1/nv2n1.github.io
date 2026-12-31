---
title: "xmfontlistnextentry(3)"
name: "xmfontlistnextentry"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistnextentry/"
description: "XmFontListNextEntry – A font list function that returns the next entry in a font list \"XmFontListNextEntry\" \"font list functions\" \"XmFontListNextEntry\""
---

<p><b>XmFontListNextEntry</b> – A font list function that returns the next entry in a font list &quot;XmFontListNextEntry&quot; &quot;font list functions&quot; &quot;XmFontListNextEntry&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmFontListEntry XmFontListNextEntry(
XmFontContext context);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListNextEntry</b> returns the next entry in the font list. The application uses the <b>XmFontListInitFontContext</b> routine to create a font list context. The first call to <b>XmFontListNextEntry</b> sets the context to the first entry in the font list. The application then calls <b>XmFontListNextEntry</b> repeatedly with the same context. Each succeeding call accesses the next entry of the font list. When finished, the application calls <b>XmFontListFreeFontContext</b> to free the allocated font list context.</p>
<dl> 
<dt><i>context</i></dt> 
<dd>Specifies the font list context</dd>
</dl> <h2>RETURN</h2>
<p>Returns NULL if the context does not refer to a valid entry or if it is at the end of the font list; otherwise, it returns a font list entry. If the function does return a font list entry, the font list entry is not a copy. Therefore, the application should not free the returned font list entry.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentryfree/">XmFontListEntryFree</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrygetfont/">XmFontListEntryGetFont</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrygettag/">XmFontListEntryGetTag</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistfreefontcontext/">XmFontListFreeFontContext</a></b>(3), and <b><a href="/docs/linux/man/3-xmfontlistinitfontcontext/">XmFontListInitFontContext</a></b>(3).</p>

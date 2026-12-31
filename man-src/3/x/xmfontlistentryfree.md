---
title: "xmfontlistentryfree(3)"
name: "xmfontlistentryfree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistentryfree/"
description: "XmFontListEntryFree – A font list function that recovers memory used by a font list entry \"XmFontListEntryFree\" \"font list functions\" \"XmFontListEntryFree\""
---

<p><b>XmFontListEntryFree</b> – A font list function that recovers memory used by a font list entry &quot;XmFontListEntryFree&quot; &quot;font list functions&quot; &quot;XmFontListEntryFree&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmFontListEntryFree(
XmFontListEntry *entry);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListEntryFree</b> recovers memory used by a font list entry. This routine does not free the <b>XFontSet</b> or <b>XFontStruct</b> associated with the font list entry.</p>
<dl> 
<dt><i>entry</i></dt> 
<dd>Specifies a pointer to the font list entry to be freed. In addition, it may be necessary to take the address of the font list entry (via the <b>&amp;</b> operator) before passing it to this function.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistappendentry/">XmFontListAppendEntry</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrycreate/">XmFontListEntryCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentryload/">XmFontListEntryLoad</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistnextentry/">XmFontListNextEntry</a></b>(3), and <b><a href="/docs/linux/man/3-xmfontlistremoveentry/">XmFontListRemoveEntry</a></b>(3).</p>

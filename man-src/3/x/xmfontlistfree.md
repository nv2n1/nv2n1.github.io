---
title: "xmfontlistfree(3)"
name: "xmfontlistfree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistfree/"
description: "XmFontListFree – A font list function that recovers memory used by a font list \"XmFontListFree\" \"font list functions\" \"XmFontListFree\""
---

<p><b>XmFontListFree</b> – A font list function that recovers memory used by a font list &quot;XmFontListFree&quot; &quot;font list functions&quot; &quot;XmFontListFree&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmFontListFree(
XmFontList list);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListFree</b> recovers memory used by a font list. This routine does not free the <b>XFontSet</b> or <b>XFontStruct</b> associated with the specified font list.</p>
<dl> 
<dt><i>list</i></dt> 
<dd>Specifies the font list to be freed</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistappendentry/">XmFontListAppendEntry</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistcopy/">XmFontListCopy</a></b>(3), and <b><a href="/docs/linux/man/3-xmfontlistremoveentry/">XmFontListRemoveEntry</a></b>(3).</p>

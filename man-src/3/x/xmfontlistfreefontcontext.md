---
title: "xmfontlistfreefontcontext(3)"
name: "xmfontlistfreefontcontext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistfreefontcontext/"
description: "XmFontListFreeFontContext – A font list function that instructs the toolkit that the font list context is no longer needed \"XmFontListFreeFontContext\" \"font list functions\" \"XmFontListFreeFontContext\""
---

<p><b>XmFontListFreeFontContext</b> – A font list function that instructs the toolkit that the font list context is no longer needed &quot;XmFontListFreeFontContext&quot; &quot;font list functions&quot; &quot;XmFontListFreeFontContext&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmFontListFreeFontContext(
XmFontContext context);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListFreeFontContext</b> instructs the toolkit that the context is no longer needed and will not be used without reinitialization.</p>
<dl> 
<dt><i>context</i></dt> 
<dd>Specifies the font list context structure that was allocated by the <b>XmFontListInitFontContext</b> function</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlistinitfontcontext/">XmFontListInitFontContext</a></b>(3) and <b><a href="/docs/linux/man/3-xmfontlistnextentry/">XmFontListNextEntry</a></b>(3).</p>

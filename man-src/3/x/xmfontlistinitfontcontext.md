---
title: "xmfontlistinitfontcontext(3)"
name: "xmfontlistinitfontcontext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistinitfontcontext/"
description: "XmFontListInitFontContext – A font list function that allows applications to access the entries in a font list \"XmFontListInitFontContext\" \"font list functions\" \"XmFontListInitFontContext\""
---

<p><b>XmFontListInitFontContext</b> – A font list function that allows applications to access the entries in a font list &quot;XmFontListInitFontContext&quot; &quot;font list functions&quot; &quot;XmFontListInitFontContext&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmFontListInitFontContext(
XmFontContext *context,
XmFontList fontlist);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListInitFontContext</b> establishes a context to allow applications to access the contents of a font list. This context is used when reading the font list entry tag, font, or font set associated with each entry in the font list. A Boolean status is returned to indicate whether or not the font list is valid.</p>
<p>If an application deallocates the font list passed to <b>XmFontListInitFontContext</b> as the fontlist argument, the context established by this function is rendered no longer valid.</p>
<dl> 
<dt><i>context</i></dt> 
<dd>Specifies a pointer to the allocated context</dd> 
<dt><i>fontlist</i></dt> 
<dd>Specifies the font list</dd>
</dl> <h2>RETURN</h2>
<p>Returns True if the context was allocated; otherwise, returns False. If the function allocated a context, the application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmFontListFreeFontContext</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistfreefontcontext/">XmFontListFreeFontContext</a></b>(3), and <b><a href="/docs/linux/man/3-xmfontlistnextentry/">XmFontListNextEntry</a></b>(3).</p>

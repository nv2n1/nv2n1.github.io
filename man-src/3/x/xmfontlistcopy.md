---
title: "xmfontlistcopy(3)"
name: "xmfontlistcopy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistcopy/"
description: "XmFontListCopy – A font list function that copies a font list \"XmFontListCopy\" \"font list functions\" \"XmFontListCopy\""
---

<p><b>XmFontListCopy</b> – A font list function that copies a font list &quot;XmFontListCopy&quot; &quot;font list functions&quot; &quot;XmFontListCopy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmFontList XmFontListCopy(
XmFontList fontlist);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListCopy</b> creates a new font list consisting of the contents of the <i>fontlist</i> argument.</p>
<dl> 
<dt><i>fontlist</i></dt> 
<dd>Specifies a font list to be copied</dd>
</dl> <h2>RETURN</h2>
<p>Returns NULL if <i>fontlist</i> is NULL; otherwise, returns a new font list and allocates space to hold the font list. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmFontListFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3) and <b><a href="/docs/linux/man/3-xmfontlistfree/">XmFontListFree</a></b>(3).</p>

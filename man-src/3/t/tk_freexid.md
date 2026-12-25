---
title: "tk_freexid(3)"
name: "tk_freexid"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_freexid/"
description: "Tk_FreeXId – make X resource identifier available for reuse"
---

<p>Tk_FreeXId – make X resource identifier available for reuse</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_FreeXId(display, id)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Display <i>*display</i> (in)</dt> 
<dd>Display for which <i>id</i> was allocated.</dd> 
<dt>XID <i>id</i> (in)</dt> 
<dd>Identifier of X resource (window, font, pixmap, cursor, graphics context, or colormap) that is no longer in use.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The default allocator for resource identifiers provided by Xlib is very simple-minded and does not allow resource identifiers to be re-used. If a long-running application reaches the end of the resource id space, it will generate an X protocol error and crash. Tk replaces the default id allocator with its own allocator, which allows identifiers to be reused. In order for this to work, <b>Tk_FreeXId</b> must be called to tell the allocator about resources that have been freed. Tk automatically calls <b>Tk_FreeXId</b> whenever it frees a resource, so if you use procedures like <b>Tk_GetFont</b>, <b>Tk_GetGC</b>, and <b>Tk_GetPixmap</b> then you need not call <b>Tk_FreeXId</b>. However, if you allocate resources directly from Xlib, for example by calling <b>XCreatePixmap</b>, then you should call <b>Tk_FreeXId</b> when you call the corresponding Xlib free procedure, such as <b>XFreePixmap</b>. If you do not call <b>Tk_FreeXId</b> then the resource identifier will be lost, which could cause problems if the application runs long enough to lose all of the available identifiers.</p> <h2>KEYWORDS</h2>
<p>resource identifier</p>

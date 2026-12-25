---
title: "tk_idtowindow(3)"
name: "tk_idtowindow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_idtowindow/"
description: "Tk_IdToWindow – Find Tk's window information for an X window"
---

<p>Tk_IdToWindow – Find Tk's window information for an X window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_Window
Tk_IdToWindow(display, window)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Display <i>*display</i> (in)</dt> 
<dd>X display containing the window.</dd> 
<dt>Window <i>window</i> (in)</dt> 
<dd>X id for window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Given an X window identifier and the X display it corresponds to, this procedure returns the corresponding Tk_Window handle. If there is no Tk_Window corresponding to <i>window</i> then NULL is returned.</p> <h2>KEYWORDS</h2>
<p>X window id</p>

---
title: "tk_hwndtowindow(3)"
name: "tk_hwndtowindow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_hwndtowindow/"
description: "Tk_HWNDToWindow – Find Tk's window information for a Windows window"
---

<p>Tk_HWNDToWindow – Find Tk's window information for a Windows window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tkPlatDecls.h&gt;
Tk_Window
Tk_HWNDToWindow(hwnd)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>HWND <i>hwnd</i> (in)</dt> 
<dd>Windows handle for the window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Given a Windows HWND window identifier, this procedure returns the corresponding Tk_Window handle. If there is no Tk_Window corresponding to <i>hwnd</i> then NULL is returned.</p> <h2>KEYWORDS</h2>
<p>Windows window id</p>

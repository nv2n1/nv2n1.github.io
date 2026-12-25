---
title: "tk_attachhwnd(3)"
name: "tk_attachhwnd"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_attachhwnd/"
description: "Tk_GetHWND, Tk_AttachHWND – manage interactions between the Windows handle and an X window"
---

<p>Tk_GetHWND, Tk_AttachHWND – manage interactions between the Windows handle and an X window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tkPlatDecls.h&gt;
HWND
Tk_GetHWND(window)
Window
Tk_AttachHWND(tkwin, hwnd)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Window <i>window</i> (in)</dt> 
<dd>X token for window.</dd> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Tk window for window.</dd> 
<dt>HWND <i>hwnd</i> (in)</dt> 
<dd>Windows HWND for window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_GetHWND</b> returns the Windows HWND identifier for X Windows window given by <i>window</i>.</p>
<p><b>Tk_AttachHWND</b> binds the Windows HWND identifier to the specified Tk_Window given by <i>tkwin</i>. It returns an X Windows window that encapsulates the HWND.</p> <h2>KEYWORDS</h2>
<p>identifier, window</p>

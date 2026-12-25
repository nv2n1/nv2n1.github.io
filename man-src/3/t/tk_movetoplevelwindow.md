---
title: "tk_movetoplevelwindow(3)"
name: "tk_movetoplevelwindow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_movetoplevelwindow/"
description: "Tk_MoveToplevelWindow – Adjust the position of a top-level window"
---

<p>Tk_MoveToplevelWindow – Adjust the position of a top-level window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_MoveToplevelWindow(tkwin, x, y)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for top-level window to move.</dd> 
<dt>int <i>x</i> (in)</dt> 
<dd>New x-coordinate for the top-left pixel of <i>tkwin</i>'s border, or the top-left pixel of the decorative border supplied for <i>tkwin</i> by the window manager, if there is one.</dd> 
<dt>int <i>y</i> (in)</dt> 
<dd>New y-coordinate for the top-left pixel of <i>tkwin</i>'s border, or the top-left pixel of the decorative border supplied for <i>tkwin</i> by the window manager, if there is one.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>In general, a window should never set its own position; this should be done only by the geometry manger that is responsible for the window. For top-level windows the window manager is effectively the geometry manager; Tk provides interface code between the application and the window manager to convey the application's desires to the geometry manager. The desired size for a top-level window is conveyed using the usual <b>Tk_GeometryRequest</b> mechanism. The procedure <b>Tk_MoveToplevelWindow</b> may be used by an application to request a particular position for a top-level window; this procedure is similar in function to the <b>wm geometry</b> Tcl command except that negative offsets cannot be specified. It is invoked by widgets such as menus that want to appear at a particular place on the screen.</p>
<p>When <b>Tk_MoveToplevelWindow</b> is called it does not immediately pass on the new desired location to the window manager; it defers this action until all other outstanding work has been completed, using the <b>Tcl_DoWhenIdle</b> mechanism.</p> <h2>KEYWORDS</h2>
<p>position, top-level window, window manager</p>

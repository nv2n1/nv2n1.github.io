---
title: "tk_getnummainwindows(3)"
name: "tk_getnummainwindows"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getnummainwindows/"
description: "Tk_MainWindow, Tk_GetNumMainWindows – functions for querying main window information"
---

<p>Tk_MainWindow, Tk_GetNumMainWindows – functions for querying main window information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_Window
Tk_MainWindow(interp)
int
Tk_GetNumMainWindows()</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in/out)</dt> 
<dd>Interpreter associated with the application.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>A main window is a special kind of toplevel window used as the outermost window in an application.</p>
<p>If <i>interp</i> is associated with a Tk application then <b>Tk_MainWindow</b> returns the application's main window. If there is no Tk application associated with <i>interp</i> then <b>Tk_MainWindow</b> returns NULL and leaves an error message in interpreter <i>interp</i>'s result.</p>
<p><b>Tk_GetNumMainWindows</b> returns a count of the number of main windows currently open in the current thread.</p> <h2>KEYWORDS</h2>
<p>application, main window</p>

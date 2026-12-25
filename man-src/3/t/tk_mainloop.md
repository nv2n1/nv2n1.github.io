---
title: "tk_mainloop(3)"
name: "tk_mainloop"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_mainloop/"
description: "Tk_MainLoop – loop for events until all windows are deleted"
---

<p>Tk_MainLoop – loop for events until all windows are deleted</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_MainLoop()</code></pre><h2>DESCRIPTION</h2>
<p><b>Tk_MainLoop</b> is a procedure that loops repeatedly calling <b>Tcl_DoOneEvent</b>. It returns only when there are no applications left in this process (i.e. no main windows exist anymore). Most windowing applications will call <b>Tk_MainLoop</b> after initialization; the main execution of the application will consist entirely of callbacks invoked via <b>Tcl_DoOneEvent</b>.</p> <h2>KEYWORDS</h2>
<p>application, event, main loop</p>

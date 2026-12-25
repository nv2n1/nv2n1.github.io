---
title: "tk_main(3)"
name: "tk_main"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_main/"
description: "Tk_Main – main program for Tk-based applications"
---

<p>Tk_Main – main program for Tk-based applications</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_Main(argc, argv, appInitProc)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int <i>argc</i> (in)</dt> 
<dd>Number of elements in <i>argv</i>.</dd> 
<dt>char <i>*argv[]</i> (in)</dt> 
<dd>Array of strings containing command-line arguments. On Windows, when using -DUNICODE, the parameter type changes to wchar_t *.</dd> 
<dt>Tcl_AppInitProc <i>*appInitProc</i> (in)</dt> 
<dd>Address of an application-specific initialization procedure. The value for this argument is usually <b>Tcl_AppInit</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_Main</b> acts as the main program for most Tk-based applications. Starting with Tk 4.0 it is not called <b>main</b> anymore because it is part of the Tk library and having a function <b>main</b> in a library (particularly a shared library) causes problems on many systems. Having <b>main</b> in the Tk library would also make it hard to use Tk in C++ programs, since C++ programs must have special C++ <b>main</b> functions.</p>
<p>Normally each application contains a small <b>main</b> function that does nothing but invoke <b>Tk_Main</b>. <b>Tk_Main</b> then does all the work of creating and running a <b>wish</b>-like application.</p>
<p>When it is has finished its own initialization, but before it processes commands, <b>Tk_Main</b> calls the procedure given by the <i>appInitProc</i> argument. This procedure provides a “hook” for the application to perform its own initialization, such as defining application-specific commands. The procedure must have an interface that matches the type <b>Tcl_AppInitProc</b>:</p> <pre>typedef int <b>Tcl_AppInitProc</b>(
        Tcl_Interp *<i>interp</i>);</pre><p><i>AppInitProc</i> is almost always a pointer to <b>Tcl_AppInit</b>; for more details on this procedure, see the documentation for <b>Tcl_AppInit</b>.</p><p><b>Tk_Main</b> functions much the same as <b>Tcl_Main</b>. In particular, <b>Tk_Main</b> supports both an interactive mode and a startup script mode, with the file name and encoding of a startup script under the control of the <b>Tcl_SetStartupScript</b> and <b>Tcl_GetStartupScript</b> routines. However it calls <b>Tk_MainLoop</b> after processing any supplied script, and in interactive uses events registered with <b>Tcl_CreateFileHandler</b> to process user input.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_dooneevent/">Tcl_DoOneEvent</a>(3tk)</p> <h2>KEYWORDS</h2>
<p>application-specific initialization, command-line arguments, main program</p>

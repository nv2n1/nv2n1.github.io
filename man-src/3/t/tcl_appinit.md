---
title: "tcl_appinit(3)"
name: "tcl_appinit"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_appinit/"
description: "Tcl_AppInit – perform application-specific initialization"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_AppInit - perform application-specific initialization</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_AppInit(interp)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter for the application. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_AppInit</b> is a “hook” procedure that is invoked by the main programs for Tcl applications such as <b>tclsh</b> and <b>wish</b>. Its purpose is to allow new Tcl applications to be created without modifying the main programs provided as part of Tcl and Tk. To create a new application you write a new version of <b>Tcl_AppInit</b> to replace the default version provided by Tcl, then link your new <b>Tcl_AppInit</b> with the Tcl library.</p>
<p><b>Tcl_AppInit</b> is invoked by <b>Tcl_Main</b> and <b>Tk_Main</b> after their own initialization and before entering the main loop to process commands. Here are some examples of things that <b>Tcl_AppInit</b> might do:</p>
<dl> 
<dt>[1]</dt> 
<dd>Call initialization procedures for various packages used by the application. Each initialization procedure adds new commands to <i>interp</i> for its package and performs other package-specific initialization.</dd> 
<dt>[2]</dt> 
<dd>Process command-line arguments, which can be accessed from the Tcl variables <b>argv</b> and <b>argv0</b> in <i>interp</i>.</dd> 
<dt>[3]</dt> 
<dd>Invoke a startup script to initialize the application.</dd> 
<dt>[4]</dt> 
<dd>Use the routines <b>Tcl_SetStartupScript</b> and <b>Tcl_GetStartupScript</b> to set or query the file and encoding that the active <b>Tcl_Main</b> or <b>Tk_Main</b> routine will use as a startup script.</dd>
</dl>
<p><b>Tcl_AppInit</b> returns <b>TCL_OK</b> or <b>TCL_ERROR</b>. If it returns <b>TCL_ERROR</b> then it must leave an error message in for the interpreter's result; otherwise the result is ignored.</p>
<p>In addition to <b>Tcl_AppInit</b>, your application should also contain a procedure <b>main</b> that calls <b>Tcl_Main</b> as follows:</p>
 <pre>Tcl_Main(argc, argv, Tcl_AppInit);</pre> <p>The third argument to <b>Tcl_Main</b> gives the address of the application-specific initialization procedure to invoke. This means that you do not have to use the name <b>Tcl_AppInit</b> for the procedure, but in practice the name is nearly always <b>Tcl_AppInit</b> (in versions before Tcl 7.4 the name <b>Tcl_AppInit</b> was implicit; there was no way to specify the procedure explicitly). The best way to get started is to make a copy of the file <b>tclAppInit.c</b> from the Tcl library or source directory. It already contains a <b>main</b> procedure and a template for <b>Tcl_AppInit</b> that you can modify for your application.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_main/">Tcl_Main</a>(3tcl)</p>
 <h2>KEYWORDS</h2>
<p>application, argument, command, initialization, interpreter</p>

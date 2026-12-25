---
title: "tk_safeinit(3)"
name: "tk_safeinit"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_safeinit/"
description: "Tk_Init, Tk_SafeInit – add Tk to an interpreter and make a new Tk application."
---

<p>Tk_Init, Tk_SafeInit – add Tk to an interpreter and make a new Tk application.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_Init(interp)
int
Tk_SafeInit(interp)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter in which to load Tk. Tk should not already be loaded in this interpreter.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_Init</b> is the package initialization procedure for Tk. It is normally invoked by the <b>Tcl_AppInit</b> procedure for an application or by the <b>load</b> command. <b>Tk_Init</b> adds all of Tk's commands to <i>interp</i> and creates a new Tk application, including its main window. If the initialization is successful <b>Tk_Init</b> returns <b>TCL_OK</b>; if there is an error it returns <b>TCL_ERROR</b>. <b>Tk_Init</b> also leaves a result or error message in interpreter <i>interp</i>'s result.</p>
<p>If there is a variable <b>argv</b> in <i>interp</i>, <b>Tk_Init</b> treats the contents of this variable as a list of options for the new Tk application. The options may have any of the forms documented for the <b>wish</b> application (in fact, <b>wish</b> uses Tk_Init to process its command-line arguments).</p>
<p><b>Tk_SafeInit</b> is identical to <b>Tk_Init</b> except that it removes all Tk commands that are considered unsafe. Those commands and the reasons for their exclusion are:</p>
<dl> 
<dt><b>bell</b></dt> 
<dd>Continuous ringing of the bell is a nuisance.</dd> 
<dt><b>clipboard</b></dt> 
<dd>A malicious script could replace the contents of the clipboard with the string “<b>rm -r *</b>” and lead to surprises when the contents of the clipboard are pasted.</dd> 
<dt><b>grab</b></dt> 
<dd>Grab can be used to block the user from using any other applications.</dd> 
<dt><b>menu</b></dt> 
<dd>Menus can be used to cover the entire screen and to steal input from the user.</dd> 
<dt><b>selection</b></dt> 
<dd>See clipboard.</dd> 
<dt><b>send</b></dt> 
<dd>Send can be used to cause unsafe interpreters to execute commands.</dd> 
<dt><b>tk</b></dt> 
<dd>The tk command recreates the send command, which is unsafe.</dd> 
<dt><b>tkwait</b></dt> 
<dd>Tkwait can block the containing process forever</dd> 
<dt><b>toplevel</b></dt> 
<dd>Toplevels can be used to cover the entire screen and to steal input from the user.</dd> 
<dt><b>wm</b></dt> 
<dd>If toplevels are ever allowed, wm can be used to remove decorations, move windows around, etc.</dd>
</dl> <h2>KEYWORDS</h2>
<p>safe, application, initialization, load, main window</p>

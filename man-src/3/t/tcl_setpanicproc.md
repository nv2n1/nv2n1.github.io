---
title: "tcl_setpanicproc(3)"
name: "tcl_setpanicproc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_setpanicproc/"
description: "Tcl_Panic, Tcl_PanicVA, Tcl_SetPanicProc – report fatal error and abort"
---

<p>Tcl_Panic, Tcl_PanicVA, Tcl_SetPanicProc – report fatal error and abort</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
void
Tcl_Panic(format, arg, arg, ...)
void
Tcl_PanicVA(format, argList)
void
Tcl_SetPanicProc(panicProc)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char* <i>format</i> (in)</dt> 
<dd>A printf-style format string.</dd> 
<dt> <i>arg</i> (in)</dt> 
<dd>Arguments matching the format string.</dd> 
<dt>va_list <i>argList</i> (in)</dt> 
<dd>An argument list of arguments matching the format string. Must have been initialized using <b>va_start</b>, and cleared using <b>va_end</b>.</dd> 
<dt>Tcl_PanicProc <i>*panicProc</i> (in)</dt> 
<dd>Procedure to report fatal error message and abort.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>When the Tcl library detects that its internal data structures are in an inconsistent state, or that its C procedures have been called in a manner inconsistent with their documentation, it calls <b>Tcl_Panic</b> to display a message describing the error and abort the process. The <i>format</i> argument is a format string describing how to format the remaining arguments <i>arg</i> into an error message, according to the same formatting rules used by the <b>printf</b> family of functions. The same formatting rules are also used by the built-in Tcl command <b>format</b>.</p>
<p>In a freshly loaded Tcl library, <b>Tcl_Panic</b> prints the formatted error message to the standard error file of the process, and then calls <b>abort</b> to terminate the process. <b>Tcl_Panic</b> does not return. On Windows, when a debugger is running, the formatted error message is sent to the debugger instead. If the windows executable does not have a stderr channel (e.g. <b>wish.exe</b>), then a system dialog box is used to display the panic message.</p>
<p><b>Tcl_SetPanicProc</b> may be used to modify the behavior of <b>Tcl_Panic</b>. The <i>panicProc</i> argument should match the type <b>Tcl_PanicProc</b>:</p>
 <pre>typedef void <b>Tcl_PanicProc</b>(
        const char *<b>format</b>,
        <b>arg</b>, <b>arg</b>,...);</pre> <p>After <b>Tcl_SetPanicProc</b> returns, any future calls to <b>Tcl_Panic</b> will call <i>panicProc</i>, passing along the <i>format</i> and <i>arg</i> arguments. <i>panicProc</i> should avoid making calls into the Tcl library, or into other libraries that may call the Tcl library, since the original call to <b>Tcl_Panic</b> indicates the Tcl library is not in a state of reliable operation.</p>
<p>The typical use of <b>Tcl_SetPanicProc</b> arranges for the error message to be displayed or reported in a manner more suitable for the application or the platform.</p>
<p>Although the primary callers of <b>Tcl_Panic</b> are the procedures of the Tcl library, <b>Tcl_Panic</b> is a public function and may be called by any extension or application that wishes to abort the process and have a panic message displayed the same way that panic messages from Tcl will be displayed.</p>
<p><b>Tcl_PanicVA</b> is the same as <b>Tcl_Panic</b> except that instead of taking a variable number of arguments it takes an argument list.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-abort/">abort</a>(3), <a href="/docs/linux/man/3-printf/">printf</a>(3), exec(3tcl), format(3tcl)</p> <h2>KEYWORDS</h2>
<p>abort, fatal, error</p>

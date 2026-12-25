---
title: "tcl_backgroundexception(3)"
name: "tcl_backgroundexception"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_backgroundexception/"
description: "Tcl_BackgroundException, Tcl_BackgroundError – report Tcl exception that occurred in background processing"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_BackgroundException, Tcl_BackgroundError - report Tcl exception that occurred in background processing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_BackgroundException(interp, code)
Tcl_BackgroundError(interp)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter in which the exception occurred.</dd> 
<dt>int <i>code</i> (in)</dt> 
<dd>The exceptional return code to be reported. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure is typically invoked when a Tcl exception (any return code other than TCL_OK) occurs during “background processing” such as executing an event handler. When such an exception occurs, the condition is reported to Tcl or to a widget or some other C code, and there is not usually any obvious way for that code to report the exception to the user. In these cases the code calls <b>Tcl_BackgroundException</b> with an <i>interp</i> argument identifying the interpreter in which the exception occurred, and a <i>code</i> argument holding the return code value of the exception. The state of the interpreter, including any error message in the interpreter result, and the values of any entries in the return options dictionary, is captured and saved. <b>Tcl_BackgroundException</b> then arranges for the event loop to invoke at some later time the command registered in that interpreter to handle background errors by the <b>interp bgerror</b> command, passing the captured values as arguments. The registered handler command is meant to report the exception in an application-specific fashion. The handler command receives two arguments, the result of the interp, and the return options of the interp at the time the error occurred. If the application registers no handler command, the default handler command will attempt to call <b>bgerror</b> to report the error. If an error condition arises while invoking the handler command, then <b>Tcl_BackgroundException</b> reports the error itself by printing a message on the standard error file.</p>
<p><b>Tcl_BackgroundException</b> does not invoke the handler command immediately because this could potentially interfere with scripts that are in process at the time the error occurred. Instead, it invokes the handler command later as an idle callback.</p>
<p>It is possible for many background exceptions to accumulate before the handler command is invoked. When this happens, each of the exceptions is processed in order. However, if the handler command returns a break exception, then all remaining error reports for the interpreter are skipped.</p>
<p>The <b>Tcl_BackgroundError</b> routine is an older and simpler interface useful when the exception code reported is <b>TCL_ERROR</b>. It is equivalent to:</p>
 <pre>Tcl_BackgroundException(interp, TCL_ERROR);</pre>  <h2>KEYWORDS</h2>
<p>background, bgerror, error, interp</p>

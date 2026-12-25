---
title: "tcl_findexecutable(3)"
name: "tcl_findexecutable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_findexecutable/"
description: "Tcl_FindExecutable, Tcl_GetNameOfExecutable – identify or return the name of the binary file containing the application"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_FindExecutable, Tcl_GetNameOfExecutable - identify or return the name of the binary file containing the application</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
void
Tcl_FindExecutable(argv0)
const char *
Tcl_GetNameOfExecutable()</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>char <i>*argv0</i> (in)</dt> 
<dd>The first command-line argument to the program, which gives the application's name. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Tcl_FindExecutable</b> procedure computes the full path name of the executable file from which the application was invoked and saves it for Tcl's internal use. The executable's path name is needed for several purposes in Tcl. For example, it is needed on some platforms in the implementation of the <b>load</b> command. It is also returned by the <b>info nameofexecutable</b> command.</p>
<p>On UNIX platforms this procedure is typically invoked as the very first thing in the application's main program; it must be passed <i>argv[0]</i> as its argument. It is important not to change the working directory before the invocation. <b>Tcl_FindExecutable</b> uses <i>argv0</i> along with the <b>PATH</b> environment variable to find the application's executable, if possible. If it fails to find the binary, then future calls to <b>info nameofexecutable</b> will return an empty string.</p>
<p>On Windows platforms this procedure is typically invoked as the very first thing in the application's main program as well; Its <i>argv[0]</i> argument is only used to indicate whether the executable has a stderr channel (any non-null value) or not (the value null). If <b>Tcl_SetPanicProc</b> is never called and no debugger is running, this determines whether the panic message is sent to stderr or to a standard system dialog.</p>
<p><b>Tcl_GetNameOfExecutable</b> simply returns a pointer to the internal full path name of the executable file as computed by <b>Tcl_FindExecutable</b>. This procedure call is the C API equivalent to the <b>info nameofexecutable</b> command. NULL is returned if the internal full path name has not been computed or unknown.</p>
 <h2>KEYWORDS</h2>
<p>binary, executable file</p>

---
title: "tcl_errnomsg(3)"
name: "tcl_errnomsg"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_errnomsg/"
description: "Tcl_SetErrno, Tcl_GetErrno, Tcl_ErrnoId, Tcl_ErrnoMsg – manipulate errno to store and retrieve error codes"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_SetErrno, Tcl_GetErrno, Tcl_ErrnoId, Tcl_ErrnoMsg - manipulate errno to store and retrieve error codes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
void
Tcl_SetErrno(errorCode)
int
Tcl_GetErrno()
const char *
Tcl_ErrnoId()
const char *
Tcl_ErrnoMsg(errorCode)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int <i>errorCode</i> (in)</dt> 
<dd>A POSIX error code such as <b>ENOENT</b>. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_SetErrno</b> and <b>Tcl_GetErrno</b> provide portable access to the <b>errno</b> variable, which is used to record a POSIX error code after system calls and other operations such as <b>Tcl_Gets</b>. These procedures are necessary because global variable accesses cannot be made across module boundaries on some platforms.</p>
<p><b>Tcl_SetErrno</b> sets the <b>errno</b> variable to the value of the <i>errorCode</i> argument C procedures that wish to return error information to their callers via <b>errno</b> should call <b>Tcl_SetErrno</b> rather than setting <b>errno</b> directly.</p>
<p><b>Tcl_GetErrno</b> returns the current value of <b>errno</b>. Procedures wishing to access <b>errno</b> should call this procedure instead of accessing <b>errno</b> directly.</p>
<p><b>Tcl_ErrnoId</b> and <b>Tcl_ErrnoMsg</b> return string representations of <b>errno</b> values. <b>Tcl_ErrnoId</b> returns a machine-readable textual identifier such as “EACCES” that corresponds to the current value of <b>errno</b>. <b>Tcl_ErrnoMsg</b> returns a human-readable string such as “permission denied” that corresponds to the value of its <i>errorCode</i> argument. The <i>errorCode</i> argument is typically the value returned by <b>Tcl_GetErrno</b>. The strings returned by these functions are statically allocated and the caller must not free or modify them.</p>
 <h2>KEYWORDS</h2>
<p>errno, error code, global variables</p>

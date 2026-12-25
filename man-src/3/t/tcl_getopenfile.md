---
title: "tcl_getopenfile(3)"
name: "tcl_getopenfile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_getopenfile/"
description: "Tcl_GetOpenFile – Return a FILE* for a channel registered in the given interpreter (Unix only)"
---

<p>Tcl_GetOpenFile – Return a FILE* for a channel registered in the given interpreter (Unix only)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_GetOpenFile(interp, chanID, write, checkUsage, filePtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Tcl interpreter from which file handle is to be obtained.</dd> 
<dt>const char <i>*chanID</i> (in)</dt> 
<dd>String identifying channel, such as <b>stdin</b> or <b>file4</b>.</dd> 
<dt>int <i>write</i> (in)</dt> 
<dd>Non-zero means the file will be used for writing, zero means it will be used for reading.</dd> 
<dt>int <i>checkUsage</i> (in)</dt> 
<dd>If non-zero, then an error will be generated if the file was not opened for the access indicated by <i>write</i>.</dd> 
<dt>ClientData <i>*filePtr</i> (out)</dt> 
<dd>Points to word in which to store pointer to FILE structure for the file given by <i>chanID</i>.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_GetOpenFile</b> takes as argument a file identifier of the form returned by the <b>open</b> command and returns at <i>*filePtr</i> a pointer to the FILE structure for the file. The <i>write</i> argument indicates whether the FILE pointer will be used for reading or writing. In some cases, such as a channel that connects to a pipeline of subprocesses, different FILE pointers will be returned for reading and writing. <b>Tcl_GetOpenFile</b> normally returns <b>TCL_OK</b>. If an error occurs in <b>Tcl_GetOpenFile</b> (e.g. <i>chanID</i> did not make any sense or <i>checkUsage</i> was set and the file was not opened for the access specified by <i>write</i>) then <b>TCL_ERROR</b> is returned and the interpreter's result will contain an error message. In the current implementation <i>checkUsage</i> is ignored and consistency checks are always performed.</p>
<p>Note that this interface is only supported on the Unix platform.</p>
 <h2>KEYWORDS</h2>
<p>channel, file handle, permissions, pipeline, read, write</p>

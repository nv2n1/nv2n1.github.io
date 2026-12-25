---
title: "tcl_chdir(3)"
name: "tcl_chdir"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_chdir/"
description: "Tcl_GetCwd, Tcl_Chdir – manipulate the current working directory"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_GetCwd, Tcl_Chdir - manipulate the current working directory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
char *
Tcl_GetCwd(interp, bufferPtr)
int
Tcl_Chdir(dirName)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter in which to report an error, if any.</dd> 
<dt>Tcl_DString <i>*bufferPtr</i> (in/out)</dt> 
<dd>This dynamic string is used to store the current working directory. At the time of the call it should be uninitialized or free. The caller must eventually call <b>Tcl_DStringFree</b> to free up anything stored here.</dd> 
<dt>const char <i>*dirName</i> (in)</dt> 
<dd>File path in UTF-8 format. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures may be used to manipulate the current working directory for the application. They provide C-level access to the same functionality as the Tcl <b>pwd</b> command.</p>
<p><b>Tcl_GetCwd</b> returns a pointer to a string specifying the current directory, or NULL if the current directory could not be determined. If NULL is returned, an error message is left in the <i>interp</i>'s result. Storage for the result string is allocated in bufferPtr; the caller must call <b>Tcl_DStringFree()</b> when the result is no longer needed. The format of the path is UTF-8.</p>
<p><b>Tcl_Chdir</b> changes the applications current working directory to the value specified in <i>dirName</i>. The format of the passed in string must be UTF-8. The function returns -1 on error or 0 on success.</p>
 <h2>KEYWORDS</h2>
<p>pwd</p>

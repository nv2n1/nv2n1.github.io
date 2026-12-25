---
title: "tcl_dumpactivememory(3)"
name: "tcl_dumpactivememory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_dumpactivememory/"
description: "Tcl_DumpActiveMemory, Tcl_InitMemory, Tcl_ValidateAllMemory – Validated memory allocation interface"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_DumpActiveMemory, Tcl_InitMemory, Tcl_ValidateAllMemory - Validated memory allocation interface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_DumpActiveMemory(fileName)
void
Tcl_InitMemory(interp)
void
Tcl_ValidateAllMemory(fileName, line)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Tcl interpreter in which to add commands.</dd> 
<dt>const char <i>*fileName</i> (in)</dt> 
<dd>For <b>Tcl_DumpActiveMemory</b>, name of the file to which memory information will be written. For <b>Tcl_ValidateAllMemory</b>, name of the file from which the call is being made (normally <b>__FILE__</b>).</dd> 
<dt>int <i>line</i> (in)</dt> 
<dd>Line number at which the call to <b>Tcl_ValidateAllMemory</b> is made (normally <b>__LINE__</b>). <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These functions provide access to Tcl memory debugging information. They are only functional when Tcl has been compiled with <b>TCL_MEM_DEBUG</b> defined at compile-time. When <b>TCL_MEM_DEBUG</b> is not defined, these functions are all no-ops.</p>
<p><b>Tcl_DumpActiveMemory</b> will output a list of all currently allocated memory to the specified file. The information output for each allocated block of memory is: starting and ending addresses (excluding guard zone), size, source file where <b>ckalloc</b> was called to allocate the block and line number in that file. It is especially useful to call <b>Tcl_DumpActiveMemory</b> after the Tcl interpreter has been deleted.</p>
<p><b>Tcl_InitMemory</b> adds the Tcl <b>memory</b> command to the interpreter given by <i>interp</i>. <b>Tcl_InitMemory</b> is called by <b>Tcl_Main</b>.</p>
<p><b>Tcl_ValidateAllMemory</b> forces a validation of the guard zones of all currently allocated blocks of memory. Normally validation of a block occurs when its freed, unless full validation is enabled, in which case validation of all blocks occurs when <b>ckalloc</b> and <b>ckfree</b> are called. This function forces the validation to occur at any point.</p>
 <h2>SEE ALSO</h2>
<p>TCL_MEM_DEBUG, memory</p>
 <h2>KEYWORDS</h2>
<p>memory, debug</p>

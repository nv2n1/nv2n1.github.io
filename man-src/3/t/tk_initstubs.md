---
title: "tk_initstubs(3)"
name: "tk_initstubs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_initstubs/"
description: "Tk_InitStubs – initialize the Tk stubs mechanism"
---

<p>Tk_InitStubs – initialize the Tk stubs mechanism</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
const char *
Tk_InitStubs(interp, version, exact)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Tcl interpreter handle.</dd> 
<dt>char <i>*version</i> (in)</dt> 
<dd>A version string consisting of one or more decimal numbers separated by dots.</dd> 
<dt>int <i>exact</i> (in)</dt> 
<dd>Non-zero means that only the particular Tk version specified by <i>version</i> is acceptable. Zero means that versions newer than <i>version</i> are also acceptable as long as they have the same major version number as <i>version</i>.</dd>
</dl> <h2>INTRODUCTION</h2>
<p>The Tcl stubs mechanism defines a way to dynamically bind extensions to a particular Tcl implementation at run time. the stubs mechanism requires no changes to applications incorporating Tcl/Tk interpreters. Only developers creating C-based Tcl/Tk extensions need to take steps to use the stubs mechanism with their extensions. See the <b>Tcl_InitStubs</b> page for more information.</p>
<p>Enabling the stubs mechanism for a Tcl/Tk extension requires the following steps:</p>
<dl> 
<dt>1)</dt> 
<dd>Call <b>Tcl_InitStubs</b> in the extension before calling any other Tcl functions.</dd> 
<dt>2)</dt> 
<dd>Call <b>Tk_InitStubs</b> if the extension before calling any other Tk functions.</dd> 
<dt>2)</dt> 
<dd>Define the <b>USE_TCL_STUBS</b> and the <b>USE_TK_STUBS</b> symbols. Typically, you would include the <b>-DUSE_TCL_STUBS</b> and the <b>-DUSE_TK_STUBS</b> flags when compiling the extension.</dd> 
<dt>3)</dt> 
<dd>Link the extension with the Tcl and Tk stubs libraries instead of the standard Tcl and Tk libraries. On Unix platforms, the library names are <i>libtclstub8.4.a</i> and <i>libtkstub8.4.a</i>; on Windows platforms, the library names are <i>tclstub84.lib</i> and <i>tkstub84.lib</i>. Adjust the library names with appropriate version number but note that the extension may only be used with versions of Tcl/Tk that have that version number or higher.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_InitStubs</b> attempts to initialize the Tk stub table pointers and ensure that the correct version of Tk is loaded. In addition to an interpreter handle, it accepts as arguments a version number and a Boolean flag indicating whether the extension requires an exact version match or not. If <i>exact</i> is 0, then the extension is indicating that newer versions of Tk are acceptable as long as they have the same major version number as <i>version</i>; non-zero means that only the specified <i>version</i> is acceptable. <b>Tcl_InitStubs</b> returns a string containing the actual version of Tk satisfying the request, or NULL if the Tk version is not acceptable, does not support the stubs mechanism, or any other error condition occurred.</p> <h2>SEE ALSO</h2>
<p><b>Tcl_InitStubs</b></p> <h2>KEYWORDS</h2>
<p>stubs</p>

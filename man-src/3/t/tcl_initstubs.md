---
title: "tcl_initstubs(3)"
name: "tcl_initstubs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_initstubs/"
description: "Tcl_InitStubs – initialize the Tcl stubs mechanism"
---

<p>Tcl_InitStubs – initialize the Tcl stubs mechanism</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
const char *
Tcl_InitStubs(interp, version, exact)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Tcl interpreter handle.</dd> 
<dt>const char <i>*version</i> (in)</dt> 
<dd>A version string, indicating which minimal version of Tcl is accepted. Normally just <b>&quot;8.6&quot;</b>. Or <b>&quot;8.6-&quot;</b> if both 8.6 and 9.0 are accepted.</dd> 
<dt>int <i>exact</i> (in)</dt> 
<dd>1 means that only the particular version specified by <i>version</i> is accepted. 0 means that versions newer than <i>version</i> are also accepted. If the<i>version</i> ends with <b>-</b>, higher major versions are accepted as well, otherwise the major version must be the same as in <i>version</i>. Other bits have no effect.</dd>
</dl> <h2>INTRODUCTION</h2>
<p>The Tcl stubs mechanism defines a way to dynamically bind extensions to a particular Tcl implementation at run time. This provides two significant benefits to Tcl users:</p>
<dl> 
<dt>1)</dt> 
<dd>Extensions that use the stubs mechanism can be loaded into multiple versions of Tcl without being recompiled or relinked, as long as the major Tcl version is the same.</dd> 
<dt>2)</dt> 
<dd>Extensions that use the stubs mechanism can be dynamically loaded into statically-linked Tcl applications.</dd>
</dl>
<p>The stubs mechanism accomplishes this by exporting function tables that define an interface to the Tcl API. The extension then accesses the Tcl API through offsets into the function table, so there are no direct references to any of the Tcl library's symbols. This redirection is transparent to the extension, so an extension writer can continue to use all public Tcl functions as documented.</p>
<p>The stubs mechanism requires no changes to applications incorporating Tcl interpreters. Only developers creating C-based Tcl extensions need to take steps to use the stubs mechanism with their extensions.</p>
<p>Enabling the stubs mechanism for an extension requires the following steps:</p>
<dl> 
<dt>1)</dt> 
<dd>Call <b>Tcl_InitStubs</b> in the extension before calling any other Tcl functions.</dd> 
<dt>2)</dt> 
<dd>Define the <b>USE_TCL_STUBS</b> symbol. Typically, you would include the <b>-DUSE_TCL_STUBS</b> flag when compiling the extension.</dd> 
<dt>3)</dt> 
<dd>Link the extension with the Tcl stubs library instead of the standard Tcl library. For example, to use the Tcl 8.6 ABI on Unix platforms, the library name is <i>libtclstub8.6.a</i>; on Windows platforms, the library name is <i>tclstub86.lib</i>.</dd>
</dl>
<p>If the extension also requires the Tk API, it must also call <b>Tk_InitStubs</b> to initialize the Tk stubs interface and link with the Tk stubs libraries. See the <b>Tk_InitStubs</b> page for more information.</p> <h2>DESCRIPTION</h2>
<p><b>Tcl_InitStubs</b> attempts to initialize the stub table pointers and ensure that the correct version of Tcl is loaded. In addition to an interpreter handle, it accepts as arguments a version number and a Boolean flag indicating whether the extension requires an exact version match or not. If <i>exact</i> is 0, then versions newer than <i>version</i> are also accepted. If the<i>version</i> ends with <b>-</b>, higher major versions are accepted as well, otherwise the major version must be the same as in <i>version</i>. 1 means that only the specified <i>version</i> is accepted. <i>version</i> can be any construct as described for <b>package require</b> (<b>PACKAGE</b> manual page in the section <b>REQUIREMENT</b>). Multiple requirement strings like with <b>package require</b> are not supported.</p>
<p><b>Tcl_InitStubs</b> returns a string containing the actual version of Tcl satisfying the request, or NULL if the Tcl version is not accepted, does not support stubs, or any other error condition occurred.</p> <h2>SEE ALSO</h2>
<p>Tk_InitStubs package</p> <h2>KEYWORDS</h2>
<p>stubs</p>

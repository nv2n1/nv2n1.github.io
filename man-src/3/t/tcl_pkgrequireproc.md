---
title: "tcl_pkgrequireproc(3)"
name: "tcl_pkgrequireproc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_pkgrequireproc/"
description: "Tcl_PkgRequire, Tcl_PkgRequireEx, Tcl_PkgRequireProc, Tcl_PkgPresent, Tcl_PkgPresentEx, Tcl_PkgProvide, Tcl_PkgProvideEx – package version control"
---

<p>Tcl_PkgRequire, Tcl_PkgRequireEx, Tcl_PkgRequireProc, Tcl_PkgPresent, Tcl_PkgPresentEx, Tcl_PkgProvide, Tcl_PkgProvideEx – package version control</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
const char *
Tcl_PkgRequire(interp, name, version, exact)
const char *
Tcl_PkgRequireEx(interp, name, version, exact, clientDataPtr)
int
Tcl_PkgRequireProc(interp, name, objc, objv, clientDataPtr)
const char *
Tcl_PkgPresent(interp, name, version, exact)
const char *
Tcl_PkgPresentEx(interp, name, version, exact, clientDataPtr)
int
Tcl_PkgProvide(interp, name, version)
int
Tcl_PkgProvideEx(interp, name, version, clientData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter where package is needed or available.</dd> 
<dt>const char <i>*name</i> (in)</dt> 
<dd>Name of package.</dd> 
<dt>const char <i>*version</i> (in)</dt> 
<dd>A version specification string as described for <b>package require</b>.</dd> 
<dt>int <i>exact</i> (in)</dt> 
<dd>Non-zero means that only the particular version specified by <i>version</i> is acceptable. Zero means that newer versions than <i>version</i> are also acceptable as long as they have the same major version number as <i>version</i>.</dd> 
<dt>const void <i>*clientData</i> (in)</dt> 
<dd>Arbitrary value to be associated with the package.</dd> 
<dt>void <i>*clientDataPtr</i> (out)</dt> 
<dd>Pointer to place to store the value associated with the matching package. It is only changed if the pointer is not NULL and the function completed successfully. The storage can be any pointer type with the same size as a void pointer.</dd> 
<dt>int <i>objc</i> (in)</dt> 
<dd>Number of requirements.</dd> 
<dt>Tcl_Obj* <i>objv[]</i> (in)</dt> 
<dd>Array of requirements.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures provide C-level interfaces to Tcl's package and version management facilities.</p>
<p><b>Tcl_PkgRequire</b> is equivalent to the <b>package require</b> command, <b>Tcl_PkgPresent</b> is equivalent to the <b>package present</b> command, and <b>Tcl_PkgProvide</b> is equivalent to the <b>package provide</b> command.</p>
<p>See the documentation for the Tcl commands for details on what these procedures do.</p>
<p>If <b>Tcl_PkgPresent</b> or <b>Tcl_PkgRequire</b> complete successfully they return a pointer to the version string for the version of the package that is provided in the interpreter (which may be different than <i>version</i>); if an error occurs they return NULL and leave an error message in the interpreter's result.</p>
<p><b>Tcl_PkgProvide</b> returns <b>TCL_OK</b> if it completes successfully; if an error occurs it returns <b>TCL_ERROR</b> and leaves an error message in the interpreter's result.</p>
<p><b>Tcl_PkgProvideEx</b>, <b>Tcl_PkgPresentEx</b> and <b>Tcl_PkgRequireEx</b> allow the setting and retrieving of the client data associated with the package. In all other respects they are equivalent to the matching functions.</p>
<p><b>Tcl_PkgRequireProc</b> is the form of <b>package require</b> handling multiple requirements. The other forms are present for backward compatibility and translate their invocations to this form.</p> <h2>KEYWORDS</h2>
<p>package, present, provide, require, version</p> <h2>SEE ALSO</h2>
<p>package(3tcl), <a href="/docs/linux/man/3-tcl_staticpackage/">Tcl_StaticPackage</a>(3tcl)</p>

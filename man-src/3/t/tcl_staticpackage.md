---
title: "tcl_staticpackage(3)"
name: "tcl_staticpackage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_staticpackage/"
description: "Tcl_StaticPackage – make a statically linked package available via the 'load' command"
---

<p>Tcl_StaticPackage – make a statically linked package available via the 'load' command</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_StaticPackage(interp, prefix, initProc, safeInitProc)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>If not NULL, points to an interpreter into which the package has already been loaded (i.e., the caller has already invoked the appropriate initialization procedure). NULL means the package has not yet been incorporated into any interpreter.</dd> 
<dt>const char <i>*prefix</i> (in)</dt> 
<dd>Prefix for library initialization function; should be properly capitalized (first letter upper-case, all others lower-case).</dd> 
<dt>Tcl_PackageInitProc <i>*initProc</i> (in)</dt> 
<dd>Procedure to invoke to incorporate this package into a trusted interpreter.</dd> 
<dt>Tcl_PackageInitProc <i>*safeInitProc</i> (in)</dt> 
<dd>Procedure to call to incorporate this package into a safe interpreter (one that will execute untrusted scripts). NULL means the package cannot be used in safe interpreters.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure may be invoked to announce that a package has been linked statically with a Tcl application and, optionally, that it has already been loaded into an interpreter. Once <b>Tcl_StaticPackage</b> has been invoked for a package, it may be loaded into interpreters using the <b>load</b> command. <b>Tcl_StaticPackage</b> is normally invoked only by the <b>Tcl_AppInit</b> procedure for the application, not by packages for themselves (<b>Tcl_StaticPackage</b> should only be invoked for statically loaded packages, and code in the package itself should not need to know whether the package is dynamically or statically loaded).</p>
<p>When the <b>load</b> command is used later to load the package into an interpreter, one of <i>initProc</i> and <i>safeInitProc</i> will be invoked, depending on whether the target interpreter is safe or not. <i>initProc</i> and <i>safeInitProc</i> must both match the following prototype:</p>
 <pre>typedef int <b>Tcl_PackageInitProc</b>(
        Tcl_Interp *<i>interp</i>);</pre> <p>The <i>interp</i> argument identifies the interpreter in which the package is to be loaded. The initialization procedure must return <b>TCL_OK</b> or <b>TCL_ERROR</b> to indicate whether or not it completed successfully; in the event of an error it should set the interpreter's result to point to an error message. The result or error from the initialization procedure will be returned as the result of the <b>load</b> command that caused the initialization procedure to be invoked.</p> <h2>KEYWORDS</h2>
<p>initialization procedure, package, static linking</p> <h2>SEE ALSO</h2>
<p>load(3tcl), package(3tcl), <a href="/docs/linux/man/3-tcl_pkgrequire/">Tcl_PkgRequire</a>(3tcl)</p>

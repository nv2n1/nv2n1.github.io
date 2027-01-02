---
title: "critcl_callback(3)"
name: "critcl_callback"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_callback/"
description: "critcl::callback – CriTcl – C-level Callback Utilities"
---

<p>critcl::callback – CriTcl - C-level Callback Utilities</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6</p><p>package require critcl ?3.2?</p><p>package require critcl::callback ?1.1?</p><p>critcl_callback_p critcl_callback_new interp objc objv nargs</p><p>void critcl_callback_extend callback argument</p><p>void critcl_callback_destroy callback</p><p>int critcl_callback_invoke callback objc objv</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>This document is the reference manpage for the <b>critcl::callback</b> package. This package provides, via a stubs API table, data structures and functions to manage callbacks from C to Tcl. The package has no Tcl-level facilities. Its intended audience are mainly developers wishing to write Tcl packages with embedded C code who have to invoke user-specified command (prefixes) in Tcl.</p>
<p>This package resides in the Support Package Layer of CriTcl.</p>

<pre>+----------------+
|Applications    |
| critcl         |
| critcl::app    |
+----------------+
+----------------+
|Core Packages   |
| critcl         |
| critcl::util   |
+----------------+
*================*
|Support Packages|
| stubs::*       |
| md5, platform  |
|  ...           |
*================*
</pre> <h2>API</h2>
<p>The package API consist of one opaque data structure (<b>critcl_callback_p</b>) and four functions operating on the same. These functions are</p>
<dl> 
<dt><b>critcl_callback_p</b> <b>critcl_callback_new</b> <i>interp</i> <i>objc</i> <i>objv</i> <i>nargs</i></dt> 
<dd>This function creates a new callback (manager) and returns it as its result. <p>The callback is initialized with the Tcl_Interp* <i>interp</i> specifying where to run the callback, the fixed part of the command to run in standard <i>objc</i>/<i>objv</i> notation, plus the number of free arguments to expect after the fixed part.</p> <p>The fixed part is the essentially the command prefix of the callback.</p> <p>All <b>Tcl_Obj*</b> elements of <i>objv</i> are protected against early release by incrementing their reference counts. The callback effectively takes ownership of these objects.</p> </dd> 
<dt><b>void</b> <b>critcl_callback_extend</b> <i>callback</i> <i>argument</i></dt> 
<dd>This function takes a <i>callback</i> of type <b>critcl_callback_p</b> and extends its fixed part with the <i>argument</i>, taking the first free slot for arguments to do so. This means that after the application of this function the specified callback has one free argument less. <p>With assertions active attempting to extend beyond the number of free arguments will cause a panic. Without assertions active expect a crash at some point.</p> <p>This allows the user to extend the fixed part of the callback with semi-fixed elements, like method names (See <b>Multiple methods</b>).</p> <p>The <i>argument</i> is protected against early release by incrementing its reference count. The callback effectively takes ownership of this object.</p> </dd> 
<dt><b>void</b> <b>critcl_callback_destroy</b> <i>callback</i></dt> 
<dd>This function takes a <i>callback</i> of type <b>critcl_callback_p</b> and releases all memory associated with it. After application of this function the callback cannot be used anymore. <p>All fixed elements of the callback (owned by it) are released by decrementing their reference counts.</p> </dd> 
<dt><b>int</b> <b>critcl_callback_invoke</b> <i>callback</i> <i>objc</i> <i>objv</i></dt> 
<dd>This function invokes the callback in the Tcl interpreter specified at the time of construction, in the global level and namespace, with the free arguments filled by the <b>Tcl_Obj*</b> objects specified via <i>objc</i>/<i>objv</i>. <p>It returns the Tcl status of the invoked command as its result. Any further results or error messages will be found in the result area of the Tcl interpreter in question. The exact nature of such is dependent on the callback itself.</p> <p>With assertions active attempting to use more arguments than available will cause a panic. Without assertions active expect a crash at some point.</p> <p>While the callback is running all <b>Tcl_Obj*</b> elements of the command, fixed and arguments, are protected against early release by temporarily incrementing their reference counts.</p> </dd>
</dl> <h2>EXAMPLES</h2> <h3>SIMPLE CALLBACK</h3>
<p>The example here shows the important parts of using the functions of this package for a simple callback which is invoked with a single argument, some kind of data to hand to the Tcl level.</p> <pre>    // Create the callback with interpreter and command prefix in
    // oc/ov, plus space for the argument
    critcl_callback_p cb = critcl_callback_new (interp, oc, ov, 1);
    // Invoke the callback somewhere in the C package using this one,
    // with Tcl_Obj* data holding the information to pass up.
    critcl_callback_invoke (cb, 1, &amp;data);
    // At the end of the lifetime, release the callback.
    critcl_callback_destroy (cb);
</pre><p>Note that the functions of this package are designed for the case where the created callback (<b>cb</b> above) is kept around for a long time, and many different invokations.</p><p>Using the sequence above as is, creating and destroying the callback each time it is invoked will yield very poor performance and lots of undesirable memory churn.</p> <h3>MULTIPLE METHODS</h3>
<p>While we can use the methodology of the previous section when a single (Tcl-level) callback is invoked from different places in C, with different methods, simply having another argument slot and filling it an invokation time with the method object, a second methodology is open to us due to <b>critcl_callback_extend</b>.</p> <pre>    // Create one callback manager per different method the callback
    // will be used with. Fill the first of the two declared arguments
    // with the different methods.
    critcl_callback_p cb_a = critcl_callback_new (interp, oc, ov, 2);
    critcl_callback_p cb_b = critcl_callback_new (interp, oc, ov, 2);
    critcl_callback_extend (cb_a, Tcl_NewStringObj (&quot;method1&quot;, -1));
    critcl_callback_extend (cb_b, Tcl_NewStringObj (&quot;method2&quot;, -1));
    // After the extension we have one free argument left, for use in
    // the invokations.
    critcl_callback_invoke (cb_a, 1, &amp;dataX);
    critcl_callback_invoke (cb_b, 1, &amp;dataY);
    // At the end release both managers again
    critcl_callback_destroy (cb_a);
    critcl_callback_destroy (cb_b);
</pre><p>The nice thing here is that the method objects are allocated only once and automatically shared by all the calls. No memory churn to repeatedly allocate the same string objects over and over again.</p><h2>AUTHORS</h2>
<p>Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such at <i>https://github.com/andreas-kupries/critcl</i>. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011-2024 Andreas Kupries
</pre>

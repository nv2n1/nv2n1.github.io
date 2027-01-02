---
title: "critcl_literals(3)"
name: "critcl_literals"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_literals/"
description: "critcl::literals – CriTcl – Code Gen - Constant string pools"
---

<p>critcl::literals – CriTcl - Code Gen - Constant string pools</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6</p><p>package require critcl ?3.2?</p><p>package require critcl::literals ?1.4?</p><p>::critcl::literals::def name definition ?mode?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>This document is the reference manpage for the <b>critcl::literals</b> package. This package provides convenience commands for advanced functionality built on top of both critcl core and package <b>critcl::iassoc</b>.</p>
<p>Many packages will have a fixed set of string constants occuring in one or places. Most of them will be coded to create a new string <b>Tcl_Obj*</b> from a C <b>char*</b> every time the constant is needed, as this is easy to to, despite the inherent waste of memory.</p>
<p>This package was written to make declaration and management of string pools which do not waste memory as easy as the wasteful solution, hiding all attendant complexity from the user.</p>
<p>Its intended audience are mainly developers wishing to write Tcl packages with embedded C code.</p>
<p>This package resides in the Core Package Layer of CriTcl.</p>

<pre>+----------------+
|Applications    |
| critcl         |
| critcl::app    |
+----------------+
*================*
|Core Packages   |
| critcl         |
| critcl::util   |
*================*
+----------------+
|Support Packages|
| stubs::*       |
| md5, platform  |
|  ...           |
+----------------+
</pre> <h2>API</h2>
<dl> 
<dt><b>::critcl::literals::def</b> <i>name</i> <i>definition</i> ?<i>mode</i>?</dt> 
<dd>This command defines a C function with the given <i>name</i> which provides access to a pool of constant strings with a Tcl interpreter. <p>The <i>definition</i> dictionary provides the mapping from the C-level symbolic names to the string themselves.</p> <p>The <i>mode</i>-list configures the output somewhat. The three allowed modes are <b>c</b>, <b>+list</b> and <b>tcl</b>. All modes can be used together. The default mode is <b>tcl</b>. Using mode <b>+list</b> implies <b>tcl</b> as well.</p> <p>For mode <b>tcl</b> the new function has two arguments, a <b>Tcl_Interp*</b> pointer refering to the interpreter holding the string pool, and a code of type &quot;<i>name</i>_names&quot; (see below), the symbolic name of the literal to return. The result of the function is a <b>Tcl_Obj*</b> pointer to the requested string constant.</p> <p>For mode <b>c</b> the new function has one argument, a code of type &quot;<i>name</i>_names&quot; (see below), the symbolic name of the literal to return. The result of the function is a <b>const char*</b> pointer to the requested string constant.</p> <p>For mode <b>+list</b> all of <b>tcl</b> applies, plus an additional function is generated which takes three arguments, in order, a <b>Tcl_Interp*</b> pointer refering to the interpreter holding the string pool, an <b>int</b> holding the size of the last argument, and an array of type &quot;<i>name</i>_names&quot; holding the codes (see below), the symbolic names of the literals to return. The result of the function is a <b>Tcl_Obj*</b> pointer to a Tcl list holding the requested string constants.</p> <p>The underlying string pool is automatically initialized on first access, and finalized on interpreter destruction.</p> <p>The package generates multiple things (declarations and definitions) with names derived from <i>name</i>, which has to be a proper C identifier.</p> </dd>
</dl> <dl> 
<dt><i>name</i></dt> 
<dd>The mode <b>tcl</b> function providing access to the string pool. Its signature is  </dd>
</dl> <pre>Tcl_Obj* <i>name</i> (Tcl_Interp* interp, <i>name</i>_names literal);
</pre> <dl> 
<dt><i>name</i>_list</dt> 
<dd>The mode <b>+list</b> function providing multi-access to the string pool. Its signature is  </dd>
</dl> <pre>Tcl_Obj* <i>name</i>_list (Tcl_Interp* interp, int c, <i>name</i>_names* literal);
</pre> <dl> 
<dt><i>name</i>_cstr</dt> 
<dd>The mode <b>c</b> function providing access to the string pool. Its signature is  </dd>
</dl> <pre>const char* <i>name</i>_cstr (<i>name</i>_names literal);
</pre> <dl> 
<dt><i>name</i>_names</dt> 
<dd>A C enumeration type containing the symbolic names of the strings provided by the pool.</dd> 
<dt><i>name</i>.h</dt> 
<dd>A header file containing the declarations for the accessor functions and the enumeration type, for use by other parts of the system, if necessary. <p>The generated file is stored in a place where it will not interfere with the overall system outside of the package, yet also be available for easy inclusion by package files (<b>csources</b>).</p> </dd> 
<dt><i>name</i></dt> 
<dd><i>New in version 1.1</i>: For mode <b>tcl</b> the command registers a new result-type for <b>critcl::cproc</b> with critcl, which takes an integer result from the function and converts it to the equivalent string in the pool for the script.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The example shown below is the specification of the string pool pulled from the draft work on a Tcl binding to Linux's inotify APIs.</p> <pre>package require Tcl 8.6
package require critcl 3.2
critcl::buildrequirement {
    package require critcl::literals
}
critcl::literals::def tcl_inotify_strings {
    w_create	&quot;create&quot;
    w_directory	&quot;directory&quot;
    w_events	&quot;events&quot;
    w_file	&quot;file&quot;
    w_handler	&quot;handler&quot;
    w_remove	&quot;remove&quot;
} {c tcl}
# Declarations: tcl_inotify_strings.h
# Type:         tcl_inotify_strings_names
# Accessor:     Tcl_Obj*    tcl_inotify_strings      (Tcl_Interp*               interp,
#                                                     tcl_inotify_strings_names literal);
# Accessor:     const char* tcl_inotify_strings_cstr (tcl_inotify_strings_names literal);
# ResultType:   tcl_inotify_strings
</pre> <h2>AUTHORS</h2>
<p>Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such at <i>https://github.com/andreas-kupries/critcl</i>. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, Tcl Interp Association, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, literal pool, on demand compilation, on-the-fly compilation, singleton, string pool</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011-2024 Andreas Kupries
</pre>

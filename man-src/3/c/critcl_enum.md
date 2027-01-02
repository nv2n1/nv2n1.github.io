---
title: "critcl_enum(3)"
name: "critcl_enum"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_enum/"
description: "critcl::enum – CriTcl – Wrap Support - String/Integer mapping"
---

<p>critcl::enum – CriTcl - Wrap Support - String/Integer mapping</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6</p><p>package require critcl ?3.2?</p><p>package require critcl::enum ?1.2?</p><p>::critcl::enum::def name definition ?mode?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>This document is the reference manpage for the <b>critcl::enum</b> package. This package provides convenience commands for advanced functionality built on top of both critcl core and package <b>critcl::literals</b>.</p>
<p>It is an extended form of string pool which not only converts integer values into Tcl-level strings, but also handles the reverse direction, converting from strings to the associated integer values.</p>
<p>It essentially provides a bi-directional mapping between a C enumeration type and a set of strings, one per enumeration value. <i>Note</i> that the C enumeration in question is created by the definition. It is not possible to use the symbols of an existing enumeration type.</p>
<p>This package was written to make the declaration and management of such mappings easy. It uses a string pool for one of the directions, using its ability to return shared literals and conserve memory.</p>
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
<dt><b>::critcl::enum::def</b> <i>name</i> <i>definition</i> ?<i>mode</i>?</dt> 
<dd>This command defines two C functions for the conversion between C values and Tcl_Obj'ects, with named derived from <i>name</i>. <p>The <i>definition</i> dictionary provides the mapping from the specified C-level symbolic names to the strings themselves.</p> <p>The <i>mode</i>-list configures the output somewhat. The two allowed modes are <b>+list</b> and <b>tcl</b>. All modes can be used together. The default mode is <b>tcl</b>. Using mode <b>+list</b> implies <b>tcl</b> as well.</p> <p>For mode <b>tcl</b> the new function has two arguments, a <b>Tcl_Interp*</b> pointer refering to the interpreter holding the string pool, and a code of type &quot;<i>name</i>_pool_names&quot; (see below), the symbolic name of the string to return. The result of the function is a <b>Tcl_Obj*</b> pointer to the requested string constant.</p> <p>For mode <b>+list</b> all of <b>tcl</b> applies, plus an additional function is generated which takes three arguments, in order: a <b>Tcl_Interp*</b> pointer refering to the interpreter holding the string pool, an <b>int</b> holding the size of the last argument, and an array of type &quot;<i>name</i>_pool_names&quot; holding the codes (see below), the symbolic names of the strings to return. The result of the function is a <b>Tcl_Obj*</b> pointer to a Tcl list holding the requested string constants.</p> <p>The underlying string pool is automatically initialized on first access, and finalized on interpreter destruction.</p> <p>The package generates multiple things (declarations and definitions) with names derived from <i>name</i>, which has to be a proper C identifier.</p> </dd>
</dl> <dl> 
<dt><i>name</i>_pool_names</dt> 
<dd>The C enumeration type containing the specified symbolic names.</dd> 
<dt><i>name</i>_ToObj</dt> 
<dd>The function converting from integer value to Tcl string. Its signature is  </dd>
</dl> <pre>Tcl_Obj* <i>name</i>_ToObj (Tcl_Interp* interp, <i>name</i>_names literal);
</pre> <dl> 
<dt><i>name</i>_ToObjList</dt> 
<dd>The mode <b>+list</b> function converting from integer array to Tcl list of strings. Its signature is  </dd>
</dl> <pre>Tcl_Obj* <i>name</i>_ToObjList (Tcl_Interp* interp, int c, <i>name</i>_names* literal);
</pre> <dl> 
<dt><i>name</i>_GetFromObj</dt> 
<dd>The function converting from Tcl string to integer value. Its signature is  </dd>
</dl> <pre>int <i>name</i>_GetFromObj (Tcl_Interp* interp, Tcl_Obj* obj, int flags, int* literal);
</pre> <dl> 
 
<dd>The <i>flags</i> are like for <b>Tcl_GetIndexFromObj</b>.</dd>
</dl>
<dl> 
<dt><i>name</i>.h</dt> 
<dd>A header file containing the declarations for the converter functions, for use by other parts of the system, if necessary. <p>The generated file is stored in a place where it will not interfere with the overall system outside of the package, yet also be available for easy inclusion by package files (<b>csources</b>).</p> </dd> 
<dt><i>name</i></dt> 
<dd>At the level of critcl itself the command registers a new result-type for <b>critcl::cproc</b>, which takes an integer result from the function and converts it to the equivalent string in the pool for the script.</dd> 
<dt><i>name</i></dt> 
<dd>At the level of critcl itself the command registers a new argument-type for <b>critcl::cproc</b>, which takes a Tcl string and converts it to the equivalent integer for delivery to the function.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The example shown below is the specification for a set of actions, methods, and the like, a function may take as argument.</p> <pre>package require Tcl 8.6
package require critcl 3.2
critcl::buildrequirement {
    package require critcl::enum
}
critcl::enum::def action {
    w_create	&quot;create&quot;
    w_directory	&quot;directory&quot;
    w_events	&quot;events&quot;
    w_file	&quot;file&quot;
    w_handler	&quot;handler&quot;
    w_remove	&quot;remove&quot;
}
# Declarations: action.h
# Type:         action_names
# Accessor:     Tcl_Obj* action_ToObj (Tcl_Interp* interp, int literal);
# Accessor:     int action_GetFromObj (Tcl_Interp* interp, Tcl_Obj* o, int flags, int* literal);
# ResultType:   action
# ArgType:      action
</pre> <h2>AUTHORS</h2>
<p>Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such at <i>https://github.com/andreas-kupries/critcl</i>. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, Tcl Interp Association, code generator, compile &amp; run, compiler, conversion, dynamic code generation, dynamic compilation, generate package, int to string mapping, linker, literal pool, on demand compilation, on-the-fly compilation, singleton, string pool, string to int mapping</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011-2024 Andreas Kupries
</pre>

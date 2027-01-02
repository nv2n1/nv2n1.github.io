---
title: "critcl_iassoc(3)"
name: "critcl_iassoc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_iassoc/"
description: "critcl::iassoc – CriTcl – Code Gen - Tcl Interp Associations"
---

<p>critcl::iassoc – CriTcl - Code Gen - Tcl Interp Associations</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6</p><p>package require critcl ?3.2?</p><p>package require critcl::iassoc ?1.2?</p><p>::critcl::iassoc::def name arguments struct constructor destructor</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>This document is the reference manpage for the <b>critcl::iassoc</b> package. This package provides convenience commands for advanced functionality built on top of the critcl core.</p>
<p>With it a user wishing to associate some data with a Tcl interpreter via Tcl's <b>Tcl_(Get|Set)AssocData()</b> APIs can now concentrate on the data itself, while all the necessary boilerplate around it is managed by this package.</p>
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
<dt><b>::critcl::iassoc::def</b> <i>name</i> <i>arguments</i> <i>struct</i> <i>constructor</i> <i>destructor</i></dt> 
<dd>This command defines a C function with the given <i>name</i> which provides access to a structure associated with a Tcl interpreter. <p>The C code code fragment <i>struct</i> defines the elements of said structure, whereas the fragments <i>constructor</i> and <i>destructor</i> are C code blocks executed to initialize and release any dynamically allocated parts of this structure, when needed. Note that the structure itself is managed by the system.</p> <p>The new function takes a <b>Tcl_Interp*</b> pointer refering to the interpreter whose structure we wish to obtain as the first argument, plus the specified <i>arguments</i> and returns a pointer to the associated structure, of type &quot;<i>name</i>_data&quot; (see below).</p> <p>The <i>arguments</i> are a dictionary-like list of C types and identifiers specifying additional arguments for the accessor function, and, indirectly, the <i>constructor</i> C code block. This is useful for the supplication of initialization values, or the return of more complex error information in case of a construction failure.</p> <p>The C types associated with the structure are derived from <i>name</i>, with &quot;<i>name</i>_data__&quot; the type of the structure itself, and &quot;<i>name</i>_data&quot; representing a pointer to the structure. The C code blocks can rely on the following C environments:</p> </dd>
</dl> <dl> 
<dt><i>constructor</i></dt> 

</dl> <dl> 
<dt><b>data</b></dt> 
<dd>Pointer to the structure (type: <i>name</i>_data) to initialize.</dd> 
<dt><b>interp</b></dt> 
<dd>Pointer to the Tcl interpreter (type: Tcl_Interp*) the new structure will be associated with.</dd> 
<dt>error</dt> 
<dd>A C code label the constructor can jump to should it have to signal a construction failure. It is the responsibility of the constructor to release any fields already initialized before jumping to this label.</dd> 
<dt>...</dt> 
<dd>The names of the constructor arguments specified with <i>arguments</i>.</dd>
</dl> <dl> 
<dt><i>destructor</i></dt> 

</dl> <dl> 
<dt><b>data</b></dt> 
<dd>Pointer to the structure being released.</dd> 
<dt><b>interp</b></dt> 
<dd>Pointer to the Tcl interpreter the structure belonged to.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The example shown below is the specification of a simple interpreter-associated counter. The full example, with meta data and other incidentals, can be found in the directory &quot;<i>examples/queue</i>&quot; of the critcl source distribution/repository.</p> <pre>package require Tcl 8.6
package require critcl 3.2
critcl::buildrequirement {
    package require critcl::iassoc
}
critcl::iassoc::def icounter {} {
    int counter; /* The counter variable */
} {
    data-&gt;counter = 0;
} {
    /* Nothing to release */
}
critcl::ccode {
    ... function (...)
    {
         /* Access to the data ... */
         icounter_data D = icounter (interp /* ... any declared arguments, here, none */);
	 ... D-&gt;counter ...
    }
}
# or, of course, 'cproc's, 'ccommand's etc.
package provide icounter 1
</pre> <h2>AUTHORS</h2>
<p>Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such at <i>https://github.com/andreas-kupries/critcl</i>. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, Tcl Interp Association, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation, singleton</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011-2024 Andreas Kupries
</pre>

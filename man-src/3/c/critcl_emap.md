---
title: "critcl_emap(3)"
name: "critcl_emap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_emap/"
description: "critcl::emap – CriTcl – Wrap Support - Enum en- and decoding"
---

<p>critcl::emap – CriTcl - Wrap Support - Enum en- and decoding</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6</p><p>package require critcl ?3.2?</p><p>package require critcl::emap ?1.3?</p><p>::critcl::emap::def name definition ?-nocase? ?-mode mode?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>This document is the reference manpage for the <b>critcl::emap</b> package. This package provides convenience commands for advanced functionality built on top of both critcl core and package <b>critcl::iassoc</b>.</p>
<p>C level libraries often use enumerations or integer values to encode information, like the state of a system. Tcl bindings to such libraries now have the task of converting a Tcl representation, i.e. a string into such state, and back. <i>Note</i> here that the C-level information has to be something which already exists. The package does <i>not</i> create these values. This is in contrast to the package <b>critcl::enum</b> which creates an enumeration based on the specified symbolic names.</p>
<p>This package was written to make the declaration and management of such enumerations and their associated conversions functions easy, hiding all attendant complexity from the user.</p>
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
<dt><b>::critcl::emap::def</b> <i>name</i> <i>definition</i> ?<b>-nocase</b>? ?<b>-mode</b> <i>mode</i>?</dt> 
<dd>This command defines C functions for the conversion of the <i>name</i>d state code into a Tcl string, and vice versa. The underlying mapping tables are automatically initialized on first access (if not fully constant), and finalized on interpreter destruction. <p>The <i>definition</i> dictionary provides the mapping from the Tcl-level symbolic names of the state to their C expressions (often the name of the macro specifying the actual value). <i>Note</i> here that the C-level information has to be something which already exists. The package does <i>not</i> create these values. This is in contrast to the package <b>critcl::enum</b> which creates an enumeration based on the specified symbolic names.</p> <p>Further note that multiple strings can be mapped to the same C expression. When converting to Tcl the first string for the mapping is returned. An important thing to know: If all C expressions are recognizable as integer numbers and their covered range is not too large (at most 50) the package will generate code using direct and fast mapping tables instead of using a linear search.</p> <p>If the option <b>-nocase</b> is specified then the encoder will match strings case-insensitively, and the decoder will always return a lower-case string, regardless of the string's case in the <i>definition</i>.</p> <p>If the option <b>-mode</b> is specified its contents will interpreted as a list of access modes to support. The two allowed modes are <b>c</b> and <b>tcl</b>. Both modes can be used together. The default mode is <b>tcl</b>.</p> <p>The package generates multiple things (declarations and definitions) with names derived from <i>name</i>, which has to be a proper C identifier. Some of the things are generated conditional on the chosen <i>mode</i>s.</p> </dd>
</dl> <dl> 
<dt><i>name</i>_encode</dt> 
<dd>The <b>tcl</b>-mode function for encoding a Tcl string into the equivalent state code. Its signature is  </dd>
</dl> <pre>int <i>name</i>_encode (Tcl_Interp* interp, Tcl_Obj* state, int* result);
</pre> <p>The return value of the function is a Tcl error code, i.e. <b>TCL_OK</b>, <b>TCL_ERROR</b>, etc.</p>
<dl> 
<dt><i>name</i>_encode_cstr</dt> 
<dd>The <b>c</b>-mode function for encoding a C string into the equivalent state code. Its signature is  </dd>
</dl> <pre>int <i>name</i>_encode_cstr (const char* state);
</pre> <p>The return value of the function is the encoded state, or -1 if the argument is not a vlaid state.</p>
<dl> 
<dt><i>name</i>_decode</dt> 
<dd>The <b>tcl</b>-mode function for decoding a state code into the equivalent Tcl string. Its signature is  </dd>
</dl> <pre>Tcl_Obj* <i>name</i>_decode (Tcl_Interp* interp, int state);
</pre> <dl> 
<dt><i>name</i>_decode_cstr</dt> 
<dd>The <b>c</b>-mode function for decoding a state code into the equivalent C string. Its signature is  </dd>
</dl> <pre>const char* <i>name</i>_decode_cstr (int state);
</pre> <p>The return value of the function is the C string for the state, or <b>NULL</b> if the <i>state</i> argument does not contain a valid state value.</p>
<dl> 
<dt><i>name</i>.h</dt> 
<dd>A header file containing the declarations for the conversion functions, for use by other parts of the system, if necessary. <p>The generated file is stored in a place where it will not interfere with the overall system outside of the package, yet also be available for easy inclusion by package files (<b>csources</b>).</p> </dd> 
<dt><i>name</i></dt> 
<dd>For mode <b>tcl</b> the command registers a new argument-type for <b>critcl::cproc</b> with critcl, encapsulating the encoder function.</dd> 
<dt><i>name</i></dt> 
<dd>For mode <b>tcl</b> the command registers a new result-type for <b>critcl::cproc</b> with critcl, encapsulating the decoder function.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The example shown below is the specification for the possible modes of entry (normal, no feedback, stars) used by the Tcl binding to the linenoise library.</p> <pre>package require Tcl 8.6
package require critcl 3.2
critcl::buildrequirement {
    package require critcl::emap
}
critcl::emap::def hiddenmode {
            no  0 n 0 off 0 false 0 0 0
    all   1 yes 1 y 1 on  1 true  1 1 1
    stars 2
} -nocase
# Declarations: hiddenmode.h
# Encoder:      int      hiddenmode_encode (Tcl_Interp* interp, Tcl_Obj* state, int* result);
# Decoder:      Tcl_Obj* hiddenmode_decode (Tcl_Interp* interp, int state);
# ResultType:   hiddenmode
# ArgumentType: hiddenmode
</pre> <h2>AUTHORS</h2>
<p>Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such at <i>https://github.com/andreas-kupries/critcl</i>. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, Tcl Interp Association, bitmask, bitset, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, flags, generate package, linker, on demand compilation, on-the-fly compilation, singleton</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011-2024 Andreas Kupries
</pre>

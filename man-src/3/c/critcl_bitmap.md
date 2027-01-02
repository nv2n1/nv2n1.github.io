---
title: "critcl_bitmap(3)"
name: "critcl_bitmap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_bitmap/"
description: "critcl::bitmap – CriTcl – Wrap Support - Bitset en- and decoding"
---

<p>critcl::bitmap – CriTcl - Wrap Support - Bitset en- and decoding</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6</p><p>package require critcl ?3.2?</p><p>package require critcl::bitmap ?1.1?</p><p>::critcl::bitmap::def name definition ?exclusions?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>This document is the reference manpage for the <b>critcl::bitmap</b> package. This package provides convenience commands for advanced functionality built on top of both critcl core and package <b>critcl::iassoc</b>.</p>
<p>C level libraries often use bit-sets to encode many flags into a single value. Tcl bindings to such libraries now have the task of converting a Tcl representation of such flags (like a list of strings) into such bit-sets, and back. <i>Note</i> here that the C-level information has to be something which already exists. The package does <i>not</i> create these values. This is in contrast to the package <b>critcl::enum</b> which creates an enumeration based on the specified symbolic names.</p>
<p>This package was written to make the declaration and management of such bit-sets and their associated conversions functions easy, hiding all attendant complexity from the user.</p>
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
<dt><b>::critcl::bitmap::def</b> <i>name</i> <i>definition</i> ?<i>exclusions</i>?</dt> 
<dd>This command defines two C functions for the conversion of the <i>name</i>d bit-set into Tcl lists, and vice versa. The underlying mapping tables are automatically initialized on first access, and finalized on interpreter destruction. <p>The <i>definition</i> dictionary provides the mapping from the Tcl-level symbolic names of the flags to their C expressions (often the name of the macro specifying the actual value). <i>Note</i> here that the C-level information has to be something which already exists. The package does <i>not</i> create these values. This is in contrast to the package <b>critcl::enum</b> which creates an enumeration based on the specified symbolic names.</p> <p>The optional <i>exlusion</i> list is for the flags/bit-sets for which conversion from bit-set to flag, i.e. decoding makes no sense. One case for such, for example, are flags representing a combination of other flags.</p> <p>The package generates multiple things (declarations and definitions) with names derived from <i>name</i>, which has to be a proper C identifier.</p> </dd>
</dl> <dl> 
<dt><i>name</i>_encode</dt> 
<dd>The function for encoding a Tcl list of strings into the equivalent bit-set. Its signature is  </dd>
</dl> <pre>int <i>name</i>_encode (Tcl_Interp* interp, Tcl_Obj* flags, int* result);
</pre> <p>The return value of the function is a Tcl error code, i.e. <b>TCL_OK</b>, <b>TCL_ERROR</b>, etc.</p>
<dl> 
<dt><i>name</i>_decode</dt> 
<dd>The function for decoding a bit-set into the equivalent Tcl list of strings. Its signature is  </dd>
</dl> <pre>Tcl_Obj* <i>name</i>_decode (Tcl_Interp* interp, int flags);
</pre> <dl> 
<dt><i>name</i>.h</dt> 
<dd>A header file containing the declarations for the two conversion functions, for use by other parts of the system, if necessary. <p>The generated file is stored in a place where it will not interfere with the overall system outside of the package, yet also be available for easy inclusion by package files (<b>csources</b>).</p> </dd> 
<dt><i>name</i></dt> 
<dd>The name of a critcl argument type encapsulating the encoder function for use by <b>critcl::cproc</b>.</dd> 
<dt><i>name</i></dt> 
<dd>The name of a critcl result type encapsulating the decoder function for use by <b>critcl::cproc</b>.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The example shown below is the specification of the event flags pulled from the draft work on a Tcl binding to Linux's inotify APIs.</p> <pre>package require Tcl 8.6
package require critcl 3.2
critcl::buildrequirement {
    package require critcl::bitmap
}
critcl::bitmap::def tcl_inotify_events {
    accessed       IN_ACCESS
    all            IN_ALL_EVENTS
    attribute      IN_ATTRIB
    closed         IN_CLOSE
    closed-nowrite IN_CLOSE_NOWRITE
    closed-write   IN_CLOSE_WRITE
    created        IN_CREATE
    deleted        IN_DELETE
    deleted-self   IN_DELETE_SELF
    dir-only       IN_ONLYDIR
    dont-follow    IN_DONT_FOLLOW
    modified       IN_MODIFY
    move           IN_MOVE
    moved-from     IN_MOVED_FROM
    moved-self     IN_MOVE_SELF
    moved-to       IN_MOVED_TO
    oneshot        IN_ONESHOT
    open           IN_OPEN
    overflow       IN_Q_OVERFLOW
    unmount        IN_UNMOUNT
} {
    all closed move oneshot
}
# Declarations:          tcl_inotify_events.h
# Encoder:      int      tcl_inotify_events_encode (Tcl_Interp* interp, Tcl_Obj* flags, int* result);
# Decoder:      Tcl_Obj* tcl_inotify_events_decode (Tcl_Interp* interp, int flags);
# crit arg-type          tcl_inotify_events
# crit res-type          tcl_inotify_events
</pre> <h2>AUTHORS</h2>
<p>Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such at <i>https://github.com/andreas-kupries/critcl</i>. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, Tcl Interp Association, bitmask, bitset, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, flags, generate package, linker, on demand compilation, on-the-fly compilation, singleton</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011-2024 Andreas Kupries
</pre>

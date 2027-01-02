---
title: "critcl_cutil(3)"
name: "critcl_cutil"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_cutil/"
description: "critcl::cutil – CriTcl – C-level Utilities"
---

<p>critcl::cutil – CriTcl - C-level Utilities</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6</p><p>package require critcl ?3.2?</p><p>package require critcl::cutil ?0.3?</p><p>::critcl::cutil::alloc</p><p>::critcl::cutil::assertions ?enable?</p><p>::critcl::cutil::tracer ?enable?</p><pre><code>type* ALLOC (type)
type* ALLOC_PLUS (type, int n)
type* NALLOC (type, int n)
type* REALLOC (type* var, type, int n)
void FREE (type* var)
void STREP (Tcl_Obj* o, char* s, int len)
void STREP_DS (Tcl_Obj* o, Tcl_DString* ds)
void STRDUP (varname, char* str)</code></pre><p>void ASSERT (expression, char* message</p><pre><code>void ASSERT_BOUNDS (int index, int size)
void STOPAFTER(n)</code></pre><p>TRACE_ON</p><p>TRACE_OFF</p><pre><code>TRACE_TAG_ON (identifier)
TRACE_TAG_OFF (identifier)</code></pre><p>void TRACE_FUNC</p><pre><code>void TRACE_TAG_FUNC (tag)</code></pre><p>void TRACE_FUNC_VOID</p><pre><code>void TRACE_TAG_FUNC_VOID (tag)</code></pre><p>void TRACE_RETURN_VOID</p><pre><code>void TRACE_TAG_RETURN_VOID (tag)
any TRACE_RETURN ( char* format, any x)
any TRACE_TAG_RETURN (tag, char* format, any x)
void TRACE ( char* format, ...)
void TRACE_TAG (tag, char* format, ...)
void TRACE_HEADER (int indent)
void TRACE_TAG_HEADER (tag, int indent)</code></pre><p>void TRACE_CLOSER</p><pre><code>void TRACE_TAG_CLOSER (tag)
void TRACE_ADD (const char* format, ...)
void TRACE_TAG_ADD (tag, const char* format, ...)
void TRACE_PUSH_SCOPE (const char* name)</code></pre><p>void TRACE_PUSH_FUNC</p><p>void TRACE_PUSH_POP</p><pre><code>TRACE_TAG_VAR (tag)
TRACE_RUN (code);
TRACE_DO (code);
TRACE_TAG_DO (tag, code);
</code></pre><h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>This document is the reference manpage for the <b>critcl::cutil</b> package. This package encapsulates a number of C-level utilites for easier writing of memory allocations, assertions, and narrative tracing and provides convenience commands to make these utilities accessible to critcl projects. Its intended audience are mainly developers wishing to write Tcl packages with embedded C code.</p>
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
</pre>
<p>The reason for this is that the main <b>critcl</b> package makes use of the facilities for narrative tracing when <b>critcl::config trace</b> is set, to instrument commands and procedures.</p> <h2>API</h2>
<dl> 
<dt><b>::critcl::cutil::alloc</b></dt> 
<dd>This command provides a number C-preprocessor macros which make the writing of memory allocations for structures and arrays of structures easier. <p>When run the header file &quot;<i>critcl_alloc.h</i>&quot; is directly made available to the &quot;<i>.critcl</i>&quot; file containing the command, and becomes available for use in <b>#include</b> directives of companion C code declared via <b>critcl::csources</b>.</p> <p>The macros definitions and their signatures are:</p> </dd>
</dl> <pre>    type* ALLOC (type)
    type* ALLOC_PLUS (type, int n)
    type* NALLOC (type, int n)
    type* REALLOC (type* var, type, int n)
    void  FREE (type* var)
    void STREP    (Tcl_Obj* o, char* s, int len);
    void STREP_DS (Tcl_Obj* o, Tcl_DString* ds);
    void STRDUP   (varname, char* str);
</pre> <p>The details of the semantics are explained in section <b>Allocation</b>.</p>
<p>The result of the command is an empty string.</p>
<dl> 
<dt><b>::critcl::cutil::assertions</b> ?<i>enable</i>?</dt> 
<dd>This command provides a number C-preprocessor macros for the writing of assertions in C code. <p>When invoked the header file &quot;<i>critcl_assert.h</i>&quot; is directly made available to the &quot;<i>.critcl</i>&quot; file containing the command, and becomes available for use in <b>#include</b> directives of companion C code declared via <b>critcl::csources</b>.</p> <p>The macro definitions and their signatures are</p> </dd>
</dl> <pre>    void ASSERT (expression, char* message);
    void ASSERT_BOUNDS (int index, int size);
    void STOPAFTER (int n);
</pre> <p>Note that these definitions are conditional on the existence of the macro <b>CRITCL_ASSERT</b>. Without a <b>critcl::cflags -DCRITCL_ASSERT</b> all assertions in the C code are quiescent and not compiled into the object file. In other words, assertions can be (de)activated at will during build time, as needed by the user.</p>
<p>For convenience this is controlled by <i>enable</i>. By default (<b>false</b>) the facility available, but not active. Using <b>true</b> not only makes it available, but activates it as well.</p>
<p>The details of the semantics are explained in section <b>Assertions</b>.</p>
<p>The result of the command is an empty string.</p>
<dl> 
<dt><b>::critcl::cutil::tracer</b> ?<i>enable</i>?</dt> 
<dd>This command provides a number C-preprocessor macros for tracing C-level internals. <p>When invoked the header file &quot;<i>critcl_trace.h</i>&quot; is directly made available to the &quot;<i>.critcl</i>&quot; file containing the command, and becomes available for use in <b>#include</b> directives of companion C code declared via <b>critcl::csources</b>. Furthermore the &quot;<i>.c</i>&quot; file containing the runtime support is added to the set of C companion files</p> <p>The macro definitions and their signatures are</p> </dd>
</dl> <pre>    /* (de)activation of named logical streams.
     * These are declarators, not statements.
     */
    TRACE_ON;
    TRACE_OFF;
    TRACE_TAG_ON  (tag_identifier);
    TRACE_TAG_OFF (tag_identifier);
    /*
     * Higher level trace statements (convenience commands)
     */
    void TRACE_FUNC   (const char* format, ...);
    void TRACE_FUNC_VOID;
    any  TRACE_RETURN (const char* format, any x);
    void TRACE_RETURN_VOID;
    void TRACE (const char* format, ...);
    /*
     * Low-level trace statements the higher level ones above
     * are composed from. Scope management and output management.
     */
    void TRACE_PUSH_SCOPE (const char* scope);
    void TRACE_PUSH_FUNC;
    void TRACE_POP;
    void TRACE_HEADER (int indent);
    void TRACE_ADD (const char* format, ...);
    void TRACE_CLOSER;
    /*
     * Convert tag to the underlying status variable.
     */
    TRACE_TAG_VAR (tag)
    /*
     * Conditional use of arbitrary code.
     */
    TRACE_RUN (code);
    TRACE_DO (code);
    TRACE_TAG_DO (code);
</pre> <p>Note that these definitions are conditional on the existence of the macro <b>CRITCL_TRACER</b>. Without a <b>critcl::cflags -DCRITCL_TRACER</b> all trace functionality in the C code is quiescent and not compiled into the object file. In other words, tracing can be (de)activated at will during build time, as needed by the user.</p>
<p>For convenience this is controlled by <i>enable</i>. By default (<b>false</b>) the facility available, but not active. Using <b>true</b> not only makes it available, but activates it as well. Further note that the command <b>critcl::config</b> now accepts a boolean option <b>trace</b>. Setting it activates enter/exit tracing in all commands based on <b>critcl::cproc</b>, with proper printing of arguments and results. This implicitly activates the tracing facility in general.</p>
<p>The details of the semantics are explained in section <b>Tracing</b></p>
<p>The result of the command is an empty string.</p> <h2>ALLOCATION</h2>
<dl> 
<dt><b>type* ALLOC (type)</b></dt> 
<dd>This macro allocates a single element of the given <i>type</i> and returns a pointer to that memory.</dd> 
<dt><b>type* ALLOC_PLUS (type, int n)</b></dt> 
<dd>This macro allocates a single element of the given <i>type</i>, plus an additional <i>n</i> bytes after the structure and returns a pointer to that memory. <p>This is for variable-sized structures of. An example of such could be a generic list element structure which stores management information in the structure itself, and the value/payload immediately after, in the same memory block.</p> </dd> 
<dt><b>type* NALLOC (type, int n)</b></dt> 
<dd>This macro allocates <i>n</i> elements of the given <i>type</i> and returns a pointer to that memory.</dd> 
<dt><b>type* REALLOC (type* var, type, int n)</b></dt> 
<dd>This macro expands or shrinks the memory associated with the C variable <i>var</i> of type <i>type</i> to hold <i>n</i> elements of the type. It returns a pointer to that memory. Remember, a reallocation may move the data to a new location in memory to satisfy the request. Returning a pointer instead of immediately assigning it to the <i>var</i> allows the user to validate the new pointer before trying to use it.</dd> 
<dt><b>void FREE (type* var)</b></dt> 
<dd>This macro releases the memory referenced by the pointer variable <i>var</i>.</dd> 
<dt><b>void STREP (Tcl_Obj* o, char* s, int len)</b></dt> 
<dd>This macro properly sets the string representation of the Tcl object <i>o</i> to a copy of the string <i>s</i>, expected to be of length <i>len</i>.</dd> 
<dt><b>void STREP_DS (Tcl_Obj* o, Tcl_DString* ds)</b></dt> 
<dd>This macro properly sets the string representation of the Tcl object <i>o</i> to a copy of the string held by the <b>DString</b> <i>ds</i>.</dd> 
<dt><b>void STRDUP (varname, char* str)</b></dt> 
<dd>This macro duplicates the string <i>str</i> into the heap and stores the result into the named <b>char*</b> variable <i>var</i>.</dd>
</dl> <h2>ASSERTIONS</h2>
<dl> 
<dt><b>void ASSERT (expression, char* message</b></dt> 
<dd>This macro tests the <i>expression</i> and panics if it does not hold. The specified <i>message</i> is used as part of the panic. The <i>message</i> has to be a static string, it cannot be a variable.</dd> 
<dt><b>void ASSERT_BOUNDS (int index, int size)</b></dt> 
<dd>This macro ensures that the <i>index</i> is in the range <b>0</b> to <b>size-1</b>.</dd> 
<dt><b>void STOPAFTER(n)</b></dt> 
<dd>This macro throws a panic after it is called <i>n</i> times. Note, each separate instance of the macro has its own counter.</dd>
</dl> <h2>TRACING</h2>
<p>All output is printed to <b>stdout</b>.</p>
<dl> 
<dt><b>TRACE_ON</b></dt> 
 
<dt><b>TRACE_OFF</b></dt> 
 
<dt><b>TRACE_TAG_ON (identifier)</b></dt> 
 
<dt><b>TRACE_TAG_OFF (identifier)</b></dt> 
<dd>These &quot;commands&quot; are actually declarators, for use outside of functions. They (de)activate specific logical streams, named either explicitly by the user, or implicitly, refering to the current file. <p>For example:</p>  </dd>
</dl> <pre>    TRACE_TAG_ON (lexer_in);
</pre> <p>All high- and low-level trace commands producing output have the controlling tag as an implicit argument. The scope management commands do not take tags.</p>
<dl> 
<dt><b>void TRACE_FUNC</b></dt> 
 
<dt><b>void TRACE_TAG_FUNC (tag)</b></dt> 
 
<dt><b>void TRACE_FUNC_VOID</b></dt> 
 
<dt><b>void TRACE_TAG_FUNC_VOID (tag)</b></dt> 
<dd>Use these macros at the beginning of a C function to record entry into it. The name of the entered function is an implicit argument (<b>__func__</b>), forcing users to have a C99 compiler.. <p>The tracer's runtime maintains a stack of active functions and expects that function return is signaled by either <b>TRACE_RETURN</b>, <b>TRACE_RETURN_VOID</b>, or the equivalent forms taking a tag.</p> </dd> 
<dt><b>void TRACE_RETURN_VOID</b></dt> 
 
<dt><b>void TRACE_TAG_RETURN_VOID (tag)</b></dt> 
<dd>Use these macros instead of</dd>
</dl> <pre>return</pre> <dl> 
<dt>to</dt> 
<dd>function. Beyond returning from the function this also signals the same to the tracer's runtime, popping the last entered function from its stack of active functions.</dd>
</dl>
<dl> 
<dt><b>any TRACE_RETURN ( char* format, any x)</b></dt> 
 
<dt><b>any TRACE_TAG_RETURN (tag, char* format, any x)</b></dt> 
<dd>Use this macro instead of</dd>
</dl> <pre>return x</pre> <dl> 
<dt>to</dt> 
<dd>non-void function. Beyond returning from the function with value <i>x</i> this also signals the same to the tracer's runtime, popping the last entered function from its stack of active functions. The <i>format</i> is expected to be a proper formatting string for <b>printf</b> and analogues, able to stringify <i>x</i>.</dd>
</dl>
<dl> 
<dt><b>void TRACE ( char* format, ...)</b></dt> 
 
<dt><b>void TRACE_TAG (tag, char* format, ...)</b></dt> 
<dd>This macro is the trace facilities' equivalent of <b>printf</b>, printing arbitrary data under the control of the <i>format</i>. <p>The printed text is closed with a newline, and indented as per the stack of active functions.</p> </dd> 
<dt><b>void TRACE_HEADER (int indent)</b></dt> 
 
<dt><b>void TRACE_TAG_HEADER (tag, int indent)</b></dt> 
<dd>This is the low-level macro which prints the beginning of a trace line. This prefix consists of physical location (file name and line number), if available, indentation as per the stack of active scopes (if activated), and the name of the active scope.</dd> 
<dt><b>void TRACE_CLOSER</b></dt> 
 
<dt><b>void TRACE_TAG_CLOSER (tag)</b></dt> 
<dd>This is the low-level macro which prints the end of a trace line.</dd> 
<dt><b>void TRACE_ADD (const char* format, ...)</b></dt> 
 
<dt><b>void TRACE_TAG_ADD (tag, const char* format, ...)</b></dt> 
<dd>This is the low-level macro which adds formatted data to the line.</dd> 
<dt><b>void TRACE_PUSH_SCOPE (const char* name)</b></dt> 
 
<dt><b>void TRACE_PUSH_FUNC</b></dt> 
 
<dt><b>void TRACE_PUSH_POP</b></dt> 
<dd>These are the low-level macros for scope management. The first two forms push a new scope on the stack of active scopes, and the last forms pops the last scope pushed.</dd> 
<dt><b>TRACE_TAG_VAR (tag)</b></dt> 
<dd>Helper macro converting from a tag identifier to the name of the underlying status variable.</dd> 
<dt><b>TRACE_RUN (code);</b></dt> 
<dd>Conditionally insert the <i>code</i> at compile time when the tracing facility is activated.</dd> 
<dt><b>TRACE_DO (code);</b></dt> 
 
<dt><b>TRACE_TAG_DO (tag, code);</b></dt> 
<dd>Insert the <i>code</i> at compile time when the tracing facility is activated, and execute the same when either the implicit tag for the file or the user-specified tag is active.</dd>
</dl> <h2>AUTHORS</h2>
<p>Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such at <i>https://github.com/andreas-kupries/critcl</i>. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011-2024 Andreas Kupries
</pre>

---
title: "tcl_upvar2(3)"
name: "tcl_upvar2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_upvar2/"
description: "Tcl_UpVar, Tcl_UpVar2 – link one variable to another"
---

<p>Tcl_UpVar, Tcl_UpVar2 – link one variable to another</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_UpVar(interp, frameName, sourceName, destName, flags)
int
Tcl_UpVar2(interp, frameName, name1, name2, destName, flags)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter containing variables; also used for error reporting.</dd> 
<dt>const char <i>*frameName</i> (in)</dt> 
<dd>Identifies the stack frame containing source variable. May have any of the forms accepted by the <b>upvar</b> command, such as <b>#0</b> or <b>1</b>.</dd> 
<dt>const char <i>*sourceName</i> (in)</dt> 
<dd>Name of source variable, in the frame given by <i>frameName</i>. May refer to a scalar variable or to an array variable with a parenthesized index.</dd> 
<dt>const char <i>*destName</i> (in)</dt> 
<dd>Name of destination variable, which is to be linked to source variable so that references to <i>destName</i> refer to the other variable. Must not currently exist except as an upvar-ed variable.</dd> 
<dt>int <i>flags</i> (in)</dt> 
<dd>One of <b>TCL_GLOBAL_ONLY</b>, <b>TCL_NAMESPACE_ONLY</b> or 0; if non-zero, then <i>destName</i> is a global or namespace variable; otherwise it is local to the current procedure (or current namespace if no procedure is active).</dd> 
<dt>const char <i>*name1</i> (in)</dt> 
<dd>First part of source variable's name (scalar name, or name of array without array index).</dd> 
<dt>const char <i>*name2</i> (in)</dt> 
<dd>If source variable is an element of an array, gives the index of the element. For scalar source variables, is NULL.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_UpVar</b> and <b>Tcl_UpVar2</b> provide the same functionality as the <b>upvar</b> command: they make a link from a source variable to a destination variable, so that references to the destination are passed transparently through to the source. The name of the source variable may be specified either as a single string such as <b>xyx</b> or <b>a(24)</b> (by calling <b>Tcl_UpVar</b>) or in two parts where the array name has been separated from the element name (by calling <b>Tcl_UpVar2</b>). The destination variable name is specified in a single string; it may not be an array element.</p>
<p>Both procedures return either <b>TCL_OK</b> or <b>TCL_ERROR</b>, and they leave an error message in the interpreter's result if an error occurs.</p>
<p>As with the <b>upvar</b> command, the source variable need not exist; if it does exist, unsetting it later does not destroy the link. The destination variable may exist at the time of the call, but if so it must exist as a linked variable.</p>
 <h2>KEYWORDS</h2>
<p>linked variable, upvar, variable</p>

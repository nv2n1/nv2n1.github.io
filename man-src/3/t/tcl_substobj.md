---
title: "tcl_substobj(3)"
name: "tcl_substobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_substobj/"
description: "Tcl_SubstObj – perform substitutions on Tcl values"
---

<p>Tcl_SubstObj – perform substitutions on Tcl values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Obj *
Tcl_SubstObj(interp, objPtr, flags)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter in which to execute Tcl scripts and lookup variables. If an error occurs, the interpreter's result is modified to hold an error message.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in)</dt> 
<dd>A Tcl value containing the string to perform substitutions on.</dd> 
<dt>int <i>flags</i> (in)</dt> 
<dd>OR'ed combination of flag bits that specify which substitutions to perform. The flags <b>TCL_SUBST_COMMANDS</b>, <b>TCL_SUBST_VARIABLES</b> and <b>TCL_SUBST_BACKSLASHES</b> are currently supported, and <b>TCL_SUBST_ALL</b> is provided as a convenience for the common case where all substitutions are desired.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Tcl_SubstObj</b> function is used to perform substitutions on strings in the fashion of the <b>subst</b> command. It gets the value of the string contained in <i>objPtr</i> and scans it, copying characters and performing the chosen substitutions as it goes to an output value which is returned as the result of the function. In the event of an error occurring during the execution of a command or variable substitution, the function returns NULL and an error message is left in <i>interp</i>'s result.</p>
<p>Three kinds of substitutions are supported. When the <b>TCL_SUBST_BACKSLASHES</b> bit is set in <i>flags</i>, sequences that look like backslash substitutions for Tcl commands are replaced by their corresponding character.</p>
<p>When the <b>TCL_SUBST_VARIABLES</b> bit is set in <i>flags</i>, sequences that look like variable substitutions for Tcl commands are replaced by the contents of the named variable.</p>
<p>When the <b>TCL_SUBST_COMMANDS</b> bit is set in <i>flags</i>, sequences that look like command substitutions for Tcl commands are replaced by the result of evaluating that script. Where an uncaught “continue exception” occurs during the evaluation of a command substitution, an empty string is substituted for the command. Where an uncaught “break exception” occurs during the evaluation of a command substitution, the result of the whole substitution on <i>objPtr</i> will be truncated at the point immediately before the start of the command substitution, and no characters will be added to the result or substitutions performed after that point.</p> <h2>SEE ALSO</h2>
<p>subst(3tcl)</p> <h2>KEYWORDS</h2>
<p>backslash substitution, command substitution, variable substitution</p>

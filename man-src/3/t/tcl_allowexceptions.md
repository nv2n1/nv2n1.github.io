---
title: "tcl_allowexceptions(3)"
name: "tcl_allowexceptions"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_allowexceptions/"
description: "Tcl_AllowExceptions – allow all exceptions in next script evaluation"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_AllowExceptions - allow all exceptions in next script evaluation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_AllowExceptions(interp)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter in which script will be evaluated. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>If a script is evaluated at top-level (i.e. no other scripts are pending evaluation when the script is invoked), and if the script terminates with a completion code other than <b>TCL_OK</b>, <b>TCL_ERROR</b> or <b>TCL_RETURN</b>, then Tcl normally converts this into a <b>TCL_ERROR</b> return with an appropriate message. The particular script evaluation procedures of Tcl that act in the manner are <b>Tcl_EvalObjEx</b>, <b>Tcl_EvalObjv</b>, <b>Tcl_Eval</b>, <b>Tcl_EvalEx</b>, <b>Tcl_GlobalEval</b>, <b>Tcl_GlobalEvalObj</b>, <b>Tcl_VarEval</b> and <b>Tcl_VarEvalVA</b>.</p>
<p>However, if <b>Tcl_AllowExceptions</b> is invoked immediately before calling one of those a procedures, then arbitrary completion codes are permitted from the script, and they are returned without modification. This is useful in cases where the caller can deal with exceptions such as <b>TCL_BREAK</b> or <b>TCL_CONTINUE</b> in a meaningful way.</p>
 <h2>KEYWORDS</h2>
<p>continue, break, exception, interpreter</p>

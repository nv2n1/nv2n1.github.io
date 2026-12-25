---
title: "tcl_exprboolean(3)"
name: "tcl_exprboolean"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_exprboolean/"
description: "Tcl_ExprLong, Tcl_ExprDouble, Tcl_ExprBoolean, Tcl_ExprString – evaluate an expression"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_ExprLong, Tcl_ExprDouble, Tcl_ExprBoolean, Tcl_ExprString - evaluate an expression</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_ExprLong(interp, expr, longPtr)
int
Tcl_ExprDouble(interp, expr, doublePtr)
int
Tcl_ExprBoolean(interp, expr, booleanPtr)
int
Tcl_ExprString(interp, expr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter in whose context to evaluate <i>expr</i>.</dd> 
<dt>const char <i>*expr</i> (in)</dt> 
<dd>Expression to be evaluated.</dd> 
<dt>long <i>*longPtr</i> (out)</dt> 
<dd>Pointer to location in which to store the integer value of the expression.</dd> 
<dt>int <i>*doublePtr</i> (out)</dt> 
<dd>Pointer to location in which to store the floating-point value of the expression.</dd> 
<dt>int <i>*booleanPtr</i> (out)</dt> 
<dd>Pointer to location in which to store the 0/1 boolean value of the expression. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These four procedures all evaluate the expression given by the <i>expr</i> argument and return the result in one of four different forms. The expression can have any of the forms accepted by the <b>expr</b> command. Note that these procedures have been largely replaced by the value-based procedures <b>Tcl_ExprLongObj</b>, <b>Tcl_ExprDoubleObj</b>, <b>Tcl_ExprBooleanObj</b>, and <b>Tcl_ExprObj</b>. Those value-based procedures evaluate an expression held in a Tcl value instead of a string. The value argument can retain an internal representation that is more efficient to execute.</p>
<p>The <i>interp</i> argument refers to an interpreter used to evaluate the expression (e.g. for variables and nested Tcl commands) and to return error information.</p>
<p>For all of these procedures the return value is a standard Tcl result: <b>TCL_OK</b> means the expression was successfully evaluated, and <b>TCL_ERROR</b> means that an error occurred while evaluating the expression. If <b>TCL_ERROR</b> is returned then the interpreter's result will hold a message describing the error. If an error occurs while executing a Tcl command embedded in the expression then that error will be returned.</p>
<p>If the expression is successfully evaluated, then its value is returned in one of four forms, depending on which procedure is invoked. <b>Tcl_ExprLong</b> stores an integer value at <i>*longPtr</i>. If the expression's actual value is a floating-point number, then it is truncated to an integer. If the expression's actual value is a non-numeric string then an error is returned.</p>
<p><b>Tcl_ExprDouble</b> stores a floating-point value at <i>*doublePtr</i>. If the expression's actual value is an integer, it is converted to floating-point. If the expression's actual value is a non-numeric string then an error is returned.</p>
<p><b>Tcl_ExprBoolean</b> stores a 0/1 integer value at <i>*booleanPtr</i>. If the expression's actual value is an integer or floating-point number, then they store 0 at <i>*booleanPtr</i> if the value was zero and 1 otherwise. If the expression's actual value is a non-numeric string then it must be one of the values accepted by <b>Tcl_GetBoolean</b> such as “yes” or “no”, or else an error occurs.</p>
<p><b>Tcl_ExprString</b> returns the value of the expression as a string stored in the interpreter's result.</p>
 <h2>SEE ALSO</h2>
<p>Tcl_ExprLongObj, Tcl_ExprDoubleObj, Tcl_ExprBooleanObj, Tcl_ExprObj</p>
 <h2>KEYWORDS</h2>
<p>boolean, double, evaluate, expression, integer, value, string</p>

---
title: "tcl_exprbooleanobj(3)"
name: "tcl_exprbooleanobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_exprbooleanobj/"
description: "Tcl_ExprLongObj, Tcl_ExprDoubleObj, Tcl_ExprBooleanObj, Tcl_ExprObj – evaluate an expression"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_ExprLongObj, Tcl_ExprDoubleObj, Tcl_ExprBooleanObj, Tcl_ExprObj - evaluate an expression</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_ExprLongObj(interp, objPtr, longPtr)
int
Tcl_ExprDoubleObj(interp, objPtr, doublePtr)
int
Tcl_ExprBooleanObj(interp, objPtr, booleanPtr)
int
Tcl_ExprObj(interp, objPtr, resultPtrPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter in whose context to evaluate <i>objPtr</i>.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in)</dt> 
<dd>Pointer to a value containing the expression to evaluate.</dd> 
<dt>long <i>*longPtr</i> (out)</dt> 
<dd>Pointer to location in which to store the integer value of the expression.</dd> 
<dt>int <i>*doublePtr</i> (out)</dt> 
<dd>Pointer to location in which to store the floating-point value of the expression.</dd> 
<dt>int <i>*booleanPtr</i> (out)</dt> 
<dd>Pointer to location in which to store the 0/1 boolean value of the expression.</dd> 
<dt>Tcl_Obj <i>**resultPtrPtr</i> (out)</dt> 
<dd>Pointer to location in which to store a pointer to the value that is the result of the expression. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These four procedures all evaluate an expression, returning the result in one of four different forms. The expression is given by the <i>objPtr</i> argument, and it can have any of the forms accepted by the <b>expr</b> command.</p>
<p>The <i>interp</i> argument refers to an interpreter used to evaluate the expression (e.g. for variables and nested Tcl commands) and to return error information.</p>
<p>For all of these procedures the return value is a standard Tcl result: <b>TCL_OK</b> means the expression was successfully evaluated, and <b>TCL_ERROR</b> means that an error occurred while evaluating the expression. If <b>TCL_ERROR</b> is returned, then a message describing the error can be retrieved using <b>Tcl_GetObjResult</b>. If an error occurs while executing a Tcl command embedded in the expression then that error will be returned.</p>
<p>If the expression is successfully evaluated, then its value is returned in one of four forms, depending on which procedure is invoked. <b>Tcl_ExprLongObj</b> stores an integer value at <i>*longPtr</i>. If the expression's actual value is a floating-point number, then it is truncated to an integer. If the expression's actual value is a non-numeric string then an error is returned.</p>
<p><b>Tcl_ExprDoubleObj</b> stores a floating-point value at <i>*doublePtr</i>. If the expression's actual value is an integer, it is converted to floating-point. If the expression's actual value is a non-numeric string then an error is returned.</p>
<p><b>Tcl_ExprBooleanObj</b> stores a 0/1 integer value at <i>*booleanPtr</i>. If the expression's actual value is an integer or floating-point number, then they store 0 at <i>*booleanPtr</i> if the value was zero and 1 otherwise. If the expression's actual value is a non-numeric string then it must be one of the values accepted by <b>Tcl_GetBoolean</b> such as “yes” or “no”, or else an error occurs.</p>
<p>If <b>Tcl_ExprObj</b> successfully evaluates the expression, it stores a pointer to the Tcl value containing the expression's value at <i>*resultPtrPtr</i>. In this case, the caller is responsible for calling <b>Tcl_DecrRefCount</b> to decrement the value's reference count when it is finished with the value.</p>
 <h2>SEE ALSO</h2>
<p>Tcl_ExprLong, Tcl_ExprDouble, Tcl_ExprBoolean, Tcl_ExprString, Tcl_GetObjResult</p>
 <h2>KEYWORDS</h2>
<p>boolean, double, evaluate, expression, integer, value, string</p>

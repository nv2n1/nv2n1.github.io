---
title: "tcl_getdoublefromobj(3)"
name: "tcl_getdoublefromobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_getdoublefromobj/"
description: "Tcl_NewDoubleObj, Tcl_SetDoubleObj, Tcl_GetDoubleFromObj – manipulate Tcl values as floating-point values"
---

<p>Tcl_NewDoubleObj, Tcl_SetDoubleObj, Tcl_GetDoubleFromObj – manipulate Tcl values as floating-point values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Obj *
Tcl_NewDoubleObj(doubleValue)
Tcl_SetDoubleObj(objPtr, doubleValue)
int
Tcl_GetDoubleFromObj(interp, objPtr, doublePtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>double <i>doubleValue</i> (in)</dt> 
<dd>A double-precision floating-point value used to initialize or set a Tcl value.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in/out)</dt> 
<dd>For <b>Tcl_SetDoubleObj</b>, this points to the value in which to store a double value. For <b>Tcl_GetDoubleFromObj</b>, this refers to the value from which to retrieve a double value.</dd> 
<dt>Tcl_Interp <i>*interp</i> (in/out)</dt> 
<dd>When non-NULL, an error message is left here when double value retrieval fails.</dd> 
<dt>double <i>*doublePtr</i> (out)</dt> 
<dd>Points to place to store the double value obtained from <i>objPtr</i>.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures are used to create, modify, and read Tcl values that hold double-precision floating-point values.</p>
<p><b>Tcl_NewDoubleObj</b> creates and returns a new Tcl value initialized to the double value <i>doubleValue</i>. The returned Tcl value is unshared.</p>
<p><b>Tcl_SetDoubleObj</b> sets the value of an existing Tcl value pointed to by <i>objPtr</i> to the double value <i>doubleValue</i>. The <i>objPtr</i> argument must point to an unshared Tcl value. Any attempt to set the value of a shared Tcl value violates Tcl's copy-on-write policy. Any existing string representation or internal representation in the unshared Tcl value will be freed as a consequence of setting the new value.</p>
<p><b>Tcl_GetDoubleFromObj</b> attempts to retrieve a double value from the Tcl value <i>objPtr</i>. If the attempt succeeds, then <b>TCL_OK</b> is returned, and the double value is written to the storage pointed to by <i>doublePtr</i>. If the attempt fails, then <b>TCL_ERROR</b> is returned, and if <i>interp</i> is non-NULL, an error message is left in <i>interp</i>. The <b>Tcl_ObjType</b> of <i>objPtr</i> may be changed to make subsequent calls to <b>Tcl_GetDoubleFromObj</b> more efficient.</p> <h2>SEE ALSO</h2>
<p>Tcl_NewObj, Tcl_DecrRefCount, Tcl_IncrRefCount, Tcl_GetObjResult</p> <h2>KEYWORDS</h2>
<p>double, double value, double type, internal representation, value, value type, string representation</p>

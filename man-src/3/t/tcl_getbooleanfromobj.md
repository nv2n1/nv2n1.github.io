---
title: "tcl_getbooleanfromobj(3)"
name: "tcl_getbooleanfromobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_getbooleanfromobj/"
description: "Tcl_NewBooleanObj, Tcl_SetBooleanObj, Tcl_GetBooleanFromObj – store/retrieve boolean value in a Tcl_Obj"
---

<p>Tcl_NewBooleanObj, Tcl_SetBooleanObj, Tcl_GetBooleanFromObj – store/retrieve boolean value in a Tcl_Obj</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Obj *
Tcl_NewBooleanObj(intValue)
Tcl_SetBooleanObj(objPtr, intValue)
int
Tcl_GetBooleanFromObj(interp, objPtr, intPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int <i>intValue</i> (in)</dt> 
<dd>Integer value to be stored as a boolean value in a Tcl_Obj.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in/out)</dt> 
<dd>Points to the Tcl_Obj in which to store, or from which to retrieve a boolean value.</dd> 
<dt>Tcl_Interp <i>*interp</i> (in/out)</dt> 
<dd>If a boolean value cannot be retrieved, an error message is left in the interpreter's result value unless <i>interp</i> is NULL.</dd> 
<dt>int <i>*intPtr</i> (out)</dt> 
<dd>Points to place where <b>Tcl_GetBooleanFromObj</b> stores the boolean value (0 or 1) obtained from <i>objPtr</i>.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures are used to pass boolean values to and from Tcl as Tcl_Obj's. When storing a boolean value into a Tcl_Obj, any non-zero integer value in <i>intValue</i> is taken to be the boolean value <b>1</b>, and the integer value <b>0</b> is taken to be the boolean value <b>0</b>.</p>
<p><b>Tcl_NewBooleanObj</b> creates a new Tcl_Obj, stores the boolean value <i>intValue</i> in it, and returns a pointer to the new Tcl_Obj. The new Tcl_Obj has reference count of zero.</p>
<p><b>Tcl_SetBooleanObj</b> accepts <i>objPtr</i>, a pointer to an existing Tcl_Obj, and stores in the Tcl_Obj <i>*objPtr</i> the boolean value <i>intValue</i>. This is a write operation on <i>*objPtr</i>, so <i>objPtr</i> must be unshared. Attempts to write to a shared Tcl_Obj will panic. A successful write of <i>intValue</i> into <i>*objPtr</i> implies the freeing of any former value stored in <i>*objPtr</i>.</p>
<p><b>Tcl_GetBooleanFromObj</b> attempts to retrieve a boolean value from the value stored in <i>*objPtr</i>. If <i>objPtr</i> holds a string value recognized by <b>Tcl_GetBoolean</b>, then the recognized boolean value is written at the address given by <i>intPtr</i>. If <i>objPtr</i> holds any value recognized as a number by Tcl, then if that value is zero a 0 is written at the address given by <i>intPtr</i> and if that value is non-zero a 1 is written at the address given by <i>intPtr</i>. In all cases where a value is written at the address given by <i>intPtr</i>, <b>Tcl_GetBooleanFromObj</b> returns <b>TCL_OK</b>. If the value of <i>objPtr</i> does not meet any of the conditions above, then <b>TCL_ERROR</b> is returned and an error message is left in the interpreter's result unless <i>interp</i> is NULL. <b>Tcl_GetBooleanFromObj</b> may also make changes to the internal fields of <i>*objPtr</i> so that future calls to <b>Tcl_GetBooleanFromObj</b> on the same <i>objPtr</i> can be performed more efficiently.</p>
<p>Note that the routines <b>Tcl_GetBooleanFromObj</b> and <b>Tcl_GetBoolean</b> are not functional equivalents. The set of values for which <b>Tcl_GetBooleanFromObj</b> will return <b>TCL_OK</b> is strictly larger than the set of values for which <b>Tcl_GetBoolean</b> will do the same. For example, the value “5” passed to <b>Tcl_GetBooleanFromObj</b> will lead to a <b>TCL_OK</b> return (and the boolean value 1), while the same value passed to <b>Tcl_GetBoolean</b> will lead to a <b>TCL_ERROR</b> return.</p>
 <h2>SEE ALSO</h2>
<p>Tcl_NewObj, Tcl_IsShared, Tcl_GetBoolean</p>
 <h2>KEYWORDS</h2>
<p>boolean, value</p>

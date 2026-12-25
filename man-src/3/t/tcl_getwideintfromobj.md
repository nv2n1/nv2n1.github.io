---
title: "tcl_getwideintfromobj(3)"
name: "tcl_getwideintfromobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_getwideintfromobj/"
description: "Tcl_NewIntObj, Tcl_NewLongObj, Tcl_NewWideIntObj, Tcl_SetIntObj, Tcl_SetLongObj, Tcl_SetWideIntObj, Tcl_GetIntFromObj, Tcl_GetLongFromObj, Tcl_GetWideIntFromObj, Tcl_NewBignumObj, Tcl_SetBignumObj, Tcl_GetBignumFromObj, Tcl_TakeBignumFromObj – manipulate Tcl values as integers"
---

<p>Tcl_NewIntObj, Tcl_NewLongObj, Tcl_NewWideIntObj, Tcl_SetIntObj, Tcl_SetLongObj, Tcl_SetWideIntObj, Tcl_GetIntFromObj, Tcl_GetLongFromObj, Tcl_GetWideIntFromObj, Tcl_NewBignumObj, Tcl_SetBignumObj, Tcl_GetBignumFromObj, Tcl_TakeBignumFromObj - manipulate Tcl values as integers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Obj *
Tcl_NewIntObj(intValue)
Tcl_Obj *
Tcl_NewLongObj(longValue)
Tcl_Obj *
Tcl_NewWideIntObj(wideValue)
Tcl_SetIntObj(objPtr, intValue)
Tcl_SetLongObj(objPtr, longValue)
Tcl_SetWideIntObj(objPtr, wideValue)
int
Tcl_GetIntFromObj(interp, objPtr, intPtr)
int
Tcl_GetLongFromObj(interp, objPtr, longPtr)
int
Tcl_GetWideIntFromObj(interp, objPtr, widePtr)
#include &lt;tclTomMath.h&gt;
Tcl_Obj *
Tcl_NewBignumObj(bigValue)
Tcl_SetBignumObj(objPtr, bigValue)
int
Tcl_GetBignumFromObj(interp, objPtr, bigValue)
int
Tcl_TakeBignumFromObj(interp, objPtr, bigValue)
int
Tcl_InitBignumFromDouble(interp, doubleValue, bigValue)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int <i>intValue</i> (in)</dt> 
<dd>Integer value used to initialize or set a Tcl value.</dd> 
<dt>long <i>longValue</i> (in)</dt> 
<dd>Long integer value used to initialize or set a Tcl value.</dd> 
<dt>Tcl_WideInt <i>wideValue</i> (in)</dt> 
<dd>Wide integer value used to initialize or set a Tcl value.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in/out)</dt> 
<dd>For <b>Tcl_SetIntObj</b>, <b>Tcl_SetLongObj</b>, <b>Tcl_SetWideIntObj</b>, and <b>Tcl_SetBignumObj</b>, this points to the value in which to store an integral value. For <b>Tcl_GetIntFromObj</b>, <b>Tcl_GetLongFromObj</b>, <b>Tcl_GetWideIntFromObj</b>, <b>Tcl_GetBignumFromObj</b>, and <b>Tcl_TakeBignumFromObj</b>, this refers to the value from which to retrieve an integral value.</dd> 
<dt>Tcl_Interp <i>*interp</i> (in/out)</dt> 
<dd>When non-NULL, an error message is left here when integral value retrieval fails.</dd> 
<dt>int <i>*intPtr</i> (out)</dt> 
<dd>Points to place to store the integer value retrieved from <i>objPtr</i>.</dd> 
<dt>long <i>*longPtr</i> (out)</dt> 
<dd>Points to place to store the long integer value retrieved from <i>objPtr</i>.</dd> 
<dt>Tcl_WideInt <i>*widePtr</i> (out)</dt> 
<dd>Points to place to store the wide integer value retrieved from <i>objPtr</i>.</dd> 
<dt>mp_int <i>*bigValue</i> (in/out)</dt> 
<dd>Points to a multi-precision integer structure declared by the LibTomMath library.</dd> 
<dt>double <i>doubleValue</i> (in)</dt> 
<dd>Double value from which the integer part is determined and used to initialize a multi-precision integer value.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures are used to create, modify, and read Tcl values that hold integral values.</p>
<p>The different routines exist to accommodate different integral types in C with which values might be exchanged. The C integral types for which Tcl provides value exchange routines are <b>int</b>, <b>long int</b>, <b>Tcl_WideInt</b>, and <b>mp_int</b>. The <b>int</b> and <b>long int</b> types are provided by the C language standard. The <b>Tcl_WideInt</b> type is a typedef defined to be whatever signed integral type covers at least the 64-bit integer range (-9223372036854775808 to 9223372036854775807). Depending on the platform and the C compiler, the actual type might be <b>long int</b>, <b>long long int</b>, <b>__int64</b>, or something else. The <b>mp_int</b> type is a multiple-precision integer type defined by the LibTomMath multiple-precision integer library.</p>
<p>The <b>Tcl_NewIntObj</b>, <b>Tcl_NewLongObj</b>, <b>Tcl_NewWideIntObj</b>, and <b>Tcl_NewBignumObj</b> routines each create and return a new Tcl value initialized to the integral value of the argument. The returned Tcl value is unshared.</p>
<p>The <b>Tcl_SetIntObj</b>, <b>Tcl_SetLongObj</b>, <b>Tcl_SetWideIntObj</b>, and <b>Tcl_SetBignumObj</b> routines each set the value of an existing Tcl value pointed to by <i>objPtr</i> to the integral value provided by the other argument. The <i>objPtr</i> argument must point to an unshared Tcl value. Any attempt to set the value of a shared Tcl value violates Tcl's copy-on-write policy. Any existing string representation or internal representation in the unshared Tcl value will be freed as a consequence of setting the new value.</p>
<p>The <b>Tcl_GetIntFromObj</b>, <b>Tcl_GetLongFromObj</b>, <b>Tcl_GetWideIntFromObj</b>, <b>Tcl_GetBignumFromObj</b>, and <b>Tcl_TakeBignumFromObj</b> routines attempt to retrieve an integral value of the appropriate type from the Tcl value <i>objPtr</i>. If the attempt succeeds, then <b>TCL_OK</b> is returned, and the value is written to the storage provided by the caller. The attempt might fail if <i>objPtr</i> does not hold an integral value, or if the value exceeds the range of the target type. If the attempt fails, then <b>TCL_ERROR</b> is returned, and if <i>interp</i> is non-NULL, an error message is left in <i>interp</i>. The <b>Tcl_ObjType</b> of <i>objPtr</i> may be changed to make subsequent calls to the same routine more efficient. Unlike the other functions, <b>Tcl_TakeBignumFromObj</b> may set the content of the Tcl value <i>objPtr</i> to an empty string in the process of retrieving the multiple-precision integer value.</p>
<p>The choice between <b>Tcl_GetBignumFromObj</b> and <b>Tcl_TakeBignumFromObj</b> is governed by how the caller will continue to use <i>objPtr</i>. If after the <b>mp_int</b> value is retrieved from <i>objPtr</i>, the caller will make no more use of <i>objPtr</i>, then using <b>Tcl_TakeBignumFromObj</b> permits Tcl to detect when an unshared <i>objPtr</i> permits the value to be moved instead of copied, which should be more efficient. If anything later in the caller requires <i>objPtr</i> to continue to hold the same value, then <b>Tcl_GetBignumFromObj</b> must be chosen.</p>
<p>The <b>Tcl_InitBignumFromDouble</b> routine is a utility procedure that extracts the integer part of <i>doubleValue</i> and stores that integer value in the <b>mp_int</b> value <i>bigValue</i>.</p> <h2>SEE ALSO</h2>
<p>Tcl_NewObj, Tcl_DecrRefCount, Tcl_IncrRefCount, Tcl_GetObjResult</p> <h2>KEYWORDS</h2>
<p>integer, integer value, integer type, internal representation, value, value type, string representation</p>

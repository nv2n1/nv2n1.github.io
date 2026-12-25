---
title: "tcl_getbytearrayfromobj(3)"
name: "tcl_getbytearrayfromobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_getbytearrayfromobj/"
description: "Tcl_NewByteArrayObj, Tcl_SetByteArrayObj, Tcl_GetByteArrayFromObj, Tcl_SetByteArrayLength – manipulate Tcl values as a arrays of bytes"
---

<p>Tcl_NewByteArrayObj, Tcl_SetByteArrayObj, Tcl_GetByteArrayFromObj, Tcl_SetByteArrayLength – manipulate Tcl values as a arrays of bytes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Obj *
Tcl_NewByteArrayObj(bytes, length)
void
Tcl_SetByteArrayObj(objPtr, bytes, length)
unsigned char *
Tcl_GetByteArrayFromObj(objPtr, lengthPtr)
unsigned char *
Tcl_SetByteArrayLength(objPtr, length)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const unsigned char <i>*bytes</i> (in)</dt> 
<dd>The array of bytes used to initialize or set a byte-array value. May be NULL even if <i>length</i> is non-zero.</dd> 
<dt>int <i>length</i> (in)</dt> 
<dd>The length of the array of bytes. It must be &gt;= 0.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in/out)</dt> 
<dd>For <b>Tcl_SetByteArrayObj</b>, this points to the value to be converted to byte-array type. For <b>Tcl_GetByteArrayFromObj</b> and <b>Tcl_SetByteArrayLength</b>, this points to the value from which to get the byte-array value; if <i>objPtr</i> does not already point to a byte-array value, it will be converted to one.</dd> 
<dt>int <i>*lengthPtr</i> (out)</dt> 
<dd>If non-NULL, filled with the length of the array of bytes in the value.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures are used to create, modify, and read Tcl byte-array values from C code. Byte-array values are typically used to hold the results of binary IO operations or data structures created with the <b>binary</b> command. In Tcl, an array of bytes is not equivalent to a string. Conceptually, a string is an array of Unicode characters, while a byte-array is an array of 8-bit quantities with no implicit meaning. Accessor functions are provided to get the string representation of a byte-array or to convert an arbitrary value to a byte-array. Obtaining the string representation of a byte-array value (by calling <b>Tcl_GetStringFromObj</b>) produces a properly formed UTF-8 sequence with a one-to-one mapping between the bytes in the internal representation and the UTF-8 characters in the string representation.</p>
<p><b>Tcl_NewByteArrayObj</b> and <b>Tcl_SetByteArrayObj</b> will create a new value of byte-array type or modify an existing value to have a byte-array type. Both of these procedures set the value's type to be byte-array and set the value's internal representation to a copy of the array of bytes given by <i>bytes</i>. <b>Tcl_NewByteArrayObj</b> returns a pointer to a newly allocated value with a reference count of zero. <b>Tcl_SetByteArrayObj</b> invalidates any old string representation and, if the value is not already a byte-array value, frees any old internal representation. If <i>bytes</i> is NULL then the new byte array contains arbitrary values.</p>
<p><b>Tcl_GetByteArrayFromObj</b> converts a Tcl value to byte-array type and returns a pointer to the value's new internal representation as an array of bytes. The length of this array is stored in <i>lengthPtr</i> if <i>lengthPtr</i> is non-NULL. The storage for the array of bytes is owned by the value and should not be freed. The contents of the array may be modified by the caller only if the value is not shared and the caller invalidates the string representation.</p>
<p><b>Tcl_SetByteArrayLength</b> converts the Tcl value to byte-array type and changes the length of the value's internal representation as an array of bytes. If <i>length</i> is greater than the space currently allocated for the array, the array is reallocated to the new length; the newly allocated bytes at the end of the array have arbitrary values. If <i>length</i> is less than the space currently allocated for the array, the length of array is reduced to the new length. The return value is a pointer to the value's new array of bytes.</p>
 <h2>SEE ALSO</h2>
<p>Tcl_GetStringFromObj, Tcl_NewObj, Tcl_IncrRefCount, Tcl_DecrRefCount</p>
 <h2>KEYWORDS</h2>
<p>value, binary data, byte array, utf, unicode, internationalization</p>

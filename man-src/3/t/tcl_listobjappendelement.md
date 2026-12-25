---
title: "tcl_listobjappendelement(3)"
name: "tcl_listobjappendelement"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_listobjappendelement/"
description: "Tcl_ListObjAppendList, Tcl_ListObjAppendElement, Tcl_NewListObj, Tcl_SetListObj, Tcl_ListObjGetElements, Tcl_ListObjLength, Tcl_ListObjIndex, Tcl_ListObjReplace – manipulate Tcl values as lists"
---

<p>Tcl_ListObjAppendList, Tcl_ListObjAppendElement, Tcl_NewListObj, Tcl_SetListObj, Tcl_ListObjGetElements, Tcl_ListObjLength, Tcl_ListObjIndex, Tcl_ListObjReplace – manipulate Tcl values as lists</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_ListObjAppendList(interp, listPtr, elemListPtr)
int
Tcl_ListObjAppendElement(interp, listPtr, objPtr)
Tcl_Obj *
Tcl_NewListObj(objc, objv)
Tcl_SetListObj(objPtr, objc, objv)
int
Tcl_ListObjGetElements(interp, listPtr, objcPtr, objvPtr)
int
Tcl_ListObjLength(interp, listPtr, lengthPtr)
int
Tcl_ListObjIndex(interp, listPtr, index, objPtrPtr)
int
Tcl_ListObjReplace(interp, listPtr, first, count, objc, objv)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>If an error occurs while converting a value to be a list value, an error message is left in the interpreter's result value unless <i>interp</i> is NULL.</dd> 
<dt>Tcl_Obj <i>*listPtr</i> (in/out)</dt> 
<dd>Points to the list value to be manipulated. If <i>listPtr</i> does not already point to a list value, an attempt will be made to convert it to one.</dd> 
<dt>Tcl_Obj <i>*elemListPtr</i> (in/out)</dt> 
<dd>For <b>Tcl_ListObjAppendList</b>, this points to a list value containing elements to be appended onto <i>listPtr</i>. Each element of *<i>elemListPtr</i> will become a new element of <i>listPtr</i>. If *<i>elemListPtr</i> is not NULL and does not already point to a list value, an attempt will be made to convert it to one.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in)</dt> 
<dd>For <b>Tcl_ListObjAppendElement</b>, points to the Tcl value that will be appended to <i>listPtr</i>. For <b>Tcl_SetListObj</b>, this points to the Tcl value that will be converted to a list value containing the <i>objc</i> elements of the array referenced by <i>objv</i>.</dd> 
<dt>int <i>*objcPtr</i> (in)</dt> 
<dd>Points to location where <b>Tcl_ListObjGetElements</b> stores the number of element values in <i>listPtr</i>.</dd> 
<dt>Tcl_Obj <i>***objvPtr</i> (out)</dt> 
<dd>A location where <b>Tcl_ListObjGetElements</b> stores a pointer to an array of pointers to the element values of <i>listPtr</i>.</dd> 
<dt>int <i>objc</i> (in)</dt> 
<dd>The number of Tcl values that <b>Tcl_NewListObj</b> will insert into a new list value, and <b>Tcl_ListObjReplace</b> will insert into <i>listPtr</i>. For <b>Tcl_SetListObj</b>, the number of Tcl values to insert into <i>objPtr</i>.</dd> 
<dt>Tcl_Obj *const <i>objv[]</i> (in)</dt> 
<dd>An array of pointers to values. <b>Tcl_NewListObj</b> will insert these values into a new list value and <b>Tcl_ListObjReplace</b> will insert them into an existing <i>listPtr</i>. Each value will become a separate list element.</dd> 
<dt>int <i>*lengthPtr</i> (out)</dt> 
<dd>Points to location where <b>Tcl_ListObjLength</b> stores the length of the list.</dd> 
<dt>int <i>index</i> (in)</dt> 
<dd>Index of the list element that <b>Tcl_ListObjIndex</b> is to return. The first element has index 0.</dd> 
<dt>Tcl_Obj <i>**objPtrPtr</i> (out)</dt> 
<dd>Points to place where <b>Tcl_ListObjIndex</b> is to store a pointer to the resulting list element value.</dd> 
<dt>int <i>first</i> (in)</dt> 
<dd>Index of the starting list element that <b>Tcl_ListObjReplace</b> is to replace. The list's first element has index 0.</dd> 
<dt>int <i>count</i> (in)</dt> 
<dd>The number of elements that <b>Tcl_ListObjReplace</b> is to replace.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Tcl list values have an internal representation that supports the efficient indexing and appending. The procedures described in this man page are used to create, modify, index, and append to Tcl list values from C code.</p>
<p><b>Tcl_ListObjAppendList</b> and <b>Tcl_ListObjAppendElement</b> both add one or more values to the end of the list value referenced by <i>listPtr</i>. <b>Tcl_ListObjAppendList</b> appends each element of the list value referenced by <i>elemListPtr</i> while <b>Tcl_ListObjAppendElement</b> appends the single value referenced by <i>objPtr</i>. Both procedures will convert the value referenced by <i>listPtr</i> to a list value if necessary. If an error occurs during conversion, both procedures return <b>TCL_ERROR</b> and leave an error message in the interpreter's result value if <i>interp</i> is not NULL. Similarly, if <i>elemListPtr</i> does not already refer to a list value, <b>Tcl_ListObjAppendList</b> will attempt to convert it to one and if an error occurs during conversion, will return <b>TCL_ERROR</b> and leave an error message in the interpreter's result value if interp is not NULL. Both procedures invalidate any old string representation of <i>listPtr</i> and, if it was converted to a list value, free any old internal representation. Similarly, <b>Tcl_ListObjAppendList</b> frees any old internal representation of <i>elemListPtr</i> if it converts it to a list value. After appending each element in <i>elemListPtr</i>, <b>Tcl_ListObjAppendList</b> increments the element's reference count since <i>listPtr</i> now also refers to it. For the same reason, <b>Tcl_ListObjAppendElement</b> increments <i>objPtr</i>'s reference count. If no error occurs, the two procedures return <b>TCL_OK</b> after appending the values.</p>
<p><b>Tcl_NewListObj</b> and <b>Tcl_SetListObj</b> create a new value or modify an existing value to hold the <i>objc</i> elements of the array referenced by <i>objv</i> where each element is a pointer to a Tcl value. If <i>objc</i> is less than or equal to zero, they return an empty value. If <i>objv</i> is NULL, the resulting list contains 0 elements, with reserved space in an internal representation for <i>objc</i> more elements (to avoid its reallocation later). The new value's string representation is left invalid. The two procedures increment the reference counts of the elements in <i>objc</i> since the list value now refers to them. The new list value returned by <b>Tcl_NewListObj</b> has reference count zero.</p>
<p><b>Tcl_ListObjGetElements</b> returns a count and a pointer to an array of the elements in a list value. It returns the count by storing it in the address <i>objcPtr</i>. Similarly, it returns the array pointer by storing it in the address <i>objvPtr</i>. The memory pointed to is managed by Tcl and should not be freed or written to by the caller. If the list is empty, 0 is stored at <i>objcPtr</i> and NULL at <i>objvPtr</i>. If <i>listPtr</i> is not already a list value, <b>Tcl_ListObjGetElements</b> will attempt to convert it to one; if the conversion fails, it returns <b>TCL_ERROR</b> and leaves an error message in the interpreter's result value if <i>interp</i> is not NULL. Otherwise it returns <b>TCL_OK</b> after storing the count and array pointer.</p>
<p><b>Tcl_ListObjLength</b> returns the number of elements in the list value referenced by <i>listPtr</i>. It returns this count by storing an integer in the address <i>lengthPtr</i>. If the value is not already a list value, <b>Tcl_ListObjLength</b> will attempt to convert it to one; if the conversion fails, it returns <b>TCL_ERROR</b> and leaves an error message in the interpreter's result value if <i>interp</i> is not NULL. Otherwise it returns <b>TCL_OK</b> after storing the list's length.</p>
<p>The procedure <b>Tcl_ListObjIndex</b> returns a pointer to the value at element <i>index</i> in the list referenced by <i>listPtr</i>. It returns this value by storing a pointer to it in the address <i>objPtrPtr</i>. If <i>listPtr</i> does not already refer to a list value, <b>Tcl_ListObjIndex</b> will attempt to convert it to one; if the conversion fails, it returns <b>TCL_ERROR</b> and leaves an error message in the interpreter's result value if <i>interp</i> is not NULL. If the index is out of range, that is, <i>index</i> is negative or greater than or equal to the number of elements in the list, <b>Tcl_ListObjIndex</b> stores a NULL in <i>objPtrPtr</i> and returns <b>TCL_OK</b>. Otherwise it returns <b>TCL_OK</b> after storing the element's value pointer. The reference count for the list element is not incremented; the caller must do that if it needs to retain a pointer to the element.</p>
<p><b>Tcl_ListObjReplace</b> replaces zero or more elements of the list referenced by <i>listPtr</i> with the <i>objc</i> values in the array referenced by <i>objv</i>. If <i>listPtr</i> does not point to a list value, <b>Tcl_ListObjReplace</b> will attempt to convert it to one; if the conversion fails, it returns <b>TCL_ERROR</b> and leaves an error message in the interpreter's result value if <i>interp</i> is not NULL. Otherwise, it returns <b>TCL_OK</b> after replacing the values. If <i>objv</i> is NULL, no new elements are added. If the argument <i>first</i> is zero or negative, it refers to the first element. If <i>first</i> is greater than or equal to the number of elements in the list, then no elements are deleted; the new elements are appended to the list. <i>count</i> gives the number of elements to replace. If <i>count</i> is zero or negative then no elements are deleted; the new elements are simply inserted before the one designated by <i>first</i>. <b>Tcl_ListObjReplace</b> invalidates <i>listPtr</i>'s old string representation. The reference counts of any elements inserted from <i>objv</i> are incremented since the resulting list now refers to them. Similarly, the reference counts for any replaced values are decremented.</p>
<p>Because <b>Tcl_ListObjReplace</b> combines both element insertion and deletion, it can be used to implement a number of list operations. For example, the following code inserts the <i>objc</i> values referenced by the array of value pointers <i>objv</i> just before the element <i>index</i> of the list referenced by <i>listPtr</i>:</p>
 <pre>result = <b>Tcl_ListObjReplace</b>(interp, listPtr, index, 0,
        objc, objv);</pre> <p>Similarly, the following code appends the <i>objc</i> values referenced by the array <i>objv</i> to the end of the list <i>listPtr</i>:</p>
 <pre>result = <b>Tcl_ListObjLength</b>(interp, listPtr, &amp;length);
if (result == TCL_OK) {
    result = <b>Tcl_ListObjReplace</b>(interp, listPtr, length, 0,
            objc, objv);
}</pre> <p>The <i>count</i> list elements starting at <i>first</i> can be deleted by simply calling <b>Tcl_ListObjReplace</b> with a NULL <i>objvPtr</i>:</p>
 <pre>result = <b>Tcl_ListObjReplace</b>(interp, listPtr, first, count,
        0, NULL);</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_newobj/">Tcl_NewObj</a>(3tcl), <a href="/docs/linux/man/3-tcl_decrrefcount/">Tcl_DecrRefCount</a>(3tcl), <a href="/docs/linux/man/3-tcl_incrrefcount/">Tcl_IncrRefCount</a>(3tcl), <a href="/docs/linux/man/3-tcl_getobjresult/">Tcl_GetObjResult</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>append, index, insert, internal representation, length, list, list value, list type, value, value type, replace, string representation</p>

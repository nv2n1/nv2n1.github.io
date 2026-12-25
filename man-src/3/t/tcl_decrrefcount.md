---
title: "tcl_decrrefcount(3)"
name: "tcl_decrrefcount"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_decrrefcount/"
description: "Tcl_NewObj, Tcl_DuplicateObj, Tcl_IncrRefCount, Tcl_DecrRefCount, Tcl_IsShared, Tcl_InvalidateStringRep – manipulate Tcl values"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_NewObj, Tcl_DuplicateObj, Tcl_IncrRefCount, Tcl_DecrRefCount, Tcl_IsShared, Tcl_InvalidateStringRep - manipulate Tcl values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Obj *
Tcl_NewObj()
Tcl_Obj *
Tcl_DuplicateObj(objPtr)
Tcl_IncrRefCount(objPtr)
Tcl_DecrRefCount(objPtr)
int
Tcl_IsShared(objPtr)
Tcl_InvalidateStringRep(objPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Obj <i>*objPtr</i> (in)</dt> 
<dd>Points to a value; must have been the result of a previous call to <b>Tcl_NewObj</b>. <pre>    </pre> </dd>
</dl> <h2>INTRODUCTION</h2>
<p>This man page presents an overview of Tcl values (called <b>Tcl_Obj</b>s for historical reasons) and how they are used. It also describes generic procedures for managing Tcl values. These procedures are used to create and copy values, and increment and decrement the count of references (pointers) to values. The procedures are used in conjunction with ones that operate on specific types of values such as <b>Tcl_GetIntFromObj</b> and <b>Tcl_ListObjAppendElement</b>. The individual procedures are described along with the data structures they manipulate.</p>
<p>Tcl's <i>dual-ported</i> values provide a general-purpose mechanism for storing and exchanging Tcl values. They largely replace the use of strings in Tcl. For example, they are used to store variable values, command arguments, command results, and scripts. Tcl values behave like strings but also hold an internal representation that can be manipulated more efficiently. For example, a Tcl list is now represented as a value that holds the list's string representation as well as an array of pointers to the values for each list element. Dual-ported values avoid most runtime type conversions. They also improve the speed of many operations since an appropriate representation is immediately available. The compiler itself uses Tcl values to cache the instruction bytecodes resulting from compiling scripts.</p>
<p>The two representations are a cache of each other and are computed lazily. That is, each representation is only computed when necessary, it is computed from the other representation, and, once computed, it is saved. In addition, a change in one representation invalidates the other one. As an example, a Tcl program doing integer calculations can operate directly on a variable's internal machine integer representation without having to constantly convert between integers and strings. Only when it needs a string representing the variable's value, say to print it, will the program regenerate the string representation from the integer. Although values contain an internal representation, their semantics are defined in terms of strings: an up-to-date string can always be obtained, and any change to the value will be reflected in that string when the value's string representation is fetched. Because of this representation invalidation and regeneration, it is dangerous for extension writers to access <b>Tcl_Obj</b> fields directly. It is better to access Tcl_Obj information using procedures like <b>Tcl_GetStringFromObj</b> and <b>Tcl_GetString</b>.</p>
<p>Values are allocated on the heap and are referenced using a pointer to their <b>Tcl_Obj</b> structure. Values are shared as much as possible. This significantly reduces storage requirements because some values such as long lists are very large. Also, most Tcl values are only read and never modified. This is especially true for procedure arguments, which can be shared between the caller and the called procedure. Assignment and argument binding is done by simply assigning a pointer to the value. Reference counting is used to determine when it is safe to reclaim a value's storage.</p>
<p>Tcl values are typed. A value's internal representation is controlled by its type. Several types are predefined in the Tcl core including integer, double, list, and bytecode. Extension writers can extend the set of types by defining their own <b>Tcl_ObjType</b> structs.</p> <h2>THE TCL_OBJ STRUCTURE</h2>
<p>Each Tcl value is represented by a <b>Tcl_Obj</b> structure which is defined as follows.</p>
 <pre>typedef struct Tcl_Obj {
    int <i>refCount</i>;
    char *<i>bytes</i>;
    int <i>length</i>;
    const Tcl_ObjType *<i>typePtr</i>;
    union {
        long <i>longValue</i>;
        double <i>doubleValue</i>;
        void *<i>otherValuePtr</i>;
        Tcl_WideInt <i>wideValue</i>;
        struct {
            void *<i>ptr1</i>;
            void *<i>ptr2</i>;
        } <i>twoPtrValue</i>;
        struct {
            void *<i>ptr</i>;
            unsigned long <i>value</i>;
        } <i>ptrAndLongRep</i>;
    } <i>internalRep</i>;
} <b>Tcl_Obj</b>;</pre> <p>The <i>bytes</i> and the <i>length</i> members together hold a value's UTF-8 string representation, which is a <i>counted string</i> not containing null bytes (UTF-8 null characters should be encoded as a two byte sequence: 192, 128.) <i>bytes</i> points to the first byte of the string representation. The <i>length</i> member gives the number of bytes. The byte array must always have a null byte after the last data byte, at offset <i>length</i>; this allows string representations to be treated as conventional null-terminated C strings. C programs use <b>Tcl_GetStringFromObj</b> and <b>Tcl_GetString</b> to get a value's string representation. If <i>bytes</i> is NULL, the string representation is invalid.</p>
<p>A value's type manages its internal representation. The member <i>typePtr</i> points to the Tcl_ObjType structure that describes the type. If <i>typePtr</i> is NULL, the internal representation is invalid.</p>
<p>The <i>internalRep</i> union member holds a value's internal representation. This is either a (long) integer, a double-precision floating-point number, a pointer to a value containing additional information needed by the value's type to represent the value, a Tcl_WideInt integer, two arbitrary pointers, or a pair made up of an unsigned long integer and a pointer.</p>
<p>The <i>refCount</i> member is used to tell when it is safe to free a value's storage. It holds the count of active references to the value. Maintaining the correct reference count is a key responsibility of extension writers. Reference counting is discussed below in the section <b>STORAGE MANAGEMENT OF VALUES</b>.</p>
<p>Although extension writers can directly access the members of a Tcl_Obj structure, it is much better to use the appropriate procedures and macros. For example, extension writers should never read or update <i>refCount</i> directly; they should use macros such as <b>Tcl_IncrRefCount</b> and <b>Tcl_IsShared</b> instead.</p>
<p>A key property of Tcl values is that they hold two representations. A value typically starts out containing only a string representation: it is untyped and has a NULL <i>typePtr</i>. A value containing an empty string or a copy of a specified string is created using <b>Tcl_NewObj</b> or <b>Tcl_NewStringObj</b> respectively. A value's string value is gotten with <b>Tcl_GetStringFromObj</b> or <b>Tcl_GetString</b> and changed with <b>Tcl_SetStringObj</b>. If the value is later passed to a procedure like <b>Tcl_GetIntFromObj</b> that requires a specific internal representation, the procedure will create one and set the value's <i>typePtr</i>. The internal representation is computed from the string representation. A value's two representations are duals of each other: changes made to one are reflected in the other. For example, <b>Tcl_ListObjReplace</b> will modify a value's internal representation and the next call to <b>Tcl_GetStringFromObj</b> or <b>Tcl_GetString</b> will reflect that change.</p>
<p>Representations are recomputed lazily for efficiency. A change to one representation made by a procedure such as <b>Tcl_ListObjReplace</b> is not reflected immediately in the other representation. Instead, the other representation is marked invalid so that it is only regenerated if it is needed later. Most C programmers never have to be concerned with how this is done and simply use procedures such as <b>Tcl_GetBooleanFromObj</b> or <b>Tcl_ListObjIndex</b>. Programmers that implement their own value types must check for invalid representations and mark representations invalid when necessary. The procedure <b>Tcl_InvalidateStringRep</b> is used to mark a value's string representation invalid and to free any storage associated with the old string representation.</p>
<p>Values usually remain one type over their life, but occasionally a value must be converted from one type to another. For example, a C program might build up a string in a value with repeated calls to <b>Tcl_AppendToObj</b>, and then call <b>Tcl_ListObjIndex</b> to extract a list element from the value. The same value holding the same string value can have several different internal representations at different times. Extension writers can also force a value to be converted from one type to another using the <b>Tcl_ConvertToType</b> procedure. Only programmers that create new value types need to be concerned about how this is done. A procedure defined as part of the value type's implementation creates a new internal representation for a value and changes its <i>typePtr</i>. See the man page for <b>Tcl_RegisterObjType</b> to see how to create a new value type.</p> <h2>EXAMPLE OF THE LIFETIME OF A VALUE</h2>
<p>As an example of the lifetime of a value, consider the following sequence of commands:</p>
 <pre><b>set x 123</b></pre> <p>This assigns to <i>x</i> an untyped value whose <i>bytes</i> member points to <b>123</b> and <i>length</i> member contains 3. The value's <i>typePtr</i> member is NULL.</p>
 <pre><b>puts &quot;x is $x&quot;</b></pre> <p><i>x</i>'s string representation is valid (since <i>bytes</i> is non-NULL) and is fetched for the command.</p>
 <pre><b>incr x</b></pre> <p>The <b>incr</b> command first gets an integer from <i>x</i>'s value by calling <b>Tcl_GetIntFromObj</b>. This procedure checks whether the value is already an integer value. Since it is not, it converts the value by setting the value's internal representation to the integer <b>123</b> and setting the value's <i>typePtr</i> to point to the integer Tcl_ObjType structure. Both representations are now valid. <b>incr</b> increments the value's integer internal representation then invalidates its string representation (by calling <b>Tcl_InvalidateStringRep</b>) since the string representation no longer corresponds to the internal representation.</p>
 <pre><b>puts &quot;x is now $x&quot;</b></pre> <p>The string representation of <i>x</i>'s value is needed and is recomputed. The string representation is now <b>124</b> and both representations are again valid.</p> <h2>STORAGE MANAGEMENT OF VALUES</h2>
<p>Tcl values are allocated on the heap and are shared as much as possible to reduce storage requirements. Reference counting is used to determine when a value is no longer needed and can safely be freed. A value just created by <b>Tcl_NewObj</b> or <b>Tcl_NewStringObj</b> has <i>refCount</i> 0. The macro <b>Tcl_IncrRefCount</b> increments the reference count when a new reference to the value is created. The macro <b>Tcl_DecrRefCount</b> decrements the count when a reference is no longer needed and, if the value's reference count drops to zero, frees its storage. A value shared by different code or data structures has <i>refCount</i> greater than 1. Incrementing a value's reference count ensures that it will not be freed too early or have its value change accidentally.</p>
<p>As an example, the bytecode interpreter shares argument values between calling and called Tcl procedures to avoid having to copy values. It assigns the call's argument values to the procedure's formal parameter variables. In doing so, it calls <b>Tcl_IncrRefCount</b> to increment the reference count of each argument since there is now a new reference to it from the formal parameter. When the called procedure returns, the interpreter calls <b>Tcl_DecrRefCount</b> to decrement each argument's reference count. When a value's reference count drops less than or equal to zero, <b>Tcl_DecrRefCount</b> reclaims its storage. Most command procedures do not have to be concerned about reference counting since they use a value's value immediately and do not retain a pointer to the value after they return. However, if they do retain a pointer to a value in a data structure, they must be careful to increment its reference count since the retained pointer is a new reference.</p>
<p>Command procedures that directly modify values such as those for <b>lappend</b> and <b>linsert</b> must be careful to copy a shared value before changing it. They must first check whether the value is shared by calling <b>Tcl_IsShared</b>. If the value is shared they must copy the value by using <b>Tcl_DuplicateObj</b>; this returns a new duplicate of the original value that has <i>refCount</i> 0. If the value is not shared, the command procedure “owns” the value and can safely modify it directly. For example, the following code appears in the command procedure that implements <b>linsert</b>. This procedure modifies the list value passed to it in <i>objv[1]</i> by inserting <i>objc-3</i> new elements before <i>index</i>.</p>
 <pre>listPtr = objv[1];
if (<b>Tcl_IsShared</b>(listPtr)) {
    listPtr = <b>Tcl_DuplicateObj</b>(listPtr);
}
result = Tcl_ListObjReplace(interp, listPtr, index, 0,
        (objc-3), &amp;(objv[3]));</pre> <p>As another example, <b>incr</b>'s command procedure must check whether the variable's value is shared before incrementing the integer in its internal representation. If it is shared, it needs to duplicate the value in order to avoid accidentally changing values in other data structures.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_converttotype/">Tcl_ConvertToType</a>(3tcl), <a href="/docs/linux/man/3-tcl_getintfromobj/">Tcl_GetIntFromObj</a>(3tcl), <a href="/docs/linux/man/3-tcl_listobjappendelement/">Tcl_ListObjAppendElement</a>(3tcl), <a href="/docs/linux/man/3-tcl_listobjindex/">Tcl_ListObjIndex</a>(3tcl), <a href="/docs/linux/man/3-tcl_listobjreplace/">Tcl_ListObjReplace</a>(3tcl), <a href="/docs/linux/man/3-tcl_registerobjtype/">Tcl_RegisterObjType</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>internal representation, value, value creation, value type, reference counting, string representation, type conversion</p>

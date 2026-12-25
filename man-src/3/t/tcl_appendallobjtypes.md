---
title: "tcl_appendallobjtypes(3)"
name: "tcl_appendallobjtypes"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_appendallobjtypes/"
description: "Tcl_RegisterObjType, Tcl_GetObjType, Tcl_AppendAllObjTypes, Tcl_ConvertToType – manipulate Tcl value types"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_RegisterObjType, Tcl_GetObjType, Tcl_AppendAllObjTypes, Tcl_ConvertToType - manipulate Tcl value types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_RegisterObjType(typePtr)
const Tcl_ObjType *
Tcl_GetObjType(typeName)
int
Tcl_AppendAllObjTypes(interp, objPtr)
int
Tcl_ConvertToType(interp, objPtr, typePtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const Tcl_ObjType <i>*typePtr</i> (in)</dt> 
<dd>Points to the structure containing information about the Tcl value type. This storage must live forever, typically by being statically allocated.</dd> 
<dt>const char <i>*typeName</i> (in)</dt> 
<dd>The name of a Tcl value type that <b>Tcl_GetObjType</b> should look up.</dd> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in)</dt> 
<dd>For <b>Tcl_AppendAllObjTypes</b>, this points to the value onto which it appends the name of each value type as a list element. For <b>Tcl_ConvertToType</b>, this points to a value that must have been the result of a previous call to <b>Tcl_NewObj</b>. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The procedures in this man page manage Tcl value types (sometimes referred to as object types or <b>Tcl_ObjType</b>s for historical reasons). They are used to register new value types, look up types, and force conversions from one type to another.</p>
<p><b>Tcl_RegisterObjType</b> registers a new Tcl value type in the table of all value types that <b>Tcl_GetObjType</b> can look up by name. There are other value types supported by Tcl as well, which Tcl chooses not to register. Extensions can likewise choose to register the value types they create or not. The argument <i>typePtr</i> points to a Tcl_ObjType structure that describes the new type by giving its name and by supplying pointers to four procedures that implement the type. If the type table already contains a type with the same name as in <i>typePtr</i>, it is replaced with the new type. The Tcl_ObjType structure is described in the section <b>THE TCL_OBJTYPE STRUCTURE</b> below.</p>
<p><b>Tcl_GetObjType</b> returns a pointer to the registered Tcl_ObjType with name <i>typeName</i>. It returns NULL if no type with that name is registered.</p>
<p><b>Tcl_AppendAllObjTypes</b> appends the name of each registered value type as a list element onto the Tcl value referenced by <i>objPtr</i>. The return value is <b>TCL_OK</b> unless there was an error converting <i>objPtr</i> to a list value; in that case <b>TCL_ERROR</b> is returned.</p>
<p><b>Tcl_ConvertToType</b> converts a value from one type to another if possible. It creates a new internal representation for <i>objPtr</i> appropriate for the target type <i>typePtr</i> and sets its <i>typePtr</i> member as determined by calling the <i>typePtr-&gt;setFromAnyProc</i> routine. Any internal representation for <i>objPtr</i>'s old type is freed. If an error occurs during conversion, it returns <b>TCL_ERROR</b> and leaves an error message in the result value for <i>interp</i> unless <i>interp</i> is NULL. Otherwise, it returns <b>TCL_OK</b>. Passing a NULL <i>interp</i> allows this procedure to be used as a test whether the conversion can be done (and in fact was done).</p>
<p>In many cases, the <i>typePtr-&gt;setFromAnyProc</i> routine will set <i>objPtr-&gt;typePtr</i> to the argument value <i>typePtr</i>, but that is no longer guaranteed. The <i>setFromAnyProc</i> is free to set the internal representation for <i>objPtr</i> to make use of another related Tcl_ObjType, if it sees fit.</p> <h2>THE TCL_OBJTYPE STRUCTURE</h2>
<p>Extension writers can define new value types by defining four procedures and initializing a Tcl_ObjType structure to describe the type. Extension writers may also pass a pointer to their Tcl_ObjType structure to <b>Tcl_RegisterObjType</b> if they wish to permit other extensions to look up their Tcl_ObjType by name with the <b>Tcl_GetObjType</b> routine. The <b>Tcl_ObjType</b> structure is defined as follows:</p>
 <pre>typedef struct Tcl_ObjType {
    const char *<i>name</i>;
    Tcl_FreeInternalRepProc *<i>freeIntRepProc</i>;
    Tcl_DupInternalRepProc *<i>dupIntRepProc</i>;
    Tcl_UpdateStringProc *<i>updateStringProc</i>;
    Tcl_SetFromAnyProc *<i>setFromAnyProc</i>;
} <b>Tcl_ObjType</b>;</pre> <h3>THE NAME FIELD</h3>
<p>The <i>name</i> member describes the name of the type, e.g. <b>int</b>. When a type is registered, this is the name used by callers of <b>Tcl_GetObjType</b> to lookup the type. For unregistered types, the <i>name</i> field is primarily of value for debugging. The remaining four members are pointers to procedures called by the generic Tcl value code:</p> <h3>THE SETFROMANYPROC FIELD</h3>
<p>The <i>setFromAnyProc</i> member contains the address of a function called to create a valid internal representation from a value's string representation.</p>
 <pre>typedef int <b>Tcl_SetFromAnyProc</b>(
        Tcl_Interp *<i>interp</i>,
        Tcl_Obj *<i>objPtr</i>);</pre> <p>If an internal representation cannot be created from the string, it returns <b>TCL_ERROR</b> and puts a message describing the error in the result value for <i>interp</i> unless <i>interp</i> is NULL. If <i>setFromAnyProc</i> is successful, it stores the new internal representation, sets <i>objPtr</i>'s <i>typePtr</i> member to point to the <b>Tcl_ObjType</b> struct corresponding to the new internal representation, and returns <b>TCL_OK</b>. Before setting the new internal representation, the <i>setFromAnyProc</i> must free any internal representation of <i>objPtr</i>'s old type; it does this by calling the old type's <i>freeIntRepProc</i> if it is not NULL.</p>
<p>As an example, the <i>setFromAnyProc</i> for the built-in Tcl list type gets an up-to-date string representation for <i>objPtr</i> by calling <b>Tcl_GetStringFromObj</b>. It parses the string to verify it is in a valid list format and to obtain each element value in the list, and, if this succeeds, stores the list elements in <i>objPtr</i>'s internal representation and sets <i>objPtr</i>'s <i>typePtr</i> member to point to the list type's Tcl_ObjType structure.</p>
<p>Do not release <i>objPtr</i>'s old internal representation unless you replace it with a new one or reset the <i>typePtr</i> member to NULL.</p>
<p>The <i>setFromAnyProc</i> member may be set to NULL, if the routines making use of the internal representation have no need to derive that internal representation from an arbitrary string value. However, in this case, passing a pointer to the type to <b>Tcl_ConvertToType</b> will lead to a panic, so to avoid this possibility, the type should <i>not</i> be registered.</p> <h3>THE UPDATESTRINGPROC FIELD</h3>
<p>The <i>updateStringProc</i> member contains the address of a function called to create a valid string representation from a value's internal representation.</p>
 <pre>typedef void <b>Tcl_UpdateStringProc</b>(
        Tcl_Obj *<i>objPtr</i>);</pre> <p><i>objPtr</i>'s <i>bytes</i> member is always NULL when it is called. It must always set <i>bytes</i> non-NULL before returning. We require the string representation's byte array to have a null after the last byte, at offset <i>length</i>, and to have no null bytes before that; this allows string representations to be treated as conventional null character-terminated C strings. These restrictions are easily met by using Tcl's internal UTF encoding for the string representation, same as one would do for other Tcl routines accepting string values as arguments. Storage for the byte array must be allocated in the heap by <b>Tcl_Alloc</b> or <b>ckalloc</b>. Note that <i>updateStringProc</i>s must allocate enough storage for the string's bytes and the terminating null byte.</p>
<p>The <i>updateStringProc</i> for Tcl's built-in double type, for example, calls Tcl_PrintDouble to write to a buffer of size TCL_DOUBLE_SPACE, then allocates and copies the string representation to just enough space to hold it. A pointer to the allocated space is stored in the <i>bytes</i> member.</p>
<p>The <i>updateStringProc</i> member may be set to NULL, if the routines making use of the internal representation are written so that the string representation is never invalidated. Failure to meet this obligation will lead to panics or crashes when <b>Tcl_GetStringFromObj</b> or other similar routines ask for the string representation.</p> <h3>THE DUPINTREPPROC FIELD</h3>
<p>The <i>dupIntRepProc</i> member contains the address of a function called to copy an internal representation from one value to another.</p>
 <pre>typedef void <b>Tcl_DupInternalRepProc</b>(
        Tcl_Obj *<i>srcPtr</i>,
        Tcl_Obj *<i>dupPtr</i>);</pre> <p><i>dupPtr</i>'s internal representation is made a copy of <i>srcPtr</i>'s internal representation. Before the call, <i>srcPtr</i>'s internal representation is valid and <i>dupPtr</i>'s is not. <i>srcPtr</i>'s value type determines what copying its internal representation means.</p>
<p>For example, the <i>dupIntRepProc</i> for the Tcl integer type simply copies an integer. The built-in list type's <i>dupIntRepProc</i> uses a far more sophisticated scheme to continue sharing storage as much as it reasonably can.</p> <h3>THE FREEINTREPPROC FIELD</h3>
<p>The <i>freeIntRepProc</i> member contains the address of a function that is called when a value is freed.</p>
 <pre>typedef void <b>Tcl_FreeInternalRepProc</b>(
        Tcl_Obj *<i>objPtr</i>);</pre> <p>The <i>freeIntRepProc</i> function can deallocate the storage for the value's internal representation and do other type-specific processing necessary when a value is freed.</p>
<p>For example, the list type's <i>freeIntRepProc</i> respects the storage sharing scheme established by the <i>dupIntRepProc</i> so that it only frees storage when the last value sharing it is being freed.</p>
<p>The <i>freeIntRepProc</i> member can be set to NULL to indicate that the internal representation does not require freeing. The <i>freeIntRepProc</i> implementation must not access the <i>bytes</i> member of the value, since Tcl makes its own internal uses of that field during value deletion. The defined tasks for the <i>freeIntRepProc</i> have no need to consult the <i>bytes</i> member.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_newobj/">Tcl_NewObj</a>(3tcl), <a href="/docs/linux/man/3-tcl_decrrefcount/">Tcl_DecrRefCount</a>(3tcl), <a href="/docs/linux/man/3-tcl_incrrefcount/">Tcl_IncrRefCount</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>internal representation, value, value type, string representation, type conversion</p>

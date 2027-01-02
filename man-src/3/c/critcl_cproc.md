---
title: "critcl_cproc(3)"
name: "critcl_cproc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_cproc/"
description: "critcl_cproc_types – CriTcl cproc Type Reference"
---

<p>critcl_cproc_types – CriTcl cproc Type Reference</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6</p><p>package require critcl ?3.3.1?</p><p>::critcl::has-resulttype name</p><p>::critcl::resulttype name body ?ctype?</p><p>::critcl::resulttype name = origname</p><p>::critcl::has-argtype name</p><p>::critcl::argtype name body ?ctype? ?ctypefun?</p><p>::critcl::argtype name = origname</p><p>::critcl::argtypesupport name code ?guard?</p><p>::critcl::argtyperelease name code</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>This document is a breakout of the descriptions for the predefined argument- and result-types usable with the <b>critcl::cproc</b> command, as detailed in the reference manpage for the <b>critcl</b> package, plus the information on how to extend the predefined set with custom types. The breakout was made to make this information easier to find (toplevel document vs. having to search the large main reference).</p>
<p>Its intended audience are developers wishing to write Tcl packages with embedded C code.</p> <h2>STANDARD ARGUMENT TYPES</h2>
<p>Before going into the details first a quick overview:</p> <pre>CriTcl type      | C type         | Tcl type  | Notes
---------------- | -------------- | --------- | ------------------------------
Tcl_Interp*      | Tcl_Interp*    | n/a       | <i>Special</i>, only first
---------------- | -------------- | --------- | ------------------------------
Tcl_Obj*         | Tcl_Obj*       | Any       | <i>Read-only</i>
object           |                |           | Alias of <b>Tcl_Obj*</b> above
list             | critcl_list    | List      | <i>Read-only</i>
[], [*]          |                |           | Alias of <b>list</b> above
---------------- | -------------- | --------- | ------------------------------
[N]              |                |           | Restricted <b>list</b>-types.
type[], type[N]  |                |           | Length-limited ([..]), expected
[]type, [N]type  |                |           | element type, or both.
                 |                |           |
                 |                |           | Element types can be all known argument
                 |                |           | types, except for any kind of list.
                 |                |           | IOW multi-dimensional lists are not
                 |                |           | supported.
---------------- | -------------- | --------- | ------------------------------
char*            | const char*    | Any       | <i>Read-only</i>, <i>string rep</i>
pstring          | critcl_pstring | Any       | <i>Read-only</i>
bytes            | critcl_bytes   | ByteArray | <i>Read-only</i>
---------------- | -------------- | --------- | ------------------------------
int              | int            | Int       |
long             | long           | Long      |
wideint          | Tcl_WideInt    | WideInt   |
double           | double         | Double    |
float            | float          | Double    |
---------------- | -------------- | --------- | ------------------------------
X &gt; N            |                |           | For X in <b>int</b> ... <b>float</b> above.
X &gt;= N           |                |           | The C types are as per the base type X.
X &lt; N            |                |           | N, A, B are expected to be constant integer
X &lt;= N           |                |           | numbers for types <b>int</b>, <b>long</b>,
X &gt; A &lt; B        |                |           | and <b>wideint</b>. For types <b>double</b>
etc.             |                |           | and <b>float</b> the N, A, and B can be floating
                 |                |           | point numbers. Multiple restrictions are
                 |                |           | fused as much as possible to yield at most
                 |                |           | both upper and lower limits.
---------------- | -------------- | --------- | ------------------------------
boolean          | int            | Boolean   |
bool             |                |           | Alias of <b>boolean</b> above
---------------- | -------------- | --------- | ------------------------------
channel          | Tcl_Channel    | String    | Assumed to be registered
unshared-channel | Tcl_Channel    | String    | As above, limited to current interpreter
take-channel     | Tcl_Channel    | String    | As above, C code takes ownership
</pre><p>And now the details:</p><dl> 
<dt>Tcl_Interp*</dt> 
<dd><i>Attention</i>: This is a <i>special</i> argument type. It can <i>only</i> be used by the <i>first</i> argument of a function. Any other argument using it will cause critcl to throw an error. <p>When used, the argument will contain a reference to the current interpreter that the function body may use. Furthermore the argument will <i>not</i> be an argument of the Tcl command for the function.</p> <p>This is useful when the function has to do more than simply returning a value. Examples would be setting up error messages on failure, or querying the interpreter for variables and other data.</p> </dd> 
<dt>Tcl_Obj*</dt> 
 
<dt>object</dt> 
<dd>The function takes an argument of type <b>Tcl_Obj*</b>. No argument checking is done. The Tcl level word is passed to the argument as-is. Note that this value must be treated as <i>read-only</i> (except for hidden changes to its intrep, i.e. <i>shimmering</i>).</dd> 
<dt>pstring</dt> 
<dd>The function takes an argument of type <b>critcl_pstring</b> containing the original <b>Tcl_Obj*</b> reference of the Tcl argument, plus the length of the string and a pointer to the character array.</dd>
</dl> <pre>typedef struct critcl_pstring {
    Tcl_Obj*    o;
    const char* s;
    int         len;
} critcl_pstring;
</pre> <dl> 
 
<dd>Note the <i>const</i>. The string is <i>read-only</i>. Any modification can have arbitrary effects, from pulling out the rug under the script because of string value and internal representation not matching anymore, up to crashes anytime later.</dd>
</dl>
<dl> 
<dt>list</dt> 
 
<dt>[]</dt> 
 
<dt>[*]</dt> 
<dd>The function takes an argument of type <b>critcl_list</b> containing the original <b>Tcl_Obj*</b> reference of the Tcl argument, plus the length of the Tcl list and a pointer to the array of the list elements.</dd>
</dl> <pre>typedef struct critcl_list {
    Tcl_Obj*        o;
    Tcl_Obj* const* v;
    int             c;
} critcl_list;
</pre> <dl> 
 
<dd>The Tcl argument must be convertible to <b>List</b>, an error is thrown otherwise. <p>Note the <i>const</i>. The list is <i>read-only</i>. Any modification can have arbitrary effects, from pulling out the rug under the script because of string value and internal representation not matching anymore, up to crashes anytime later.</p> <p>Further note that the system understands a number of more complex syntactical forms which all translate into forms of lists under the hood, as described by the following points.</p> </dd>
</dl>
<dl> 
<dt>[N]</dt> 
<dd>A <i>list</i> type with additional checks limiting the length to <b>N</b>, an integer number greater than zero.</dd> 
<dt>[]type</dt> 
 
<dt>type[]</dt> 
<dd>A <i>list</i> type whose elements all have to be convertible for <i>type</i>. All known types, including user-defined, are allowed, except for <b>list</b> and derivates. In other words, multi-dimensional lists are not supported. <p>The function will take a structure argument of the general form</p> </dd>
</dl> <pre>typedef struct critcl_list_... {
    Tcl_Obj* o;
    int      c;
    (Ctype)* v;
} critcl_list_...;
</pre> <dl> 
 
<dd>where <b>(Ctype)</b> represents the C type for values of type <b>type</b>.</dd>
</dl>
<dl> 
<dt>[N]type</dt> 
 
<dt>type[N]</dt> 
<dd>These are <b>list</b> types combining the elements of</dd>
</dl> <pre>[N]</pre> <dl> 
<dt>and</dt> 

</dl> <pre>[]type</pre> <dl> 
<dt>.</dt> 
<dd> <p>As an example, the specification of</p> </dd>
</dl> <pre>int[3] a</pre> <dl> 
<dt>describes</dt> 
<dd>as a list of exactly 3 elements, all of which have to be of type <b>int</b>. <p>Note that this example can also be written in the more C-like form of</p> </dd>
</dl> <pre>int a[3]</pre> <dl> 
<dt>.</dt> 

</dl>
<dl> 
<dt>bytes</dt> 
<dd>This is the <i>new</i> and usable <b>ByteArray</b> type. <p>The function takes an argument of type <b>critcl_bytes</b> containing the original <b>Tcl_Obj*</b> reference of the Tcl argument, plus the length of the byte array and a pointer to the byte data.</p> </dd>
</dl> <pre>typedef struct critcl_bytes {
    Tcl_Obj*             o;
    const unsigned char* s;
    int                len;
} critcl_list;
</pre> <dl> 
 
<dd>The Tcl argument must be convertible to <b>ByteArray</b>, an error is thrown otherwise. <p>Note the <i>const</i>. The bytes are <i>read-only</i>. Any modification can have arbitrary effects, from pulling out the rug under the script because of string value and internal representation not matching anymore, up to crashes anytime later.</p> </dd>
</dl>
<dl> 
<dt>char*</dt> 
<dd>The function takes an argument of type <b>const char*</b>. The string representation of the Tcl argument is passed in. <p>Note the <i>const</i>. The string is <i>read-only</i>. Any modification can have arbitrary effects, from pulling out the rug under the script because of string value and internal representation not matching anymore, up to crashes anytime later.</p> </dd> 
<dt>double</dt> 
<dd>The function takes an argument of type <b>double</b>. The Tcl argument must be convertible to <b>Double</b>, an error is thrown otherwise.</dd> 
<dt>double &gt; N</dt> 
 
<dt>double &gt;= N</dt> 
 
<dt>double &lt; N</dt> 
 
<dt>double &lt;= N</dt> 
<dd>These are variants of <i>double</i> above, restricting the argument value to the shown relation. An error is thrown for Tcl arguments outside of the specified range. <p>The limiter <i>N</i> has to be a constant floating point value.</p> <p>It is possible to use multiple limiters. For example <i>double &gt; A &gt; B &lt;= C</i>. The system will fuse them to a single upper/lower limit (or both).</p> <p>The system will reject limits describing an empty range of values, or a range containing only a single value.</p> </dd> 
<dt>float</dt> 
<dd>The function takes an argument of type <b>float</b>. The Tcl argument must be convertible to <b>Double</b>, an error is thrown otherwise.</dd> 
<dt>float &gt; N</dt> 
 
<dt>float &gt;= N</dt> 
 
<dt>float &lt; N</dt> 
 
<dt>float &lt;= N</dt> 
<dd>These are variants of <i>float</i> above, restricting the argument value to the shown relation. An error is thrown for Tcl arguments outside of the specified range. <p>The limiter <i>N</i> has to be a constant floating point value.</p> <p>It is possible to use multiple limiters. For example <i>float &gt; A &gt; B &lt;= C</i>. The system will fuse them to a single upper/lower limit (or both).</p> <p>The system will reject limits describing an empty range of values, or a range containing only a single value.</p> </dd> 
<dt>boolean</dt> 
 
<dt>bool</dt> 
<dd>The function takes an argument of type <b>int</b>. The Tcl argument must be convertible to <b>Boolean</b>, an error is thrown otherwise.</dd> 
<dt>channel</dt> 
<dd>The function takes an argument of type <b>Tcl_Channel</b>. The Tcl argument must be convertible to type <b>Channel</b>, an error is thrown otherwise. The channel is further assumed to be <i>already registered</i> with the interpreter.</dd> 
<dt>unshared-channel</dt> 
<dd>This type is an extension of <b>channel</b> above. All of the information above applies. <p>Beyond that the channel must not be shared by multiple interpreters, an error is thrown otherwise.</p> </dd> 
<dt>take-channel</dt> 
<dd>This type is an extension of <b>unshared-channel</b> above. All of the information above applies. <p>Beyond that the code removes the channel from the current interpreter without closing it, and disables all pre-existing event handling for it.</p> <p>With this the function takes full ownership of the channel in question, taking it away from the interpreter invoking it. It is then responsible for the lifecycle of the channel, up to and including closing it.</p> <p>Should the system the function is a part of wish to return control of the channel back to the interpeter it then has to use the result type <b>return-channel</b>. This will undo the registration changes made by this argument type. <i>Note</i> however that the removal of pre-existing event handling done here cannot be undone.</p> <p><i>Attention</i> Removal from the interpreter without closing the channel is effected by incrementing the channel's reference count without providing an interpreter, before decrementing the same for the current interpreter. This leaves the overall reference count intact without causing Tcl to close it when it is removed from the interpreter structures. At this point the channel is effectively a globally-owned part of the system not associated with any interpreter.</p> <p>The complementary result type then runs this sequence in reverse. And if the channel is never returned to Tcl either the function or the system it is a part of have to unregister the global reference when they are done with it.</p> </dd> 
<dt>int</dt> 
<dd>The function takes an argument of type <b>int</b>. The Tcl argument must be convertible to <b>Int</b>, an error is thrown otherwise.</dd> 
<dt>int &gt; N</dt> 
 
<dt>int &gt;= N</dt> 
 
<dt>int &lt; N</dt> 
 
<dt>int &lt;= N</dt> 
<dd>These are variants of <i>int</i> above, restricting the argument value to the shown relation. An error is thrown for Tcl arguments outside of the specified range. <p>The limiter <i>N</i> has to be a constant integer value.</p> <p>It is possible to use multiple limiters. For example <i>int &gt; A &gt; B &lt;= C</i>. The system will fuse them to a single upper/lower limit (or both).</p> <p>The system will reject limits describing an empty range of values, or a range containing only a single value.</p> </dd> 
<dt>long</dt> 
<dd>The function takes an argument of type <b>long int</b>. The Tcl argument must be convertible to <b>Long</b>, an error is thrown otherwise.</dd> 
<dt>long &gt; N</dt> 
 
<dt>long &gt;= N</dt> 
 
<dt>long &lt; N</dt> 
 
<dt>long &lt;= N</dt> 
<dd>These are variants of <i>long</i> above, restricting the argument value to the shown relation. An error is thrown for Tcl arguments outside of the specified range. <p>The limiter <i>N</i> has to be a constant integer value.</p> <p>It is possible to use multiple limiters. For example <i>long &gt; A &gt; B &lt;= C</i>. The system will fuse them to a single upper/lower limit (or both).</p> <p>The system will reject limits describing an empty range of values, or a range containing only a single value.</p> </dd> 
<dt>wideint</dt> 
<dd>The function takes an argument of type <b>Tcl_WideInt</b>. The Tcl argument must be convertible to <b>WideInt</b>, an error is thrown otherwise.</dd> 
<dt>wideint &gt; N</dt> 
 
<dt>wideint &gt;= N</dt> 
 
<dt>wideint &lt; N</dt> 
 
<dt>wideint &lt;= N</dt> 
<dd>These are variants of <i>wideint</i> above, restricting the argument value to the shown relation. An error is thrown for Tcl arguments outside of the specified range. <p>The limiter <i>N</i> has to be a constant integer value.</p> <p>It is possible to use multiple limiters. For example <i>wideint &gt; A &gt; B &lt;= C</i>. The system will fuse them to a single upper/lower limit (or both).</p> <p>The system will reject limits describing an empty range of values, or a range containing only a single value.</p> </dd> 
<dt>void*</dt> 

</dl> <h2>STANDARD RESULT TYPES</h2>
<p>Before going into the details first a quick overview:</p> <pre>CriTcl type    | C type         | Tcl type  | Notes
-------------- | -------------- | --------- | ------------------------------
void           | n/a            | n/a       | Always OK. Body sets result
ok             | int            | n/a       | Result code. Body sets result
-------------- | -------------- | --------- | ------------------------------
int            | int            | Int       |
boolean        |                |           | Alias of <b>int</b> above
bool           |                |           | Alias of <b>int</b> above
long           | long           | Long      |
wideint        | Tcl_WideInt    | WideInt   |
double         | double         | Double    |
float          | float          | Double    |
-------------- | -------------- | --------- | ------------------------------
char*          | char*          | String    | <i>Makes a copy</i>
vstring        |                |           | Alias of <b>char*</b> above
const char*    | const char*    |           | Behavior of <b>char*</b> above
-------------- | -------------- | --------- | ------------------------------
string         |                | String    | Freeable string set directly
               |                |           | <i>No copy is made</i>
dstring        |                |           | Alias of <b>string</b> above
-------------- | -------------- | --------- | ------------------------------
               |                |           | For all below: Null is ERROR
               |                |           | Body has to set any message
Tcl_Obj*       | Tcl_Obj*       | Any       | <i>refcount --</i>
object         |                |           | Alias of <b>Tcl_Obj*</b> above
Tcl_Obj*0      |                | Any       | <i>refcount unchanged</i>
object0        |                |           | Alias of <b>Tcl_Obj*0</b> above
-------------- | -------------- | --------- | ------------------------------
known-channel  | Tcl_Channel    | String    | Assumes to already be registered
new-channel    | Tcl_Channel    | String    | New channel, will be registered
return-channel | Tcl_Channel    | String    | Inversion of take-channel
</pre><p>And now the details:</p><dl> 
<dt>Tcl_Obj*</dt> 
 
<dt>object</dt> 
<dd>If the returned <b>Tcl_Obj*</b> is <b>NULL</b>, the Tcl return code is <b>TCL_ERROR</b> and the function should <i>set an error mesage</i> [https://www.tcl-lang.org/man/tcl/TclLib/SetResult.htm] as the interpreter result. Otherwise, the returned <b>Tcl_Obj*</b> is set as the interpreter result. <p>Note that setting an error message requires the function body to have access to the interpreter the function is running in. See the argument type <b>Tcl_Interp*</b> for the details on how to make that happen.</p> <p>Note further that the returned <b>Tcl_Obj*</b> should have a reference count greater than <b>0</b>. This is because the converter decrements the reference count to release possession after setting the interpreter result. It assumes that the function incremented the reference count of the returned <b>Tcl_Obj*</b>. If a <b>Tcl_Obj*</b> with a reference count of <b>0</b> were returned, the reference count would become <b>1</b> when set as the interpreter result, and immediately thereafter be decremented to <b>0</b> again, causing the memory to be freed. The system is then likely to crash at some point after the return due to reuse of the freed memory.</p> </dd> 
<dt>Tcl_Obj*0</dt> 
 
<dt>object0</dt> 
<dd>Like <b>Tcl_Obj*</b> except that this conversion assumes that the returned value has a reference count of <b>0</b> and <i>does not</i> decrement it. Returning a value whose reference count is greater than <b>0</b> is therefore likely to cause a memory leak. <p>Note that setting an error message requires the function body to have access to the interpreter the function is running in. See the argument type <b>Tcl_Interp*</b> for the details on how to make that happen.</p> </dd> 
<dt>new-channel</dt> 
<dd>A <b>String</b> Tcl_Obj holding the name of the returned <b>Tcl_Channel</b> is set as the interpreter result. The channel is further assumed to be <i>new</i>, and therefore registered with the interpreter to make it known.</dd> 
<dt>known-channel</dt> 
<dd>A <b>String</b> Tcl_Obj holding the name of the returned <b>Tcl_Channel</b> is set as the interpreter result. The channel is further assumed to be <i>already registered</i> with the interpreter.</dd> 
<dt>return-channel</dt> 
<dd>This type is a variant of <b>new-channel</b> above. It varies slightly from it in the registration sequence to be properly complementary to the argument type <b>take-channel</b>. A <b>String</b> Tcl_Obj holding the name of the returned <b>Tcl_Channel</b> is set as the interpreter result. The channel is further assumed to be <i>new</i>, and therefore registered with the interpreter to make it known.</dd> 
<dt>char*</dt> 
 
<dt>vstring</dt> 
<dd>A <b>String</b> Tcl_Obj holding a <i>copy</i> of the returned <b>char*</b> is set as the interpreter result. If the value is allocated then the function itself and the extension it is a part of are responsible for releasing the memory when the data is not in use any longer.</dd> 
<dt>const char*</dt> 
<dd>Like <b>char*</b> above, except that the returned string is <b>const</b>-qualified.</dd> 
<dt>string</dt> 
 
<dt>dstring</dt> 
<dd>The returned <b>char*</b> is directly set as the interpreter result <i>without making a copy</i>. Therefore it must be dynamically allocated via <b>Tcl_Alloc</b>. Release happens automatically when the Interpreter finds that the value is not required any longer.</dd> 
<dt>double</dt> 
 
<dt>float</dt> 
<dd>The returned <b>double</b> or <b>float</b> is converted to a <b>Double</b> Tcl_Obj and set as the interpreter result.</dd> 
<dt>boolean</dt> 
 
<dt>bool</dt> 
<dd>The returned <b>int</b> value is converted to an <b>Int</b> Tcl_Obj and set as the interpreter result.</dd> 
<dt>int</dt> 
<dd>The returned <b>int</b> value is converted to an <b>Int</b> Tcl_Obj and set as the interpreter result.</dd> 
<dt>long</dt> 
<dd>The returned <b>long int</b> value is converted to a <b>Long</b> Tcl_Obj and set as the interpreter result.</dd> 
<dt>wideint</dt> 
<dd>The returned <b>Tcl_WideInt</b> value is converted to a <b>WideInt</b> Tcl_Obj and set as the interpreter result.</dd> 
<dt>ok</dt> 
<dd>The returned <b>int</b> value becomes the Tcl return code. The interpreter result is left untouched and can be set by the function if desired. Note that doing this requires the function body to have access to the interpreter the function is running in. See the argument type <b>Tcl_Interp*</b> for the details on how to make that happen.</dd> 
<dt>void</dt> 
<dd>The function does not return a value. The interpreter result is left untouched and can be set by the function if desired.</dd>
</dl> <h2>ADVANCED: ADDING TYPES</h2>
<p>While the <b>critcl::cproc</b> command understands the most common C types (as per the previous 2 sections), sometimes this is not enough.</p>
<p>To get around this limitation the commands in this section enable users of <b>critcl</b> to extend the set of argument and result types understood by <b>critcl::cproc</b>. In other words, they allow them to define their own, custom, types.</p>
<dl> 
<dt><b>::critcl::has-resulttype</b> <i>name</i></dt> 
<dd>This command tests if the named result-type is known or not. It returns a boolean value, <b>true</b> if the type is known and <b>false</b> otherwise.</dd> 
<dt><b>::critcl::resulttype</b> <i>name</i> <i>body</i> ?<i>ctype</i>?</dt> 
<dd>This command defines the result type <i>name</i>, and associates it with the C code doing the conversion (<i>body</i>) from C to Tcl. The C return type of the associated function, also the C type of the result variable, is <i>ctype</i>. This type defaults to <i>name</i> if it is not specified. <p>If <i>name</i> is already declared an error is thrown. <i>Attention!</i> The standard result type <b>void</b> is special as it has no accompanying result variable. This cannot be expressed by this extension command.</p> <p>The <i>body</i>'s responsibility is the conversion of the functions result into a Tcl result and a Tcl status. The first has to be set into the interpreter we are in, and the second has to be returned.</p> <p>The C code of <i>body</i> is guaranteed to be called last in the wrapper around the actual implementation of the <b>cproc</b> in question and has access to the following environment:</p> </dd>
</dl> <dl> 
<dt><b>interp</b></dt> 
<dd>A Tcl_Interp* typed C variable referencing the interpreter the result has to be stored into.</dd> 
<dt><b>rv</b></dt> 
<dd>The C variable holding the result to convert, of type <i>ctype</i>.</dd>
<dd>As examples here are the definitions of two standard result types:</dd></dl> <pre>    resulttype int {
	Tcl_SetObjResult(interp, Tcl_NewIntObj(rv));
	return TCL_OK;
    }
    resulttype ok {
	/* interp result must be set by cproc body */
	return rv;
    } int
</pre> <dl> 
<dt><b>::critcl::resulttype</b> <i>name</i> <b>=</b> <i>origname</i></dt> 
<dd>This form of the <b>resulttype</b> command declares <i>name</i> as an alias of result type <i>origname</i>, which has to be defined already. If this is not the case an error is thrown.</dd> 
<dt><b>::critcl::has-argtype</b> <i>name</i></dt> 
<dd>This command tests if the named argument-type is known or not. It returns a boolean value, <b>true</b> if the type is known and <b>false</b> otherwise.</dd> 
<dt><b>::critcl::argtype</b> <i>name</i> <i>body</i> ?<i>ctype</i>? ?<i>ctypefun</i>?</dt> 
<dd>This command defines the argument type <i>name</i>, and associates it with the C code doing the conversion (<i>body</i>) from Tcl to C. <i>ctype</i> is the C type of the variable to hold the conversion result and <i>ctypefun</i> is the type of the function argument itself. Both types default to <i>name</i> if they are the empty string or are not provided. <p>If <i>name</i> is already declared an error is thrown.</p> <p><i>body</i> is a C code fragment that converts a Tcl_Obj* into a C value which is stored in a helper variable in the underlying function.</p> <p><i>body</i> is called inside its own code block to isolate local variables, and the following items are in scope:</p> </dd>
</dl> <dl> 
<dt><b>interp</b></dt> 
<dd>A variable of type <b>Tcl_Interp*</b> which is the interpreter the code is running in.</dd> 
<dt><b>@@</b></dt> 
<dd>A placeholder for an expression that evaluates to the <b>Tcl_Obj*</b> to convert.</dd> 
<dt><b>@A</b></dt> 
<dd>A placeholder for the name of the variable to store the converted argument into.</dd>
<dd>As examples, here are the definitions of two standard argument types:</dd></dl> <pre>    argtype int {
	if (Tcl_GetIntFromObj(interp, @@, &amp;@A) != TCL_OK) return TCL_ERROR;
    }
    argtype float {
	double t;
	if (Tcl_GetDoubleFromObj(interp, @@, &amp;t) != TCL_OK) return TCL_ERROR;
	@A = (float) t;
    }
</pre> <dl> 
<dt><b>::critcl::argtype</b> <i>name</i> <b>=</b> <i>origname</i></dt> 
<dd>This form of the <b>argtype</b> command declares <i>name</i> as an alias of argument type <i>origname</i>, which has to be defined already. If this is not the case an error is thrown.</dd> 
<dt><b>::critcl::argtypesupport</b> <i>name</i> <i>code</i> ?<i>guard</i>?</dt> 
<dd>This command defines a C code fragment for the already defined argument type <i>name</i> which is inserted before all functions using that type. Its purpose is the definition of any supporting C types needed by the argument type. If the type is used by many functions the system ensures that only the first of the multiple insertions of the code fragment is active, and the others disabled. The guard identifier is normally derived from <i>name</i>, but can also be set explicitly, via <i>guard</i>. This latter allows different custom types to share a common support structure without having to perform their own guarding.</dd> 
<dt><b>::critcl::argtyperelease</b> <i>name</i> <i>code</i></dt> 
<dd>This command defines a C code fragment for the already defined argument type <i>name</i> which is inserted whenever the worker function of a <b>critcl::cproc</b> returns to the shim. It is the responsibility of this fragment to unconditionally release any resources the <b>critcl::argtype</b> conversion code allocated. An example of this are the <i>variadic</i> types for the support of the special, variadic <i>args</i> argument to <b>critcl::cproc</b>'s. They allocate a C array for the collected arguments which has to be released when the worker returns. This command defines the C code for doing that.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The examples shown here have been drawn from the section &quot;Embedding C&quot; in the document about <i>Using CriTcl</i>. Please see that document for many more examples.</p> <h3>A SIMPLE PROCEDURE</h3>
<p>Starting simple, let us assume that the Tcl code in question is something like</p> <pre>    proc math {x y z} {
        return [expr {(sin($x)*rand())/$y**log($z)}]
    }
</pre><p>with the expression pretending to be something very complex and slow. Converting this to C we get:</p><pre>    critcl::cproc math {double x double y double z} double {
        double up   = rand () * sin (x);
        double down = pow(y, log (z));
        return up/down;
    }
</pre><p>Notable about this translation:</p><dl> 
<dt>[1]</dt> 
<dd>All the arguments got type information added to them, here &quot;double&quot;. Like in C the type precedes the argument name. Other than that it is pretty much a Tcl dictionary, with keys and values swapped.</dd> 
<dt>[2]</dt> 
<dd>We now also have to declare the type of the result, here &quot;double&quot;, again.</dd> 
<dt>[3]</dt> 
<dd>The reference manpage lists all the legal C types supported as arguments and results.</dd>
</dl>
<p>While the above example was based on type <b>double</b> for both arguments and result we have a number of additional types in the same category, i.e. simple types. These are:</p> <pre>CriTcl type | C type         | Tcl type  | Notes
----------- | -------------- | --------- | ------------------------------
bool        |                |           | Alias of <b>boolean</b> below
boolean     | int            | Boolean   |
double      | double         | Double    |
float       | float          | Double    |
int         | int            | Int       |
long        | long           | Long      |
wideint     | Tcl_WideInt    | WideInt   |
</pre> <p>A slightly advanced form of these simple types are a limited set of constraints on the argument value. Note that <b>bool</b> and alias do not support this.</p> <pre>    critcl::cproc sqrt {{double &gt;= 0} x} double {
        return sqrt(x);
    }
</pre> <p>In the example above CriTcl's argument handling will reject calling the command with a negative number, without ever invoking the C code.</p>
<p>These constraints are called <i>limited</i> because only <b>0</b> and <b>1</b> can be used as the borders, although all the operators <b>&lt;</b>, <b>&lt;=</b>, <b>&gt;</b>, and <b>&gt;=</b> are possible. It is also not possible to combine restrictions.</p> <h3>MORE BUILTIN TYPES: STRINGS</h3>
<p>Given that &quot;Everything is a String&quot; is a slogan of Tcl the ability of <b>cproc</b>s to receive strings as arguments, and return them as results is quite important.</p>
<p>We actually have a variety of builtin string types, all alike, yet different.</p>
<p>For arguments we have:</p> <pre>CriTcl type | C type         | Tcl type  | Notes
----------- | -------------- | --------- | ------------------------------
char*       | const char*    | Any       | <i>Read-only</i>, <i>string rep</i>
pstring     | critcl_pstring | Any       | <i>Read-only</i>
bytes       | critcl_bytes   | ByteArray | <i>Read-only</i>
</pre><p>In C</p><pre>    critcl::cproc takeStrings {
        char*   cstring
	pstring pstring
	bytes   barray
    } void {
        printf (&quot;len %d = %s\n&quot;, strlen(cstring), cstring);
	printf (&quot;len %d = %s\n&quot;, pstring.len, pstring.s);
	printf (&quot;len %d = %s\n&quot;, barray.len, barray.s);
        return; // void result, no result
    }
</pre><p>Notable about the above:</p><dl> 
<dt>[1]</dt> 
<dd>The <b>cstring</b> is a plain <b>const char*</b>. It <i>points directly</i> into the <b>Tcl_Obj*</b> holding the argument in the script.</dd> 
<dt>[2]</dt> 
<dd>The <b>pstring</b> is a slight extension to that. The value is actually a structure containing the string pointer like <b>cstring</b> (field <b>.s</b>), the length of the string (field <b>.len</b>), and a pointer to the <b>Tcl_Obj*</b> these came from.</dd> 
<dt>[3]</dt> 
<dd>The last, <b>barray</b> is like <b>pstring</b>, however it has ensured that the <b>Tcl_Obj*</b> is a Tcl ByteArray, i.e. binary data.</dd>
</dl>
<p>Treat all of them as <i>Read Only</i>. Do not modify ever.</p>
<p>On the other side, string results, we have:</p> <pre>CriTcl type   | C type         | Tcl type  | Notes
------------- | -------------- | --------- | ------------------------------
char*         | char*          | String    | <i>Makes a copy</i>
vstring       |                |           | Alias of <b>char*</b> above
const char*   | const char*    |           | Behavior of <b>char*</b> above
------------- | -------------- | --------- | ------------------------------
string        | char*          | String    | Freeable string set directly
              |                |           | <i>No copy is made</i>
dstring       |                |           | Alias of <b>string</b> above
</pre> <pre>    critcl::cproc returnCString {} char* {
        return &quot;a string&quot;;
    }
    critcl::cproc returnString {} string {
        char* str = Tcl_Alloc (200);
	sprintf (str, &quot;hello world&quot;);
        return str;
    }
</pre><p>Notable about the above:</p><dl> 
<dt>[1]</dt> 
<dd>The type <b>char*</b> is best used for static strings, or strings in some kind fixed buffer. <p>CriTcl's translation layer makes a copy of it for the result of the command. While it is possible to return heap-allocated strings it is the C code who is responsible for freeing such at some point. If that is not done they will leak.</p> </dd> 
<dt>[2]</dt> 
<dd>The type <b>string</b> on the other hand is exactly for returning strings allocated with <b>Tcl_Alloc</b> and associates. <p>For these the translation layer makes no copy at all, and sets them directly as the result of the command. A <i>very important effect</i> of this is that the ownership of the string pointer moves from the function to Tcl.</p> <p><i>Tcl</i> will release the allocated memory when it does not need it any longer. The C code has no say in that.</p> </dd>
</dl> <h3>CUSTOM TYPES, INTRODUCTION</h3>
<p>When writing bindings to external libraries <b>critcl::cproc</b> is usually the most convenient way of writing the lower layers. This is however hampered by the fact that critcl on its own only supports a few standard (arguably the most import) standard types, whereas the functions we wish to bind most certainly will use much more, specific to the library's function.</p>
<p>The critcl commands <b>argtype</b>, <b>resulttype</b> and their adjuncts are provided to help here, by allowing a developer to extend critcl's type system with custom conversions.</p>
<p>This and the three following sections will demonstrate this, from trivial to complex.</p>
<p>The most trivial use is to create types which are aliases of existing types, standard or other. As an alias it simply copies and uses the conversion code from the referenced types.</p>
<p>Our example is pulled from an incomplete project of mine, a binding to <i>Jeffrey Kegler</i>'s <i>libmarpa</i> library managing Earley parsers. Several custom types simply reflect the typedef's done by the library, to make the <b>critcl::cproc</b>s as self-documenting as the underlying library functions themselves.</p> <pre>    critcl::argtype Marpa_Symbol_ID     = int
    critcl::argtype Marpa_Rule_ID       = int
    critcl::argtype Marpa_Rule_Int      = int
    critcl::argtype Marpa_Rank          = int
    critcl::argtype Marpa_Earleme       = int
    critcl::argtype Marpa_Earley_Set_ID = int
    ...
    method sym-rank: proc {
        Marpa_Symbol_ID sym
        Marpa_Rank      rank
    } Marpa_Rank {
        return marpa_g_symbol_rank_set (instance-&gt;grammar, sym, rank);
    }
    ...
</pre> <h3>CUSTOM TYPES, SEMI-TRIVIAL</h3>
<p>A more involved custom argument type would be to map from Tcl strings to some internal representation, like an integer code.</p>
<p>The first example is taken from the <b>tclyaml</b> package, a binding to the <b>libyaml</b> library. In a few places we have to map readable names for block styles, scalar styles, etc. to the internal enumeration.</p> <pre>    critcl::argtype yaml_sequence_style_t {
        if (!encode_sequence_style (interp, @@, &amp;@A)) return TCL_ERROR;
    }
    ...
    critcl::ccode {
        static const char* ty_block_style_names [] = {
            &quot;any&quot;, &quot;block&quot;, &quot;flow&quot;, NULL
        };
        static int
        encode_sequence_style (Tcl_Interp* interp, Tcl_Obj* style,
                               yaml_sequence_style_t* estyle)
        {
            int value;
            if (Tcl_GetIndexFromObj (interp, style, ty_block_style_names,
                                     &quot;sequence style&quot;, 0, &amp;value) != TCL_OK) {
                return 0;
            }
            *estyle = value;
            return 1;
        }
    }
    ...
    method sequence_start proc {
        pstring anchor
        pstring tag
        int implicit
        yaml_sequence_style_t style
    } ok {
        /* Syntax: &lt;instance&gt; seq_start &lt;anchor&gt; &lt;tag&gt; &lt;implicit&gt; &lt;style&gt; */
        ...
    }
    ...
</pre><p>It should be noted that this code precedes the advent of the supporting generator package <b>critcl::emap</b>. using the generator the definition of the mapping becomes much simpler:</p><pre>    critcl::emap::def yaml_sequence_style_t {
        any   0
        block 1
        flow  2
    }
</pre><p>Note that the generator will not only provide the conversions, but also define the argument and result types needed for their use by <b>critcl::cproc</b>. Another example of such a semi-trivial argument type can be found in the <b>CRIMP</b> package, which defines a <b>Tcl_ObjType</b> for <i>image</i> values. This not only provides a basic argument type for any image, but also derived types which check that the image has a specific format. Here we see for the first time non-integer arguments, and the need to define the C types used for variables holding the C level value, and the type of function parameters (Due to C promotion rules we may need different types).</p><pre>    critcl::argtype image {
        if (crimp_get_image_from_obj (interp, @@, &amp;@A) != TCL_OK) {
            return TCL_ERROR;
        }
    } crimp_image* crimp_image*
    ...
        set map [list &lt;&lt;type&gt;&gt; $type]
        critcl::argtype image_$type [string map $map {
            if (crimp_get_image_from_obj (interp, @@, &amp;@A) != TCL_OK) {
                return TCL_ERROR;
            }
            if (@A-&gt;itype != crimp_imagetype_find (&quot;crimp::image::&lt;&lt;type&gt;&gt;&quot;)) {
                Tcl_SetObjResult (interp,
                                  Tcl_NewStringObj (&quot;expected image type &lt;&lt;type&gt;&gt;&quot;,
                                                    -1));
                return TCL_ERROR;
            }
        }] crimp_image* crimp_image*
    ...
</pre> <h3>CUSTOM TYPES, SUPPORT STRUCTURES</h3>
<p>The adjunct command <b>critcl::argtypesupport</b> is for when the conversion needs additional definitions, for example a helper structure.</p>
<p>An example of this can be found among the standard types of critcl itself, the <b>pstring</b> type. This type provides the C function with not only the string pointer, but also the string length, and the <b>Tcl_Obj*</b> this data came from. As <b>critcl::cproc</b>'s calling conventions allow us only one argument for the data of the parameter a structure is needed to convey these three pieces of information.</p>
<p>Thus the argument type is defined as</p> <pre>    critcl::argtype pstring {
        @A.s = Tcl_GetStringFromObj(@@, &amp;(@A.len));
        @A.o = @@;
    } critcl_pstring critcl_pstring
    critcl::argtypesupport pstring {
        typedef struct critcl_pstring {
            Tcl_Obj*    o;
            const char* s;
            int         len;
        } critcl_pstring;
    }
</pre> <p>In the case of such a structure being large we may wish to allocate it on the heap instead of having it taking space on the stack. If we do that we need another adjunct command, <b>critcl::argtyperelease</b>. This command specifies the code required to release dynamically allocated resources when the worker function returns, before the shim returns to the caller in Tcl. To keep things simple our example is synthetic, a modification of <b>pstring</b> above, to demonstrate the technique. An actual, but more complex example is the code to support the variadic <i>args</i> argument of <b>critcl::cproc</b>.</p> <pre>    critcl::argtype pstring {
        @A = (critcl_pstring*) ckalloc(sizeof(critcl_pstring));
        @A-&gt;s = Tcl_GetStringFromObj(@@, &amp;(@A-&gt;len));
        @A-&gt;o = @@;
    } critcl_pstring* critcl_pstring*
    critcl::argtypesupport pstring {
        typedef struct critcl_pstring {
            Tcl_Obj*    o;
            const char* s;
            int         len;
        } critcl_pstring;
    }
    critcl::argtyperelease pstring {
        ckfree ((char*)) @A);
    }
</pre><p>Note, the above example shows only the most simple case of an allocated argument, with a conversion that cannot fail (namely, string retrieval). If the conversion can fail then either the allocation has to be defered to happen only on successful conversion, or the conversion code has to release the allocated memory itself in the failure path, because it will never reach the code defined via <b>critcl::argtyperelease</b> in that case.</p><h3>CUSTOM TYPES, RESULTS</h3>
<p>All of the previous sections dealt with argument conversions, i.e. going from Tcl into C. Custom result types are for the reverse direction, from C to Tcl. This is usually easier, as most of the time errors should not be possible. Supporting structures, or allocating them on the heap are not really required and therefore not supported.</p>
<p>The example of a result type shown below was pulled from <b>KineTcl</b>. It is a variant of the builtin result type <b>Tcl_Obj*</b>, aka <b>object</b>. The builtin conversion assumes that the object returned by the function has a refcount of 1 (or higher), with the function having held the reference, and releases that reference after placing the value into the interp result. The conversion below on the other hand assumes that the value has a refcount of 0 and thus that decrementing it is forbidden, lest it be released much to early, and crashing the system.</p> <pre>    critcl::resulttype KTcl_Obj* {
        if (rv == NULL) { return TCL_ERROR; }
        Tcl_SetObjResult(interp, rv);
        /* No refcount adjustment */
        return TCL_OK;
    } Tcl_Obj*
</pre><p>This type of definition is also found in <b>Marpa</b> and recent hacking hacking on <b>CRIMP</b> introduced it there as well. Which is why this definition became a builtin type starting with version 3.1.16, under the names <b>Tcl_Obj*0</b> and <b>object0</b>.</p><p>Going back to errors and their handling, of course, if a function we are wrapping signals them in-band, then the conversion of such results has to deal with that. This happens for example in <b>KineTcl</b>, where we find</p> <pre>    critcl::resulttype XnStatus {
        if (rv != XN_STATUS_OK) {
            Tcl_AppendResult (interp, xnGetStatusString (rv), NULL);
            return TCL_ERROR;
        }
        return TCL_OK;
    }
    critcl::resulttype XnDepthPixel {
        if (rv == ((XnDepthPixel) -1)) {
            Tcl_AppendResult (interp,
                              &quot;Inheritance error: Not a depth generator&quot;,
                              NULL);
            return TCL_ERROR;
        }
        Tcl_SetObjResult (interp, Tcl_NewIntObj (rv));
        return TCL_OK;
    }
</pre> <h2>AUTHORS</h2>
<p>Jean Claude Wippler, Steve Landers, Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report them at <i>https://github.com/andreas-kupries/critcl/issues</i>. Ideas for enhancements you may have for either package, application, and/or the documentation are also very welcome and should be reported at <i>https://github.com/andreas-kupries/critcl/issues</i> as well.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, calling C code from Tcl, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jean-Claude Wippler
Copyright (c) Steve Landers
Copyright (c) 2011-2024 Andreas Kupries
</pre>

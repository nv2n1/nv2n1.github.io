---
title: "tcl_parseargsobjv(3)"
name: "tcl_parseargsobjv"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_parseargsobjv/"
description: "Tcl_ParseArgsObjv – parse arguments according to a tabular description"
---

<p>Tcl_ParseArgsObjv – parse arguments according to a tabular description</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_ParseArgsObjv(interp, argTable, objcPtr, objv, remObjv)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (out)</dt> 
<dd>Where to store error messages.</dd> 
<dt>const Tcl_ArgvInfo <i>*argTable</i> (in)</dt> 
<dd>Pointer to array of option descriptors.</dd> 
<dt>int <i>*objcPtr</i> (in/out)</dt> 
<dd>A pointer to variable holding number of arguments in <i>objv</i>. Will be modified to hold number of arguments left in the unprocessed argument list stored in <i>remObjv</i>.</dd> 
<dt>Tcl_Obj *const <i>*objv</i> (in)</dt> 
<dd>The array of arguments to be parsed.</dd> 
<dt>Tcl_Obj <i>***remObjv</i> (out)</dt> 
<dd>Pointer to a variable that will hold the array of unprocessed arguments. Should be NULL if no return of unprocessed arguments is required. If <i>objcPtr</i> is updated to a non-zero value, the array returned through this must be deallocated using <b>ckfree</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Tcl_ParseArgsObjv</b> function provides a system for parsing argument lists of the form “<b>-someName </b><i>someValue</i> ...”. Such argument lists are commonly found both in the arguments to a program and in the arguments to an individual Tcl command. This parser assumes that the order of the arguments does not matter, other than in so far as later copies of a duplicated option overriding earlier ones.</p>
<p>The argument array is described by the <i>objcPtr</i> and <i>objv</i> parameters, and an array of unprocessed arguments is returned through the <i>objcPtr</i> and <i>remObjv</i> parameters; if no return of unprocessed arguments is desired, the <i>remObjv</i> parameter should be NULL. If any problems happen, including if the “generate help” option is selected, an error message is left in the interpreter result and TCL_ERROR is returned. Otherwise, the interpreter result is left unchanged and TCL_OK is returned.</p>
<p>The collection of arguments to be parsed is described by the <i>argTable</i> parameter. This points to a table of descriptor structures that is terminated by an entry with the <i>type</i> field set to TCL_ARGV_END. As convenience, the following prototypical entries are provided:</p>
<dl> 
<dt><b>TCL_ARGV_AUTO_HELP</b></dt> 
<dd>Enables the argument processor to provide help when passed the argument “<b>-help</b>”.</dd> 
<dt><b>TCL_ARGV_AUTO_REST</b></dt> 
<dd>Instructs the argument processor that arguments after “<b>--</b>” are to be unprocessed.</dd> 
<dt><b>TCL_ARGV_TABLE_END</b></dt> 
<dd>Marks the end of the table of argument descriptors.</dd>
</dl> <h3>ARGUMENT DESCRIPTOR ENTRIES</h3>
<p>Each entry of the argument descriptor table must be a structure of type <b>Tcl_ArgvInfo</b>. The structure is defined as this:</p>
 <pre>typedef struct {
    int <i>type</i>;
    const char *<i>keyStr</i>;
    void *<i>srcPtr</i>;
    void *<i>dstPtr</i>;
    const char *<i>helpStr</i>;
    ClientData <i>clientData</i>;
} <b>Tcl_ArgvInfo</b>;</pre> <p>The <i>keyStr</i> field contains the name of the option; by convention, this will normally begin with a “<b>-</b>” character. The <i>type</i>, <i>srcPtr</i>, <i>dstPtr</i> and <i>clientData</i> fields describe the interpretation of the value of the argument, as described below. The <i>helpStr</i> field gives some text that is used to provide help to users when they request it.</p>
<p>As noted above, the <i>type</i> field is used to describe the interpretation of the argument's value. The following values are acceptable values for <i>type</i>:</p>
<dl> 
<dt><b>TCL_ARGV_CONSTANT</b></dt> 
<dd>The argument does not take any following value argument. If this argument is present, the (integer) value of the <i>srcPtr</i> field is copied to the variable pointed to by the <i>dstPtr</i> field. The <i>clientData</i> field is ignored.</dd> 
<dt><b>TCL_ARGV_END</b></dt> 
<dd>This value marks the end of all option descriptors in the table. All other fields are ignored.</dd> 
<dt><b>TCL_ARGV_FLOAT</b></dt> 
<dd>This argument takes a following floating point value argument. The value (once parsed by <b>Tcl_GetDoubleFromObj</b>) will be stored as a double-precision value in the variable pointed to by the <i>dstPtr</i> field. The <i>srcPtr</i> and <i>clientData</i> fields are ignored.</dd> 
<dt><b>TCL_ARGV_FUNC</b></dt> 
<dd>This argument optionally takes a following value argument; it is up to the handler callback function passed in <i>srcPtr</i> to decide. That function will have the following signature:</dd>
</dl>  <pre>typedef int (<b>Tcl_ArgvFuncProc</b>)(
        ClientData <i>clientData</i>,
        Tcl_Obj *<i>objPtr</i>,
        void *<i>dstPtr</i>);</pre> <p>The result is a boolean value indicating whether to consume the following argument. The <i>clientData</i> is the value from the table entry, the <i>objPtr</i> is the value that represents the following argument or NULL if there are no following arguments at all, and the <i>dstPtr</i> argument to the <b>Tcl_ArgvFuncProc</b> is the location to write the parsed value to.</p> <dl> 
<dt><b>TCL_ARGV_GENFUNC</b></dt> 
<dd>This argument takes zero or more following arguments; the handler callback function passed in <i>srcPtr</i> returns how many (or a negative number to signal an error, in which case it should also set the interpreter result). The function will have the following signature:</dd>
</dl>  <pre>typedef int (<b>Tcl_ArgvGenFuncProc</b>)(
        ClientData <i>clientData</i>,
        Tcl_Interp *<i>interp</i>,
        int <i>objc</i>,
        Tcl_Obj *const *<i>objv</i>,
        void *<i>dstPtr</i>);</pre> <p>The <i>clientData</i> is the value from the table entry, the <i>interp</i> is where to store any error messages, <i>objc</i> and <i>objv</i> describe an array of all the remaining arguments, and <i>dstPtr</i> argument to the <b>Tcl_ArgvGenFuncProc</b> is the location to write the parsed value (or values) to.</p> <dl> 
<dt><b>TCL_ARGV_HELP</b></dt> 
<dd>This special argument does not take any following value argument, but instead causes <b>Tcl_ParseArgsObjv</b> to generate an error message describing the arguments supported. All other fields except the <i>helpStr</i> field are ignored.</dd> 
<dt><b>TCL_ARGV_INT</b></dt> 
<dd>This argument takes a following integer value argument. The value (once parsed by <b>Tcl_GetIntFromObj</b>) will be stored as an int in the variable pointed to by the <i>dstPtr</i> field. The <i>srcPtr</i> field is ignored.</dd> 
<dt><b>TCL_ARGV_REST</b></dt> 
<dd>This special argument does not take any following value argument, but instead marks all following arguments to be left unprocessed. The <i>srcPtr</i>, <i>dstPtr</i> and <i>clientData</i> fields are ignored.</dd> 
<dt><b>TCL_ARGV_STRING</b></dt> 
<dd>This argument takes a following string value argument. A pointer to the string will be stored at <i>dstPtr</i>; the string inside will have a lifetime linked to the lifetime of the string representation of the argument value that it came from, and so should be copied if it needs to be retained. The <i>srcPtr</i> and <i>clientData</i> fields are ignored.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_getindexfromobj/">Tcl_GetIndexFromObj</a>(3tcl), <a href="/docs/linux/man/3-tcl_main/">Tcl_Main</a>(3tcl), <a href="/docs/linux/man/3-tcl_createobjcommand/">Tcl_CreateObjCommand</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>argument, parse</p>

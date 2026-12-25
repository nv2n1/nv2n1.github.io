---
title: "tcl_updatelinkedvar(3)"
name: "tcl_updatelinkedvar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_updatelinkedvar/"
description: "Tcl_LinkVar, Tcl_UnlinkVar, Tcl_UpdateLinkedVar – link Tcl variable to C variable"
---

<p>Tcl_LinkVar, Tcl_UnlinkVar, Tcl_UpdateLinkedVar – link Tcl variable to C variable</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_LinkVar(interp, varName, addr, type)
Tcl_UnlinkVar(interp, varName)
Tcl_UpdateLinkedVar(interp, varName)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter that contains <i>varName</i>. Also used by <b>Tcl_LinkVar</b> to return error messages.</dd> 
<dt>const char <i>*varName</i> (in)</dt> 
<dd>Name of global variable.</dd> 
<dt>char <i>*addr</i> (in)</dt> 
<dd>Address of C variable that is to be linked to <i>varName</i>.</dd> 
<dt>int <i>type</i> (in)</dt> 
<dd>Type of C variable. Must be one of <b>TCL_LINK_INT</b>, <b>TCL_LINK_UINT</b>, <b>TCL_LINK_CHAR</b>, <b>TCL_LINK_UCHAR</b>, <b>TCL_LINK_SHORT</b>, <b>TCL_LINK_USHORT</b>, <b>TCL_LINK_LONG</b>, <b>TCL_LINK_ULONG</b>, <b>TCL_LINK_WIDE_INT</b>, <b>TCL_LINK_WIDE_UINT</b>, <b>TCL_LINK_FLOAT</b>, <b>TCL_LINK_DOUBLE</b>, <b>TCL_LINK_BOOLEAN</b>, or <b>TCL_LINK_STRING</b>, optionally OR'ed with <b>TCL_LINK_READ_ONLY</b> to make Tcl variable read-only.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_LinkVar</b> uses variable traces to keep the Tcl variable named by <i>varName</i> in sync with the C variable at the address given by <i>addr</i>. Whenever the Tcl variable is read the value of the C variable will be returned, and whenever the Tcl variable is written the C variable will be updated to have the same value. <b>Tcl_LinkVar</b> normally returns <b>TCL_OK</b>; if an error occurs while setting up the link (e.g. because <i>varName</i> is the name of array) then <b>TCL_ERROR</b> is returned and the interpreter's result contains an error message.</p>
<p>The <i>type</i> argument specifies the type of the C variable, and must have one of the following values, optionally OR'ed with <b>TCL_LINK_READ_ONLY</b>:</p>
<dl> 
<dt><b>TCL_LINK_INT</b></dt> 
<dd>The C variable is of type <b>int</b>. Any value written into the Tcl variable must have a proper integer form acceptable to <b>Tcl_GetIntFromObj</b>; attempts to write non-integer values into <i>varName</i> will be rejected with Tcl errors. Incomplete integer representations (like the empty string, '+', '-' or the hex/octal/binary prefix) are accepted as if they are valid too.</dd> 
<dt><b>TCL_LINK_UINT</b></dt> 
<dd>The C variable is of type <b>unsigned int</b>. Any value written into the Tcl variable must have a proper unsigned integer form acceptable to <b>Tcl_GetWideIntFromObj</b> and in the platform's defined range for the <b>unsigned int</b> type; attempts to write non-integer values (or values outside the range) into <i>varName</i> will be rejected with Tcl errors. Incomplete integer representations (like the empty string, '+', '-' or the hex/octal/binary prefix) are accepted as if they are valid too.</dd> 
<dt><b>TCL_LINK_CHAR</b></dt> 
<dd>The C variable is of type <b>char</b>. Any value written into the Tcl variable must have a proper integer form acceptable to <b>Tcl_GetIntFromObj</b> and be in the range of the <b>char</b> datatype; attempts to write non-integer or out-of-range values into <i>varName</i> will be rejected with Tcl errors. Incomplete integer representations (like the empty string, '+', '-' or the hex/octal/binary prefix) are accepted as if they are valid too.</dd> 
<dt><b>TCL_LINK_UCHAR</b></dt> 
<dd>The C variable is of type <b>unsigned char</b>. Any value written into the Tcl variable must have a proper unsigned integer form acceptable to <b>Tcl_GetIntFromObj</b> and in the platform's defined range for the <b>unsigned char</b> type; attempts to write non-integer values (or values outside the range) into <i>varName</i> will be rejected with Tcl errors. Incomplete integer representations (like the empty string, '+', '-' or the hex/octal/binary prefix) are accepted as if they are valid too.</dd> 
<dt><b>TCL_LINK_SHORT</b></dt> 
<dd>The C variable is of type <b>short</b>. Any value written into the Tcl variable must have a proper integer form acceptable to <b>Tcl_GetIntFromObj</b> and be in the range of the <b>short</b> datatype; attempts to write non-integer or out-of-range values into <i>varName</i> will be rejected with Tcl errors. Incomplete integer representations (like the empty string, '+', '-' or the hex/octal/binary prefix) are accepted as if they are valid too.</dd> 
<dt><b>TCL_LINK_USHORT</b></dt> 
<dd>The C variable is of type <b>unsigned short</b>. Any value written into the Tcl variable must have a proper unsigned integer form acceptable to <b>Tcl_GetIntFromObj</b> and in the platform's defined range for the <b>unsigned short</b> type; attempts to write non-integer values (or values outside the range) into <i>varName</i> will be rejected with Tcl errors. Incomplete integer representations (like the empty string, '+', '-' or the hex/octal/binary prefix) are accepted as if they are valid too.</dd> 
<dt><b>TCL_LINK_LONG</b></dt> 
<dd>The C variable is of type <b>long</b>. Any value written into the Tcl variable must have a proper integer form acceptable to <b>Tcl_GetLongFromObj</b>; attempts to write non-integer or out-of-range values into <i>varName</i> will be rejected with Tcl errors. Incomplete integer representations (like the empty string, '+', '-' or the hex/octal/binary prefix) are accepted as if they are valid too.</dd> 
<dt><b>TCL_LINK_ULONG</b></dt> 
<dd>The C variable is of type <b>unsigned long</b>. Any value written into the Tcl variable must have a proper unsigned integer form acceptable to <b>Tcl_GetWideIntFromObj</b> and in the platform's defined range for the <b>unsigned long</b> type; attempts to write non-integer values (or values outside the range) into <i>varName</i> will be rejected with Tcl errors. Incomplete integer representations (like the empty string, '+', '-' or the hex/octal/binary prefix) are accepted as if they are valid too.</dd> 
<dt><b>TCL_LINK_DOUBLE</b></dt> 
<dd>The C variable is of type <b>double</b>. Any value written into the Tcl variable must have a proper real form acceptable to <b>Tcl_GetDoubleFromObj</b>; attempts to write non-real values into <i>varName</i> will be rejected with Tcl errors. Incomplete integer or real representations (like the empty string, '.', '+', '-' or the hex/octal/binary prefix) are accepted as if they are valid too.</dd> 
<dt><b>TCL_LINK_FLOAT</b></dt> 
<dd>The C variable is of type <b>float</b>. Any value written into the Tcl variable must have a proper real form acceptable to <b>Tcl_GetDoubleFromObj</b> and must be within the range acceptable for a <b>float</b>; attempts to write non-real values (or values outside the range) into <i>varName</i> will be rejected with Tcl errors. Incomplete integer or real representations (like the empty string, '.', '+', '-' or the hex/octal/binary prefix) are accepted as if they are valid too.</dd> 
<dt><b>TCL_LINK_WIDE_INT</b></dt> 
<dd>The C variable is of type <b>Tcl_WideInt</b> (which is an integer type at least 64-bits wide on all platforms that can support it.) Any value written into the Tcl variable must have a proper integer form acceptable to <b>Tcl_GetWideIntFromObj</b>; attempts to write non-integer values into <i>varName</i> will be rejected with Tcl errors. Incomplete integer representations (like the empty string, '+', '-' or the hex/octal/binary prefix) are accepted as if they are valid too.</dd> 
<dt><b>TCL_LINK_WIDE_UINT</b></dt> 
<dd>The C variable is of type <b>Tcl_WideUInt</b> (which is an unsigned integer type at least 64-bits wide on all platforms that can support it.) Any value written into the Tcl variable must have a proper unsigned integer form acceptable to <b>Tcl_GetWideIntFromObj</b> (it will be cast to unsigned); attempts to write non-integer values into <i>varName</i> will be rejected with Tcl errors. Incomplete integer representations (like the empty string, '+', '-' or the hex/octal/binary prefix) are accepted as if they are valid too.</dd> 
<dt><b>TCL_LINK_BOOLEAN</b></dt> 
<dd>The C variable is of type <b>int</b>. If its value is zero then it will read from Tcl as “0”; otherwise it will read from Tcl as “1”. Whenever <i>varName</i> is modified, the C variable will be set to a 0 or 1 value. Any value written into the Tcl variable must have a proper boolean form acceptable to <b>Tcl_GetBooleanFromObj</b>; attempts to write non-boolean values into <i>varName</i> will be rejected with Tcl errors.</dd> 
<dt><b>TCL_LINK_STRING</b></dt> 
<dd>The C variable is of type <b>char *</b>. If its value is not NULL then it must be a pointer to a string allocated with <b>Tcl_Alloc</b> or <b>ckalloc</b>. Whenever the Tcl variable is modified the current C string will be freed and new memory will be allocated to hold a copy of the variable's new value. If the C variable contains a NULL pointer then the Tcl variable will read as “NULL”.</dd>
</dl>
<p>If the <b>TCL_LINK_READ_ONLY</b> flag is present in <i>type</i> then the variable will be read-only from Tcl, so that its value can only be changed by modifying the C variable. Attempts to write the variable from Tcl will be rejected with errors.</p>
<p><b>Tcl_UnlinkVar</b> removes the link previously set up for the variable given by <i>varName</i>. If there does not exist a link for <i>varName</i> then the procedure has no effect.</p>
<p><b>Tcl_UpdateLinkedVar</b> may be invoked after the C variable has changed to force the Tcl variable to be updated immediately. In many cases this procedure is not needed, since any attempt to read the Tcl variable will return the latest value of the C variable. However, if a trace has been set on the Tcl variable (such as a Tk widget that wishes to display the value of the variable), the trace will not trigger when the C variable has changed. <b>Tcl_UpdateLinkedVar</b> ensures that any traces on the Tcl variable are invoked.</p>
<p>Note that, as with any call to a Tcl interpreter, <b>Tcl_UpdateLinkedVar</b> must be called from the same thread that created the interpreter. The safest mechanism is to ensure that the C variable is only ever updated from the same thread that created the interpreter (possibly in response to an event posted with <b>Tcl_ThreadQueueEvent</b>), but when it is necessary to update the variable in a separate thread, it is advised that <b>Tcl_AsyncMark</b> be used to indicate to the thread hosting the interpreter that it is ready to run <b>Tcl_UpdateLinkedVar</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_tracevar/">Tcl_TraceVar</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>boolean, integer, link, read-only, real, string, trace, variable</p>

---
title: "gd_delete(3)"
name: "gd_delete"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_delete/"
description: "gd_delete – remove an entry from a Dirfile"
---

<p>gd_delete – remove an entry from a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_delete(DIRFILE *dirfile, const char *field_code, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_delete</b>() function attempts to delete the field or alias specified by <i>field_code</i> from the dirfile specified by <i>dirfile</i>. The <i>field_code</i> should not contain a representation suffix.</p>
<p>The <i>flags</i> argument influences how the deletion attempt occurs. It may be zero, for the default behaviour, or else one or more of the following flags, bitwise or'd together:</p>
<dl> 
<dt><b>GD_DEL_DATA</b></dt> 
<dd>If the field to be deleted is a <b>RAW</b> field, also delete the binary data file associated with it. If <i>field_code</i> specified a <b>RAW</b> field and this flag is not specified, the field will still be deleted but the binary file will be left untouched.</dd> 
<dt><b>GD_DEL_DEREF</b></dt> 
<dd>If the field to be deleted is a <b>CONST</b> or <b>CARRAY</b> field which is used as a parameter in the specification of other fields, resolve these other fields' dependence on the deleted field by replacing instances of <i>field_code</i> in their field specifications with the value of the scalar field.</dd> 
<dt><b>GD_DEL_FORCE</b></dt> 
<dd>Delete the indicated entry, even if it is used in the specification of other fields, either as a input for a derived vector field or as a scalar parameter in a field specification, or if it has aliases pointing to it.</dd> 
<dt><b>GD_DEL_META</b></dt> 
<dd>If the field to be deleted has metafields attached to it, attempt to delete those, too. If the field has metafields and this flag is not specified, the call will fail with the <b>GD_E_DELETE</b> error.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On successful deletion, zero is returned. On error, a negative-valued error code is returned. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_DELETE</b></dt> 
<dd>The attempt to delete the field failed. Either it is used in the specification of other fields and <b>GD_DEL_FORCE</b> or <b>GD_DEL_DEREF</b> was not specified, or it has metafields and <b>GD_DEL_META</b> was not specified.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the GetData developers.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An error occurred while trying to close or delete the binary file associated with a <b>RAW</b> field.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the fragment containing the field was protected from change. Or, the deletion of the binary data file associated with a <b>RAW</b> field was attempted and the data of the fragment was protected.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The <b>GD_DEL_DATA</b> flag was given but the encoding scheme of the indicated format specification fragment is not known to the library. As a result, the library was unable to delete the binary file associated with a <b>RAW</b> field.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>The <b>GD_DEL_DATA</b> flag was given but the encoding scheme of the indicated format specification fragment does not support deleting the binary file associated with a <b>RAW</b> field.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The function <b>dirfile_delete</b>() appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_delete</b>().</p>
<p>In all GetData-0.8.x releases, passing an alias name to this function would delete the target of the alias. To delete an alias itself, a separate function, <b>gd_delete_alias</b>() was available.</p>
<p>In GetData-0.9.0, <b>gd_delete_alias</b>() was removed.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_close</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_metaflush</b>(3), <b>gd_open</b>(3)</p>

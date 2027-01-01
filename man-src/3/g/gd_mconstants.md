---
title: "gd_mconstants(3)"
name: "gd_mconstants"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_mconstants/"
description: "gd_constants, gd_mconstants – retrieve a list of constant values from a Dirfile"
---

<p>gd_constants, gd_mconstants – retrieve a list of constant values from a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
const void *gd_constants(DIRFILE *dirfile, gd_type_t return_type);
const void *gd_mconstants(DIRFILE *dirfile, const char *parent, gd_type_t return_type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_constants</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and compiles a list of values of the all <b>CONST</b> fields defined in the database, excluding meta subfields. The values returned are converted to the data type specified by <i>return_type</i>. The <i>return_type</i> should be one of the following symbols:</p>
<dl> 
 
<dd><b>GD_UINT8</b>, <b>GD_INT8</b>, <b>GD_UINT16</b>, <b>GD_INT16</b>, <b>GD_UINT32</b>, <b>GD_INT32</b>, <b>GD_UINT64,</b> <b>GD_INT64</b>, <b>GD_FLOAT32</b>, <b>GD_FLOAT64</b>, <b>GD_COMPLEX64</b>, <b>GD_COMPLEX128</b>.</dd>
</dl>
<p>See <b>gd_get_constant</b>(3) for the meaning of these symbols. The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
<p>The <b>gd_mconstants</b>() function returns the same list for <b>CONST</b> meta subfields of the parent field specified by <i>parent</i>.</p>
<p>A corresponding list of names for these fields may be obtained by calling <b>gd_field_list_by_type</b>(3) or <b>gd_mfield_list_by_type</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_constants</b>() returns a pointer to an array containing the values of all the constants defined in the dirfile database. Similarly, <b>gd_mconstants</b>() returns a pointer to an array containing the values of the all the meta subfield constants of the specified parent field.</p>
<p>The list returned should not be assumed to be in any particular order, although it is guaranteed to be in the same order as the list of <b>CONST</b> fields returned by <b>gd_field_list_by_type</b>(3) or <b>gd_mfield_list_by_type</b>(3). The array is unterminated. The number of values in the array can be obtained from a call to <b>gd_nfields_by_type</b>(3) or <b>gd_nmfields_by_type</b>(3), as appropriate.</p>
<p>Memory for the returned array is managed by GetData and should not be de-allocated by the caller. The caller may not modify any values in the array. Doing so may cause database corruption. The pointer returned is guaranteed to be valid only until the function is called again, with the exception that, since each top-level field maintains its own arrays, calling <b>gd_mconstants</b>() for a one parent field does not invalidate the pointer returned for a any other parent.</p>
<p>Modifying the dirfile's metadata invalidates any pointer returned by these functions. And no pointers remain valid after the dirfile is de-allocated by a call to <b>gd_close</b>(3) or <b>gd_discard</b>(3). Once a pointer is invalidated, the caller should not dereference it.</p>
<p>If no constants of the appropriate class are defined in the database, NULL is returned. This is not considered an error.</p>
<p>On error, these functions return NULL and store a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The specified <i>parent</i> field code was not found, or referred to a metafield (<b>gd_mconstants</b>() only).</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_TYPE</b></dt> 
<dd>The <i>return_type</i> specified was not one of the symbols listed above.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the GetData developers.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The functions <b>get_constants</b>() and <b>get_mconstants</b>() appeared in GetData-0.4.0.</p>
<p>In GetData-0.7.0, these functions were renamed to <b>gd_constants</b>() and <b>gd_mconstants</b>().</p>
 <h2>SEE ALSO</h2>
<p><b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_field_list_by_type</b>(3), <b>gd_get_constant</b>(3), <b>gd_mfield_list_by_type</b>(3), <b>gd_nfields_by_type</b>(3), <b>gd_nmfields_by_type</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>

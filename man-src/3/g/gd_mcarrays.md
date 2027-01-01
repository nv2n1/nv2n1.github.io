---
title: "gd_mcarrays(3)"
name: "gd_mcarrays"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_mcarrays/"
description: "gd_carrays, gd_mcarrays – retrieve a list of CARRAY values from a Dirfile"
---

<p>gd_carrays, gd_mcarrays – retrieve a list of CARRAY values from a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
const gd_carray_t *gd_carrays(DIRFILE *dirfile, gd_type_t return_type);
const gd_carray_t *gd_mcarrays(DIRFILE *dirfile, const char *parent, gd_type_t return_type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_carrays</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and generates a read-only list of values of the all top-level <b>CARRAY</b> fields defined in the database, after type conversion to the data type specified by <i>return_type</i>. For a list of valid symbols to use for <i>return_type</i>, see the <b>gd_get_carray</b>(3) manual page.</p>
<p>The <b>gd_mcarrays</b>() function behaves similarly, but creates a list of values of <b>CARRAY</b> subfields under the parent field <i>parent</i>.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
<p>A corresponding list of names for these fields may be obtained by calling <b>gd_field_list_by_type</b>(3) or <b>gd_mfield_list_by_type</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_carrays</b>() and <b>gd_mcarrays</b>(3) return a pointer to an array of <b>gd_carray_t</b> objects containing the values of all the CARRAYs defined in the dirfile database. The <b>gd_carray_t</b> structure is defined as:</p>
 <pre>typedef struct {
  size_t       n;              /* array_len */
  void        *d;              /* CARRAY data */
} gd_carray_t;</pre> <p>where <i>n</i> specifies the length of the <b>CARRAY</b> data, and <i>d</i> is an array of the data values themselves. If <i>return_type</i> was <b>GD_NULL</b>, <i>d</i> will be NULL. Otherwise, the caller should cast the <b>void</b> pointer to a type appropriate for the <i>return_type</i> specified. The list is terminated by an end-of-list marker consisting of a <b>gd_carray_t</b> item with <i>n</i> set to zero.</p>
<p>If no CARRAYs are defined in the database, a list containing only the end-of-list marker is returned.</p>
<p>The array returned will be de-allocated by a call to <b>gd_close</b>(3) and should not be de-allocated by the caller. The list returned should not be assumed to be in any particular order, except that it is guaranteed to be in the same order as the list of <b>CARRAY</b> fields returned by <b>gd_field_list_by_type</b>(3) or <b>gd_mfield_list_by_type</b>(3). The number of values in the array can be obtained from a call to <b>gd_nfields_by_type</b>(3) or <b>gd_nmfields_by_type</b>(3).</p>
<p>The caller may not modify any values in the array, nor the array itself. Doing so may cause database corruption. The pointer returned is guaranteed to be valid only until the function is called again, or until the dirfile's metadata is modified (by adding, modifying or deleting an entry), or until the array is de-allocated by a call to <b>gd_close</b>(3) or <b>gd_discard</b>(3).</p>
<p>On error, <b>gd_carrays</b>() returns NULL and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_TYPE</b></dt> 
<dd>The <i>return_type</i> specified was invalid.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the GetData developers.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_carrays</b>() and <b>gd_mcarrays</b>() functions appeared in GetData-0.7.0.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_field_list_by_type</b>(3), <b>gd_get_carray</b>(3), <b>gd_mfield_list_by_type</b>(3), <b>gd_nfields_by_type</b>(3) <b>gd_nmfields_by_type</b>(3) <b>gd_open</b>(3)</p>

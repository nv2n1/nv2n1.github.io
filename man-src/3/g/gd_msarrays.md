---
title: "gd_msarrays(3)"
name: "gd_msarrays"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_msarrays/"
description: "gd_sarrays, gd_msarrays – retrieve a list of SARRAY values from a Dirfile"
---

<p>gd_sarrays, gd_msarrays – retrieve a list of SARRAY values from a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
const char ***gd_sarrays(DIRFILE *dirfile);
const char ***gd_msarrays(DIRFILE *dirfile, const char *parent);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_sarrays</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and generates a read-only list of values of the all top-level <b>SARRAY</b> fields defined in the database, after type conversion to the data type specified by <i>return_type</i>. For a list of valid symbols to use for <i>return_type</i>, see the <b>gd_get_sarray</b>(3) manual page.</p>
<p>The <b>gd_msarrays</b>() function behaves similarly, but creates a list of values of <b>SARRAY</b> subfields under the parent field <i>parent</i>.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
<p>The array returned will be de-allocated by a call to <b>gd_close</b>(3) and should not be de-allocated by the caller. The list returned should not be assumed to be in any particular order, except that it is guaranteed to be in the same order as the list of <b>SARRAY</b> fields returned by <b>gd_field_list_by_type</b>(3) or <b>gd_mfield_list_by_type</b>(3). The number of values in the array can be obtained from a call to <b>gd_nfields_by_type</b>(3) or <b>gd_nmfields_by_type</b>(3).</p>
<p>The caller may not modify any values in the array, nor the array itself. Doing so may cause database corruption. The pointer returned is guaranteed to be valid only until the function is called again with the same arguments, or until the dirfile's metadata is modified (by adding, modifying or deleting an entry), or until the array is de-allocated by a call to <b>gd_close</b>(3) or <b>gd_discard</b>(3).</p>
<p>A corresponding list of names for these fields may be obtained by calling <b>gd_field_list_by_type</b>(3) or <b>gd_mfield_list_by_type</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_sarrays</b>() and <b>gd_msarrays</b>(3) return a pointer to an array of arrays of strings. For convenience, both levels of the array are terminated by NULL pointers.</p>
<p>If no SARRAYs are defined in the database, a pointer to a single-element array containing only the terminating NULL is returned.</p>
<p>On error, <b>gd_sarrays</b>() returns NULL and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the GetData developers.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_sarrays</b>() function appeared in GetData-0.10.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_entry_list</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_get_sarray</b>(3), <b>gd_nentries</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>

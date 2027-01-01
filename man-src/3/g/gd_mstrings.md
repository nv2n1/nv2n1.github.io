---
title: "gd_mstrings(3)"
name: "gd_mstrings"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_mstrings/"
description: "gd_strings – retrieve a list of string values from a Dirfile"
---

<p>gd_strings – retrieve a list of string values from a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
const char **gd_strings(DIRFILE *dirfile);
const char **gd_mstrings(DIRFILE *dirfile, const char *parent);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_strings</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and compiles a read-only list of values of the all <b>STRING</b> type fields defined in the database, excluding /META subfields.</p>
<p>The <b>gd_mstrings</b>() function produces the same list, but for <b>STRING</b> meta subfields of the indicated <i>parent</i> field.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_strings</b>() returns a pointer to an array of strings containing the values of all the <b>STRING</b> fields defined in the dirfile database. Similarly, <b>gd_mstrings</b>() returns a pointer to an array of strings containing the values of all the <b>STRING</b> metafields under <i>parent</i>.</p>
<p>The returned array is terminated by a NULL pointer. A valid pointer is always returned if this function does not encounter an error. If there are no string values to return, a pointer to an array consisting of only the NULL pointer is returned.</p>
<p>The array returned will be de-allocated by a call to <b>gd_close</b>(3) and should not be de-allocated by the caller. The list returned should not be assumed to be in any particular order, although it is guaranteed to be in the same order as the list of <b>STRING</b> fields returned by <b>gd_field_list_by_type</b>(3). The array is terminated by a NULL pointer. The number of strings in the array can be obtained from a call to <b>gd_nfields_by_type</b>(3).</p>
<p>The caller may not modify any strings in the array, or the array itself. Doing so may cause database corruption. The pointer returned is guaranteed to be valid until <b>gd_strings</b>() or <b>gd_mstrings</b>() is called again with the same arguments, or until the array is de-allocated by a call to <b>gd_close</b>(3) or <b>gd_discard</b>(3).</p>
<p>On error, these functions return NULL and store a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>(<b>gd_mstrings</b>() only) The supplied parent field code was not found, or referred to a metafield itself.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_strings</b>() function appeared in GetData-0.3.0.</p>
<p>The <b>get_mstrings</b>() function appeared in GetData-0.4.0.</p>
<p>In GetData-0.7.0, these functions were renamed to <b>gd_strings</b>() and <b>gd_mstrings</b>().</p>
 <h2>SEE ALSO</h2>
<p><b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_field_list_by_type</b>(3), <b>gd_mstrings</b>(3), <b>gd_nfields_by_type</b>(3), <b>gd_open</b>(3), <b>gd_string</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>

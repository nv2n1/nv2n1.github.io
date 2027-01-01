---
title: "gd_entry_type(3)"
name: "gd_entry_type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_entry_type/"
description: "gd_entry_type – retrieve the type of a Dirfile field"
---

<p>gd_entry_type – retrieve the type of a Dirfile field</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
gd_entype_t gd_entry_type(const DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_entry_type</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and returns the field type of the field specified by <i>field_code</i>. If <i>field_code</i> contains a valid representation suffix, it will be ignored.</p>
<p>The <b>gd_entype_t</b> type is an enumerated type which may take any of the following values:</p>
<dl> 
 
<dd><b>GD_BIT_ENTRY</b>, <b>GD_CARRAY_ENTRY</b>, <b>GD_CONST_ENTRY</b>, <b>GD_DIVIDE_ENTRY</b>, <b>GD_INDEX_ENTRY</b>, <b>GD_INDIR_ENTRY</b>, <b>GD_LINCOM_ENTRY</b>, <b>GD_LINTERP_ENTRY</b>, <b>GD_MPLEX_ENTRY</b>, <b>GD_MULTIPLY_ENTRY</b>, <b>GD_PHASE_ENTRY</b>, <b>GD_POLYNOM_ENTRY</b>, <b>GD_RAW_ENTRY</b>, <b>GD_RECIP_ENTRY</b>, <b>GD_SARRAY_ENTRY</b>, <b>GD_SBIT_ENTRY</b>, <b>GD_SINDIR_ENTRY</b>, <b>GD_STRING_ENTRY</b>, <b>GD_WINDOW_ENTRY</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_entry_type</b>() returns the field type of the specified field. On error, <b>gd_entry_type</b>() returns <b>GD_NO_ENTRY</b> and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found in the database.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_entry_type</b>() function appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_entry_type</b>().</p>
 <h2>SEE ALSO</h2>
<p><b>gd_entry</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_fragmentname</b>(3), <b>gd_open</b>(3), <b>gd_parent_fragment</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>

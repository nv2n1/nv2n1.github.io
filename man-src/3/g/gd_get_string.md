---
title: "gd_get_string(3)"
name: "gd_get_string"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_get_string/"
description: "gd_get_string – retrieve STRING or SARRAY data from a Dirfile database"
---

<p>gd_get_string – retrieve STRING or SARRAY data from a Dirfile database</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
size_t gd_get_string(DIRFILE *dirfile, const char *field_code, size_t len, char *data_out);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_get_string</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> for the string scalar <i>field_code</i>, which should not contain a representation suffix. The first <i>len</i> characters of the string scalar are stored in the user-supplied buffer <i>data_out</i>. If <i>field_code</i> refers to a <b>SARRAY</b> field, the first element is returned.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
<p>If <i>len</i> equals zero, or if <i>data_out</i> equals NULL, no data will be copied to <i>data_out</i>, but the length of the string scalar will still be returned by <b>gd_get_string</b>(). Otherwise, the argument <i>data_out</i> must point to a valid memory location of sufficient size to hold at least <i>len</i> characters. If the length of the string scalar is greater than <i>len</i>, <i>data_out</i> will not be NUL-terminated.</p>
<p>The <b>gd_get_sarray</b>(3) function provides another way of retrieving <b>STRING</b> data, but without having to know the length of the returned string in advance. The code:</p>

<p><b>size_t </b><i>len</i><b> = gd_get_string(</b><i>dirfile</i><b>, </b><i>field_code</i><b>, 0, NULL);</b>
<br/>
<b>char *</b><i>string</i><b> = malloc(</b><i>len</i><b>);</b>
<br/>
<b>gd_get_string(</b><i>dirfile</i><b>, </b><i>field_code</i><b>, </b><i>len</i><b>, </b><i>string</i><b>);</b></p>
<p>which ensures the whole string, including the terminating NUL, is returned, can be replaced with, simply:</p>

<p><b>const char *</b><i>string;</i>
<br/>
<b>gd_get_sarray(</b><i>dirfile</i><b>, </b><i>field_code</i><b>, &amp;</b><i>string</i><b>);</b></p>
<p>with the added benefit of not having manage the memory for the string.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_get_string</b>() returns the actual length of the specified string scalar, including space for the trailing NUL-character. A return value greater than <i>len</i> indicates that the output string is not NUL-terminated.</p>
<p>On error, this function returns 0 and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>An invalid <i>dirfile</i> was supplied.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The supplied <i>field_code</i> referred to a field of type other than <b>STRING</b> or <b>SARRAY</b>.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the maintainer.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_string</b>() function appeared in GetData-0.4.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_get_string</b>().</p>
 <h2>SEE ALSO</h2>
<p><b>gd_get_sarray</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_open</b>(3), <b>gd_put_string</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>

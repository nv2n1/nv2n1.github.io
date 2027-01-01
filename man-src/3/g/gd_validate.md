---
title: "gd_validate(3)"
name: "gd_validate"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_validate/"
description: "gd_validate – check a Dirfile field code for validity"
---

<p>gd_validate – check a Dirfile field code for validity</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_validate(DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_validate</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and checks whether <i>field_code</i>, which may contain a representation suffix, specifies a valid field.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
<p>This function checks whether the field and its input fields (if any) are found, and also that all non-literal parameters specify valid scalar fields.</p>
 <h2>RETURN VALUE</h2>
<p>If all checks pass, <b>gd_validate</b>() returns zero. On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> or one of the fields it uses as input was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_SCALAR</b></dt> 
<dd>A non-literal scalar used in the definition of the field or one of its inputs was not found, or was not a <b>CONST</b> or <b>CARRAY</b> field.</dd> 
<dt><b>GD_E_DIMENSION</b></dt> 
<dd>A scalar field was found where a vector field was expected.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>NOTES</h2>
<p>It is not necessary to call this function before passing a field code to another GetData function: all functions which accept field codes perform these checks themselves.</p>
 <h2>HISTORY</h2>
<p>The <b><a href="/docs/linux/man/3-dirfile_validate/">dirfile_validate</a></b>(3) function appared in GetData-0.6.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_validate</b>(3).</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_getdata</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>

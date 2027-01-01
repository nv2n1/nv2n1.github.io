---
title: "gd_framenum_subset(3)"
name: "gd_framenum_subset"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_framenum_subset/"
description: "gd_framenum_subset, gd_framenum – perform a reverse look-up on a monotonic dirfile field"
---

<p>gd_framenum_subset, gd_framenum – perform a reverse look-up on a monotonic dirfile field</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
double gd_framenum_subset(DIRFILE *dirfile, const char *field_code, double value, off_t field_start, off_t field_end);
double gd_framenum(DIRFILE *dirfile, const char *field_code, double value);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_framenum_subset</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and returns the fractional frame number at which the field specified by <i>field_code</i>, which may contain a representation suffix, equals <i>value</i>, by considering the field between the frame limits <i>field_start</i> and <i>field_end</i>.</p>
<p>If <i>field_start</i> is zero, the frame offset of the field is used as the lower limit instead (which may, in fact, be zero; see <b>gd_frameoffset</b>(3)). If <i>field_end</i> is zero, the number of frames in the dirfile, as reported by <b>gd_nframes</b>(3), is used instead as the upper limit.</p>
<p>The <b>gd_framenum</b>() function is equivalent to calling <b>gd_framenum_subset</b>() with <i>field_start</i> and <i>field_end</i> equal to zero.</p>
<p>The field must be monotonic (either increasing or decreasing) between the supplied limits. It is not required to be strictly monotonic.</p>
<p>If the value searched for lies between two sample values, the frame number returned will be calculated by linear interpolation of the field between these two samples. If more than one consecutive sample is equal to the value searched for, the fractional frame number of one of these samples will be returned, without specifying which particular one will be used.</p>
<p>If the value searched for is found to lie outside of the supplied limits, the first two or last two samples of the field will be used to linearly extrapolate the returned frame number. If these two samples happen to have the same value, positive or negative infinity will be returned. When extrapolating, this function will never consider data outside the supplied limits, even if such data exists. As a result, the extrapolated value may differ greatly from the value considering all the data.</p>
<p>All computation is done in double precision. As a result, using this function on a 64-bit integer field with more precision than a double precision floating point number, may result in an inaccurate returned value. Attempting to use this function on a complex valued field will result in an error.</p>
<p>If the field is constant across the entire range, an error results, even if the value to search for is equal to the constant value of the field.</p>
 <h2>RETURN VALUE</h2>
<p>On success, these functions return the fractional frame number at which the given function would attain the supplied value, based only on that portion of the field between the given limits. This might be any number, even values outside of the supplied limits, up to and including positive or negative infinity.</p>
<p>On error, these functions return an IEEE-754 conforming not-a-number (NaN), and store a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_SCALAR</b></dt> 
<dd>A scalar field used in the definition of the field was not found, or was not of scalar type.</dd> 
<dt><b>GD_E_DIMENSION</b></dt> 
<dd>The field specified by <i>field_code</i> was not a vector field. Or, a scalar field was found where a vector field was expected in the definition of the field or one of its inputs.</dd> 
<dt><b>GD_E_DOMAIN</b></dt> 
<dd>The specified field was complex valued, or the supplied frame range was too small. This error may also arise if data is deleted from the field as the function is executing.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the maintainer.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An error occurred while trying to open or read from a file on disk containing a raw field or LINTERP table.</dd> 
<dt><b>GD_E_LUT</b></dt> 
<dd>A LINTERP table was malformed.</dd> 
<dt><b>GD_E_RANGE</b></dt> 
<dd>The specified field is constant between the supplied limits.</dd> 
<dt><b>GD_E_RECURSE_LEVEL</b></dt> 
<dd>Too many levels of recursion were encountered while trying to resolve <i>field_code</i>. This usually indicates a circular dependency in field specification in the dirfile.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The encoding scheme of a RAW field could not be determined. This may also indicate that the binary file associated with the RAW field could not be found.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>Reading from dirfiles with the encoding scheme of the specified dirfile is not supported by the library. See <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5) for details on dirfile encoding schemes.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_framenum</b>() and <b>get_framenum_subset</b>() functions appeared in GetData-0.6.0.</p>
<p>In GetData-0.7.0, these functions were renamed to <b>gd_framenum</b>() and <b>gd_framenum_subset</b>().</p>
 <h2>SEE ALSO</h2>
<p><b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_frameoffset</b>(3), <b>gd_nframes</b>(3), <b>gd_open</b>(3)</p>

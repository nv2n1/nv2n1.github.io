---
title: "gd_alter_multiply(3)"
name: "gd_alter_multiply"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_alter_multiply/"
description: "gd_alter_multiply – modify a field in a Dirfile"
---

<p>gd_alter_bit, gd_alter_carray, gd_alter_clincom, gd_alter_const, gd_alter_cpolynom, gd_alter_crecip, gd_alter_divide, gd_alter_indir, gd_alter_lincom, gd_alter_linterp, gd_alter_multiply, gd_alter_phase, gd_alter_polynom, gd_alter_raw, gd_alter_recip, gd_alter_sarray, gd_alter_sbit, gd_alter_sindir – modify a field in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_alter_bit(DIRFILE *dirfile, const char *field_code, const char *in_field, int bitnum, int numbits);
int gd_alter_carray(DIRFILE *dirfile, const char *field_code, gd_type_t const_type, size_t array_len);
int gd_alter_clincom(DIRFILE *dirfile, const char *field_code, int n_fields, const char **in_fields, const double complex *cm, const double complex *cb);
int gd_alter_const(DIRFILE *dirfile, const char *field_code, gd_type_t const_type);
int gd_alter_cpolynom(DIRFILE *dirfile, const char *field_code, int poly_ord, const char *in_field, const double complex *ca);
int gd_alter_crecip(DIRFILE *dirfile, const char *field_code, const char *in_field, complex double cdividend);
int gd_alter_divide(DIRFILE *dirfile, const char *field_code, const char *in_field1, const char *in_field2);
int gd_alter_indir(DIRFILE *dirfile, const char *field_code, const char *index_field, const char *carray_field);
int gd_alter_lincom(DIRFILE *dirfile, const char *field_code, int n_fields, const char **in_fields, const double *m, const double *b);
int gd_alter_linterp(DIRFILE *dirfile, const char *field_code, const char *in_field, const char *table, int rename_table);
int gd_alter_mplex(DIRFILE *dirfile, const char *field_name, const char *in_field, const char *count_field, int count_val, int period);
int gd_alter_multiply(DIRFILE *dirfile, const char *field_code, const char *in_field1, const char *in_field2);
int gd_alter_phase(DIRFILE *dirfile, const char *field_code, const char *in_field, gd_int64_t shift);
int gd_alter_polynom(DIRFILE *dirfile, const char *field_code, int poly_ord, const char *in_field, const double *ca);
int gd_alter_raw(DIRFILE *dirfile, const char *field_code, gd_type_t data_type, unsigned int spf, int recode);
int gd_alter_recip(DIRFILE *dirfile, const char *field_code, const char *in_field, double dividend);
int gd_alter_sarray(DIRFILE *dirfile, const char *field_code, size_t array_len);
int gd_alter_sbit(DIRFILE *dirfile, const char *field_code, const char *in_field, int bitnum, int numbits);
int gd_alter_sindir(DIRFILE *dirfile, const char *field_code, const char *index_field, const char *sarray_field);
int gd_alter_window(DIRFILE *dirfile, const char *field_code, const char *in_field, const char *check_field, gd_windop_t windop, gd_triplet_t threshold);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide alternatives to using the <b>gd_alter_entry</b>(3) function to modify a field of the indicated type in the dirfile specified by <i>dirfile</i>.</p>
<p>In all of these calls, <i>field_code</i> indicates the the field to be modified, which may be a regular field, or a metafield specified by its full (slashed) field code, but should not contain a representation suffix. The meaning and valid types of other arguments may be obtained from the <b><a href="/docs/linux/man/3-get_entry/">get_entry</a></b>(3) and <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5) manual pages. The <b>gd_int64_t</b> type is a signed 64-bit integer type. The <b>gd_triplet_t</b> type is defined as:</p>

<pre>typedef union {
  gd_int64_t i;
  gd_uint64_t u;
  double r;
} gd_triplet_t;</pre><p>Which element of this <b>gd_triplet_t</b> union to set depends on the operator selected for the <b>WINDOW</b> field. See <b>gd_entry</b>(3) for details.</p>
<p>The <b>gd_alter_clincom</b>() and <b>gd_alter_cpolynom</b>() functions are identical to <b>gd_alter_lincom</b>() and <b>gd_alter_polynom</b>(), except they take complex scalar parameters, instead of purely real values. This only matters for the input of <i>new</i> parameters; if the scalar parameters are not changed (by passing NULL instead of a list of scalars), the functions can be used interchangeably, regardless of whether the altered field has complex scalar parameters or not.</p>
<p>If the corresponding parameters are to be changed, the <b>gd_alter_lincom</b>() and <b>gd_alter_clincom</b>() functions take pointers to three arrays of length <i>n_fields</i> containing the input field names (<i>in_fields</i>), the gain factors (<i>m</i> or <i>cm</i>), and the offset terms (<i>b</i> or <i>cb</i>). Similarly, <b>gd_alter_polynom</b>() and <b>gd_alter_cpolynom</b>() take an array of length <i>poly_ord</i> + 1 containing the polynomial co-efficients (<i>a</i> or <i>ca</i>).</p>
<p>Some field parameters have special values which indicate no change should be made to the parameter. These special values are:</p>
<dl> 
<dt><b>NULL:</b></dt> 
<dd>any of the string parameters, also <i>m</i>, <i>b</i>, <i>a</i>, <i>cm</i>, <i>cb</i>, or <i>ca</i>;</dd> 
<dt><b>0:</b></dt> 
<dd><i>spf</i>, <i>n_fields</i>, <i>numbits</i>, <i>cdividend</i>, <i>dividend</i>, or <i>array_len</i>;</dd> 
<dt><b>-1:</b></dt> 
<dd><i>bitnum</i> or <i>period</i>;</dd> 
<dt><b>GD_NULL:</b></dt> 
<dd><i>data_type</i> or <i>const_type</i>;</dd> 
<dt><b>GD_WINDOP_UNK:</b></dt> 
<dd><i>windop</i>.</dd>
</dl>
<p>All field parameters introduced with this interface must contain literal parameters. Field parameters which are scalar fields cannot be introduced with these functions. To do that, use <b>gd_alter_entry</b>(3), <b>gd_alter_spec</b>(3) or <b>gd_malter_spec</b>(3), as appropriate.</p>
<p>If <i>rename_table</i> is non-zero, the look-up table referenced by the <b>LINTERP</b> field will be renamed to the path given by <i>table</i>. If <i>recode</i> is non-zero, the binary file associated with the <b>RAW</b> field will be re-encoded to reflect the new field parameters. In this case, the field's I/O pointer will be reset to the beginning-of-frame.</p>
<p>If <b>gd_alter_carray</b>() is used to increase the length of a <b>CARRAY</b> field, the added elements will be uninitialised. Use <b>gd_put_carray_slice</b>(3) or equivalent to initialise them. Similarly, increasing the length of a <b>SARRAY</b> with <b>gd_alter_sarray</b>() will set the added elements to the empty string (&quot;&quot;). Use <b>gd_put_sarray_slice</b>(3) or equivalent to modify them.</p>
<p>See <b>NOTES</b> below for information on using <b>gd_alter_clincom</b>(), <b>gd_alter_crecip</b>(), and <b>gd_alter_cpolynom</b>() in the C89 GetData API.</p>
 <h2>RETURN VALUE</h2>
<p>On success, these functions return zero. On error, a negative-valued error code is returned. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found, or a supplied field code did not contain the appropriate prefix or suffix.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_ENTRY</b></dt> 
<dd>One or more of the field parameters specified was invalid.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The field specified by <i>field_code</i> was of the wrong type for the function called.</dd> 
<dt><b>GD_E_BAD_TYPE</b></dt> 
<dd>The <i>data_type</i> <i>const_type</i> argument was invalid.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while translating the binary file associated with a modified <b>RAW</b> field, or an I/O error occurred while attempting to rename a <b>LINTERP</b> table file.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the fragment was protected from change. Or, a request to translate the binary file associated with a <b>RAW</b> field was attempted, but the data of the fragment was protected.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The encoding scheme of the indicated format specification fragment is not known to the library. As a result, the library was unable to translate the binary file be associated with a modified <b>RAW</b> field.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>The encoding scheme of the indicated format specification fragment does not support translating the binary file associated with a modified <b>RAW</b> field.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after these functions return by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>NOTES</h2>
<p>The C89 GetData API provides different prototypes for <b>gd_alter_clincom</b>(), <b>gd_alter_cpolynom</b>(), and <b>gd_alter_crecip</b>():</p>
<p><b>#define GD_C89_API</b> <br/> <b>#include &lt;getdata.h&gt;</b></p>
<p><b>int gd_alter_clincom(DIRFILE *</b><i>dirfile</i><b>, const char *</b><i>field_code</i><b>,</b> <b>int </b><i>n_fields</i><b>, const char **</b><i>in_fields</i><b>, const double *</b><i>cm</i><b>,</b> <b>const double *</b><i>cb</i><b>);</b></p>
<p><b>int gd_alter_cpolynom(DIRFILE *</b><i>dirfile</i><b>, const char *</b><i>field_code</i><b>,</b> <b>int </b><i>poly_ord</i><b>, const char *</b><i>in_fields</i><b>, const double *</b><i>ca</i><b>);</b></p>
<p><b>int gd_alter_crecip(DIRFILE *</b><i>dirfile</i><b>, const char *</b><i>field_code</i><b>,</b> <b>const char *</b><i>in_field</i><b>, const double </b><i>cdividend[2]</i><b>);</b></p>
<p>In this case, the array pointers passed as <i>cm</i>, <i>cb</i> or <i>ca</i> should have twice as many (purely real) elements, consisting of alternating real and imaginary parts for the complex data. That is, for example, <i>ca</i>[0] should be the real part of the first co-efficient, <i>ca</i>[1] the imaginary part of the first co-efficient, <i>ca</i>[2] the real part of the second co-efficient, <i>ca</i>[3] the imaginary part of the second co-efficient, and so on. Similarly, the <i>cdividend</i> parameter becomes a double precision array of length two.</p>
<p>For <b>gd_alter_clincom</b>() and <b>gd_alter_cpolynom</b>(), these are simply different (but equivalent) declarations of the C99 function entry point. For <b>gd_alter_crecip</b>(), however, a different entry point is needed (since the <i>cdividend</i> parameter is passed by reference instead of by value). In the interests of portability, the C89 version of <b>gd_alter_crecip</b>() is always available, and may be accessed as <b>gd_alter_crecip89</b>(), with the C89 prototype, in both the C99 and C89 APIs. Passing NULL as <i>cdividend</i> is equivalent to specifying a dividend of zero: it indicates no change to the dividend parameter.</p>
 <h2>HISTORY</h2>
<p>The functions <b>dirfile_alter_bit</b>(), <b>dirfile_alter_const</b>(), <b>dirfile_alter_lincom</b>(), <b>dirfile_alter_linterp</b>(), <b>dirfile_alter_multiply</b>(), <b>dirfile_alter_phase</b>(), and <b>dirfile_alter_raw</b>() appeared in GetData-0.5.0.</p>
<p>The functions <b>dirfile_alter_clincom</b>(), <b>dirfile_alter_cpolynom</b>(), <b>dirfile_alter_polynom</b>(), and <b>dirfile_alter_sbit</b>() appeared in GetData-0.6.0.</p>
<p>In GetData-0.7.0, the functions were renamed to <b>gd_alter_bit</b>(), <b>gd_alter_clincom</b>(), <b>gd_alter_const</b>(), <b>gd_alter_cpolynom</b>(), <b>gd_alter_lincom</b>(), <b>gd_alter_linterp</b>(), <b>gd_alter_multiply</b>(), <b>gd_alter_phase</b>(), <b>gd_alter_polynom</b>(), <b>gd_alter_raw</b>(), and <b>gd_alter_sbit</b>(). The functions <b>gd_alter_carray</b>(), <b>gd_alter_crecip</b>(), <b>gd_alter_crecip89</b>(), <b>gd_alter_divide</b>(), and <b>gd_alter_recip</b>() also appeared in this version.</p>
<p>The functions <b>gd_alter_mplex</b>() and <b>gd_alter_window</b>() appeared in GetData-0.8.0.</p>
<p>In GetData-0.10.0, the error return from these functions changed from -1 to a negative-valued error code. The functions <b>gd_alter_indir</b>(), <b>gd_alter_sarray</b>(), and <b>gd_alter_sindir</b>() also appeared in this version.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_alter_entry</b>(3), <b>gd_alter_spec</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_malter_spec</b>(3), <b>gd_metaflush</b>(3), <b>gd_open</b>(3), <b>gd_put_carray_slice</b>(3), <b>gd_put_sarray_slice</b>(3), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>

---
title: "gd_add_multiply(3)"
name: "gd_add_multiply"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_add_multiply/"
description: "gd_add_multiply – add a field to a Dirfile"
---

<p>gd_add_bit, gd_add_carray gd_add_clincom, gd_add_const, gd_add_cpolynom, gd_add_crecip, gd_add_divide, gd_add_indir, gd_add_lincom, gd_add_linterp, gd_add_multiply, gd_add_phase, gd_add_polynom, gd_add_raw, gd_add_recip, gd_add_sarray, gd_add_sbit, gd_add_sindir, gd_add_string – add a field to a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_add_bit(DIRFILE *dirfile, const char *field_name, const char *in_field, int bitnum, int numbits, int fragment_index);
int gd_add_carray(DIRFILE *dirfile, const char *field_name, gd_type_t const_type, size_t array_len, gd_type_t data_type, void *value, int fragment_index);
int gd_add_clincom(DIRFILE *dirfile, const char *field_name, int n_fields, const char **in_fields, const double complex *cm, const double complex *cb, int fragment_index);
int gd_add_const(DIRFILE *dirfile, const char *field_name, gd_type_t const_type, gd_type_t data_type, void *value, int fragment_index);
int gd_add_cpolynom(DIRFILE *dirfile, const char *field_name, int poly_ord, const char *in_fields, const double complex *ca, int fragment_index);
int gd_add_crecip(DIRFILE *dirfile, const char *field_name, const char *in_field, double complex cdividend, int fragment_index);
int gd_add_divide(DIRFILE *dirfile, const char *field_name, const char *in_field1, const char *in_field2, int fragment_index);
int gd_add_indir(DIRFILE *dirfile, const char *field_name, const char *index_field, const char *carray_field, int fragment_index);
int gd_add_lincom(DIRFILE *dirfile, const char *field_name, int n_fields, const char **in_fields, const double *m, const double *b, int fragment_index);
int gd_add_linterp(DIRFILE *dirfile, const char *field_name, const char *in_field, const char *table, int fragment_index);
int gd_add_mplex(DIRFILE *dirfile, const char *field_name, const char *in_field, const char *count_field, int count_val, int period, int fragment_index);
int gd_add_multiply(DIRFILE *dirfile, const char *field_name, const char *in_field1, const char *in_field2, int fragment_index);
int gd_add_phase(DIRFILE *dirfile, const char *field_name, const char *in_field, gd_int64_t shift, int fragment_index);
int gd_add_polynom(DIRFILE *dirfile, const char *field_name, int poly_ord, const char *in_fields, const double *a, int fragment_index );
int gd_add_raw(DIRFILE *dirfile, const char *field_name, gd_type_t data_type, unsigned int spf, int fragment_index);
int gd_add_recip(DIRFILE *dirfile, const char *field_name, const char *in_field, double dividend, int fragment_index);
int gd_add_sarray(DIRFILE *dirfile, const char *field_name, size_t array_len, const char **values,int fragment_index);
int gd_add_sbit(DIRFILE *dirfile, const char *field_name, const char *in_field, int bitnum, int numbits, int fragment_index);
int gd_add_sindir(DIRFILE *dirfile, const char *field_name, const char *index_field, const char *sarray_field, int fragment_index);
int gd_add_string(DIRFILE *dirfile, const char *field_name, const char *value, int fragment_index);
int gd_add_window(DIRFILE *dirfile, const char *field_name, const char *in_field, const char *check_field, gd_windop_t windop, gd_triplet_t threshold, int fragment_index);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide alternatives to using the <b>gd_add</b>(3) or <b>gd_add_spec</b>(3) functions to add a new field of the indicated type to the dirfile specified by <i>dirfile</i>.</p>
<p>In all of these calls, <i>field_name</i> indicates the name of the field to be added. Further, <i>fragment_index</i> is the index of the format specification fragment into which the field should be added. (To convert a fragment index to its file name, see <b>gd_fragmentname</b>(3).) The meaning and allowed types of other arguments may be obtained from the <b>gd_entry</b>(3) and <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5) manual pages.</p>
<p>The <b>gd_add_clincom</b>() and <b>gd_add_cpolynom</b>() functions are identical to <b>gd_add_lincom</b>() and <b>gd_add_polynom</b>(), except they take complex scalar parameters, instead of purely real values.</p>
<p>The <b>gd_add_lincom</b>() and <b>gd_add_clincom</b>() functions takes pointers to three arrays of length <i>n_fields</i> containing the input field names (<i>in_fields</i>), the gain factors (<i>m</i> or <i>cm</i>), and the offset terms (<i>b</i> or <i>cb</i>). Similarly, <b>gd_add_polynom</b>() and <b>gd_add_cpolynom</b>() take an array of length <i>poly_ord</i> + 1 containing the polynomial co-efficients (<i>a</i> or <i>ca</i>).</p>
<p>The <b>gd_add_carray</b>(), <b>gd_add_const</b>(), <b>gd_add_sarray</b>(), and <b>gd_add_string</b>() functions add the field and set the value of the field to <i>value</i>. For <b>gd_add_const</b>() and <b>gd_add_carray</b>(), the <i>const_type</i> argument specifies the storage type for the const, while <i>data_type</i> specifies the data type of the value pointed to by <i>value</i>. For <b>gd_add_sarray</b>(), <i>value</i> should be an array of <i>array_len</i> string pointers.</p>
<p>The <b>gd_int64_t</b> type is a signed 64-bit integer type. The <b>gd_triplet_t</b> type is defined as:</p>

<pre>typedef union {
  gd_int64_t i;
  gd_uint64_t u;
  double r;
} gd_triplet_t;</pre><p>Which element of this <b>gd_triplet_t</b> union to set depends on the operator selected for the <b>WINDOW</b> field. See <b>gd_entry</b>(3) for details.</p>
<p>A metafield may be added to the dirfile either by calling these functions with <i>field_name</i> containing the fully formed &quot;<i>&lt;parent-field&gt;</i>/<i>&lt;meta-field&gt;</i>&quot; field code, or else by using the corresponding <b>gd_madd_</b>...() function (see <b>gd_madd_bit</b>(3), &amp;c.) When adding a metafield with these functions, <i>fragment_index</i> is ignored and GetData will add the new metafield to the same format specification fragment in which the parent field is defined. If the specified parent field name is an alias, the canonical name of the field will be substituted.</p>
<p>All fields added with this interface must contain literal parameters. Fields with scalar fields as parameters cannot be added with these functions. Those fields must be added with <b>gd_add</b>(3) or <b>gd_add_spec</b>(3).</p>
<p>See <b>NOTES</b> below for information on using <b>gd_add_clincom</b>(), <b>gd_add_cpolynom</b>(), and <b>gd_add_crecip</b>() in the C89 GetData API.</p>
 <h2>RETURN VALUE</h2>
<p>On success, any of these functions returns zero. On error, a negative-valued error value is returned. Possible error values are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The <i>field_name</i> contained invalid characters; or it or an input field did not contain the affected fragment's prefix or suffix.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_ENTRY</b></dt> 
<dd>One or more of the field parameters specified was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The <i>fragment_index</i> argument was out of range.</dd> 
<dt><b>GD_E_BAD_TYPE</b></dt> 
<dd>The <i>data_type</i> or <i>const_type</i> argument provided to <b>gd_add_raw</b>() or <b>gd_add_const</b>() was invalid.</dd> 
<dt><b>GD_E_DUPLICATE</b></dt> 
<dd>The <i>field_name</i> provided duplicated that of an already existing field.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the GetData developers.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>(<b>gd_add_raw</b>() only) An I/O error occurred while creating an empty binary file to be associated with a newly added <b>RAW</b> field.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the fragment was protected from change. Or, the creation of a <b>RAW</b> field was attempted and the data of the fragment was protected.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>(<b>gd_add_raw</b>() only) The encoding scheme of the indicated format specification fragment is not known to the library. As a result, the library was unable to create an empty binary file to be associated with a newly added <b>RAW</b> field.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>(<b>gd_add_raw</b>() only) The encoding scheme of the indicated format specification fragment does not support creating an empty binary file to be associated with a newly added <b>RAW</b> field.</dd>
</dl>
<p>The dirfile error may also be retrieved by calling <b>gd_error</b>(3). A descriptive error string for the last error encountered can be obtained from a call to <b>gd_error_string</b>(3).</p>
 <h2>NOTES</h2>
<p>The C89 GetData API provides different prototypes for <b>gd_add_clincom</b>(), <b>gd_add_cpolynom</b>(), and <b>gd_add_crecip</b>():</p>
<p><b>#define GD_C89_API</b> <br/> <b>#include &lt;getdata.h&gt;</b></p>
<p><b>int gd_add_clincom(DIRFILE *</b><i>dirfile</i><b>, const char *</b><i>field_name</i><b>,</b> <b>int </b><i>n_fields</i><b>, const char **</b><i>in_fields</i><b>, const double *</b><i>cm</i><b>,</b> <b>const double *</b><i>cb</i><b>, int </b><i>fragment_index</i><b>);</b></p>
<p><b>int gd_add_cpolynom(DIRFILE *</b><i>dirfile</i><b>, const char *</b><i>field_name</i><b>,</b> <b>int </b><i>poly_ord</i><b>, const char *</b><i>in_fields</i><b>, const double *</b><i>ca</i><b>,</b> <b>int </b><i>fragment_index</i><b>);</b></p>
<p><b>int gd_add_crecip(DIRFILE *</b><i>dirfile</i><b>, const char *</b><i>field_name</i><b>,</b> <b>const char *</b><i>in_field</i><b>, const double </b><i>cdividend[2]</i><b>,</b> <b>int </b><i>fragment_index</i><b>);</b></p>
<p>In this case, the array pointers passed as <i>cm</i>, <i>cb</i> or <i>ca</i> should have twice as many (purely real) elements, consisting of alternating real and imaginary parts for the complex data. That is, for example, <i>ca</i>[0] should be the real part of the first co-efficient, <i>ca</i>[1] the imaginary part of the first co-efficient, <i>ca</i>[2] the real part of the second co-efficient, <i>ca</i>[3] the imaginary part of the second co-efficient, and so on. Similarly, the <i>cdividend</i> parameter becomes a double precision array of length two.</p>
<p>For <b>gd_add_clincom</b>() and <b>gd_add_cpolynom</b>(), these are simply different (but equivalent) declarations of the C99 function entry point. For <b>gd_add_crecip</b>(), however, a different entry point is needed (since the <i>cdividend</i> parameter is passed by reference instead of by value). In the interests of portability, the C89 version of <b>gd_add_crecip</b>() is always available, and may be accessed as <b>gd_add_crecip89</b>(), with the C89 prototype, in both the C99 and C89 APIs.</p>
 <h2>HISTORY</h2>
<p>The functions <b>dirfile_add_bit</b>(), <b>dirfile_add_const</b>(), <b>dirfile_add_lincom</b>(), <b>dirfile_add_linterp</b>(), <b>dirfile_add_multiply</b>(), <b>dirfile_add_phase</b>(), <b>dirfile_add_raw</b>(), and <b>dirfile_add_string</b>() appeared in GetData-0.4.0.</p>
<p>The functions <b>dirfile_add_clincom</b>(), <b>dirfile_add_cpolynom</b>(), <b>dirfile_add_polynom</b>(), and <b>dirfile_add_sbit</b>() appeared in GetData-0.6.0.</p>
<p>In GetData-0.7.0, the functions were renamed to <b>gd_add_bit</b>(), <b>gd_add_clincom</b>(), <b>gd_add_const</b>(), <b>gd_add_cpolynom</b>(), <b>gd_add_lincom</b>(), <b>gd_add_linterp</b>(), <b>gd_add_multiply</b>(), <b>gd_add_phase</b>(), <b>gd_add_polynom</b>(), <b>gd_add_raw</b>(), <b>gd_add_sbit</b>(), and <b>gd_add_string</b>(). The functions <b>gd_add_carray</b>(), <b>gd_add_crecip</b>(), <b>gd_add_divide</b>(), and <b>gd_add_recip</b>() also appeared in this version.</p>
<p>In GetData-0.8.0, these functions first allowed adding metafields by providing the full (slashed) field name. The functions <b>gd_add_mplex</b>() and <b>gd_add_window</b>() also appeared in this version.</p>
<p>In GetData-0.10.0, the error return from these functions changed from -1 to a negative-valued error code. The functions <b>gd_add_indir</b>(), <b>gd_add_sarray</b>(), and <b>gd_add_sindir</b>() also appeared in this version.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_add</b>(3), <b>gd_add_spec</b>(3), <b>gd_entry</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), the corresponding <b>gd_madd_</b>&lt;entry-type&gt; functions (e.g. <b>gd_madd_bit</b>(3)), <b>gd_metaflush</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>

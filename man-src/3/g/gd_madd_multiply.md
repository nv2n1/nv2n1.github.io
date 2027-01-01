---
title: "gd_madd_multiply(3)"
name: "gd_madd_multiply"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_madd_multiply/"
description: "gd_madd_multiply – add a field to a Dirfile"
---

<p>gd_madd_bit, gd_madd_carray, gd_madd_clincom, gd_madd_const, gd_madd_cpolynom, gd_madd_crecip, gd_madd_divide, gd_madd_indir, gd_madd_lincom, gd_madd_linterp, gd_madd_multiply, gd_madd_phase, gd_madd_polynom, gd_madd_recip, gd_madd_sarray, gd_madd_sbit, gd_madd_sindir, gd_madd_string – add a field to a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_madd_bit(DIRFILE *dirfile, const char *parent, const char *field_name, const char *in_field, int bitnum, int numbits);
int gd_madd_carray(DIRFILE *dirfile, const char *parent, const char *field_name, gd_type_t const_type, size_t array_len, gd_type_t data_type, void *value);
int gd_madd_clincom(DIRFILE *dirfile, const char *parent, const char *field_name, int n_fields, const char **in_fields, const double complex *cm, const double complex *cb);
int gd_madd_const(DIRFILE *dirfile, const char *parent, const char *field_name, gd_type_t const_type, gd_type_t data_type, void *value);
int gd_madd_cpolynom(DIRFILE *dirfile, const char *parent, const char *field_name, int poly_ord, const char *in_field, const double complex *ca);
int gd_madd_crecip(DIRFILE *dirfile, const char *parent, const char *field_name, const char *in_field, double complex cdividend, int fragment_index);
int gd_madd_divide(DIRFILE *dirfile, const char *parent, const char *field_name, const char *in_field1, const char *in_field2);
int gd_madd_indir(DIRFILE *dirfile, const char *parent, const char *field_name, const char *index_field, const char *carray_field);
int gd_madd_lincom(DIRFILE *dirfile, const char *parent, const char *field_name, int n_fields, const char **in_fields, const double *m, const double *b);
int gd_madd_linterp(DIRFILE *dirfile, const char *parent, const char *field_name, const char *in_field, const char *table);
int gd_madd_mplex(DIRFILE *dirfile, const char *parent, const char *field_name, const char *in_field, const char *count_field, int count_val, int period);
int gd_madd_multiply(DIRFILE *dirfile, const char *parent, const char *field_name, const char *in_field1, const char *in_field2);
int gd_madd_polynom(DIRFILE *dirfile, const char *parent, const char *field_name, int poly_ord, const char *in_field, const double *a);
int gd_madd_phase(DIRFILE *dirfile, const char *parent, const char *field_name, const char *in_field, gd_int64_t shift);
int gd_madd_recip(DIRFILE *dirfile, const char *parent, const char *field_name, const char *in_field, double dividend, int fragment_index);
int gd_madd_sarray(DIRFILE *dirfile, const char *parent, const char *field_name, size_t array_len ,constchar**"value);
int gd_madd_sbit(DIRFILE *dirfile, const char *parent, const char *field_name, const char *in_field, int bitnum, int numbits);
int gd_madd_sindir(DIRFILE *dirfile, const char *parent, const char *field_name, const char *index_field, const char *sarray_field);
int gd_madd_string(DIRFILE *dirfile, const char *parent, const char *field_name, const char *value);
int gd_madd_window(DIRFILE *dirfile, const char *parent, const char *field_name, const char *in_field, const char *check_field, gd_windop_t windop, gd_triplet_t threshold);</code></pre><h2>DESCRIPTION</h2>
<p>These functions add a new metafield of the indicated type under the parent field given by <i>parent</i> to the dirfile specified by <i>dirfile</i>.</p>
<p>In all of these calls, <i>field_name</i> indicates the name of the field to be added. It should not be the full <i>&lt;parent-field&gt;</i><b>/</b><i>&lt;meta-field&gt;</i> field code. The meaning and valid types of other arguments may be obtained from the <b>gd_entry</b>(3) and <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5) manual pages.</p>
<p>The <b>gd_madd_clincom</b>() and <b>gd_madd_cpolynom</b>() functions are identical to <b>gd_madd_lincom</b>() and <b>gd_madd_polynom</b>(), except they take complex scalar parameters, instead of purely real values.</p>
<p>The <b>gd_madd_lincom</b>() and <b>gd_madd_clincom</b>() functions take pointers to three arrays of length <i>n_fields</i> containing the input field names (<i>in_fields</i>), the gain factors (<i>m</i> or <i>cm</i>), and the offset terms (<i>b</i> or <i>cb</i>). Similarly, <b>gd_madd_polynom</b>() and <b>gd_madd_cpolynom</b>() take an array of length <i>poly_ord</i> + 1 containing the polynomial co-efficients (<i>a</i> or <i>ca</i>).</p>
<p>The <b>gd_madd_carray</b>(), <b>gd_madd_const</b>(), <b>gd_madd_sarray</b>(), and <b>gd_madd_string</b>(), functions both add the field and set the value of the field to <i>value</i>. For <b>gd_madd_const</b>() and <b>gd_madd_carray</b>(), the <i>const_type</i> argument specifies the storage type for the const, while <i>data_type</i> specifies the data type of the value pointed to by <i>value</i>. For <b>gd_madd_sarray</b>(), <i>value</i> should contain <i>array_len</i> string pointers.</p>
<p>The <b>gd_int64_t</b> type is a signed 64-bit integer type. The <b>gd_triplet_t</b> type is defined as:</p>

<pre>typedef union {
  gd_int64_t i;
  gd_uint64_t u;
  double r;
} gd_triplet_t;</pre><p>Which element of this <b>gd_triplet_t</b> union to set depends on the operator selected for the <b>WINDOW</b> field. See <b>gd_entry</b>(3) for details.</p>
<p>All fields added with this interface must contain numerical parameters. Fields with scalar fields as parameters cannot be added with these functions. Those fields must be added with <b>gd_madd</b>(3) or <b>gd_madd_spec</b>(3). See <b>gd_add_bit</b>(3), &amp;c. for an alternate way of adding metafields with explicit parameters.</p>
<p>See <b>NOTES</b> below for information on using <b>gd_madd_clincom</b>(), <b>gd_madd_cpolynom</b>(), and <b>gd_madd_crecip</b>() in the C89 GetData API.</p>
 <h2>RETURN VALUE</h2>
<p>On success, any of these functions returns zero. On error, a negative-valued error code is returned. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The <i>field_name</i> argument contained invalid characters. Alternately, the <i>parent</i> field code was not found, or was already a metafield.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_ENTRY</b></dt> 
<dd>One or more of the field parameters specified was invalid.</dd> 
<dt><b>GD_E_BAD_TYPE</b></dt> 
<dd>The <i>data_type</i> or <i>const_type</i> argument provided to <b>gd_madd_const</b>() or <b>gd_madd_carray</b>() was invalid.</dd> 
<dt><b>GD_E_DUPLICATE</b></dt> 
<dd>The <i>field_name</i> provided duplicated that of an already existing field.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the fragment was protected from change.</dd>
</dl>
<p>The dirfile error may also be retrieved by calling <b>gd_error</b>(3). A descriptive error string for the last error encountered can be obtained from a call to <b>gd_error_string</b>(3).</p>
 <h2>NOTES</h2>
<p>The C89 GetData API provides different prototypes for <b>gd_madd_clincom</b>(),  and <b>gd_madd_crecip</b>():</p>
<p><b>#define GD_C89_API</b> <br/> <b>#include &lt;getdata.h&gt;</b></p>
<p><b>int gd_madd_clincom(DIRFILE *</b><i>dirfile</i><b>, const char *</b><i>parent</i><b>,</b> <b>const char *</b><i>field_name</i><b>, int </b><i>n_fields</i><b>, const char **</b><i>in_fields</i><b>,</b> <b>const double *</b><i>cm</i><b>, const double *</b><i>cb</i><b>);</b></p>
<p><b>int gd_madd_cpolynom(DIRFILE *</b><i>dirfile</i><b>, const char *</b><i>parent</i><b>,</b> <b>const char *</b><i>field_name</i><b>, int </b><i>poly_ord</i><b>, const char *</b><i>in_field</i><b>,</b> <b>const double *</b><i>ca</i><b>);</b></p>
<p><b>int gd_madd_crecip(DIRFILE *</b><i>dirfile</i><b>, const char *</b><i>parent</i><b>,</b> <b>const char *</b><i>field_name</i><b>, const char *</b><i>in_field</i><b>,</b> <b>double </b><i>cdividend[2]</i><b>, int </b><i>fragment_index</i><b>);</b></p>
<p>In this case, the array pointers passed as <i>cm</i>, <i>cb</i> or <i>ca</i> should have twice as many (purely real) elements, consisting of alternating real and imaginary parts for the complex data. That is, for example, <i>ca</i>[0] should be the real part of the first co-efficient, <i>ca</i>[1] the imaginary part of the first co-efficient, <i>ca</i>[2] the real part of the second co-efficient, <i>ca</i>[3] the imaginary part of the second co-efficient, and so on. Similarly, the <i>cdividend</i> parameter becomes a double precision array of length two.</p>
<p>For <b>gd_madd_clincom</b>() and <b>gd_madd_cpolynom</b>(), these are simply different (but equivalent) declarations of the C99 function entry point. For <b>gd_madd_crecip</b>(), however, a different entry point is needed (since the <i>cdividend</i> parameter is passed by reference instead of by value). In the interests of portability, the C89 version of <b>gd_madd_crecip</b>() is always available, and may be accessed as <b>gd_madd_crecip89</b>(), with the C89 prototype, in both the C99 and C89 APIs.</p>
 <h2>HISTORY</h2>
<p>The functions <b>dirfile_madd_bit</b>(), <b>dirfile_madd_const</b>(), <b>dirfile_madd_lincom</b>(), <b>dirfile_madd_linterp</b>(), <b>dirfile_madd_multiply</b>(), <b>dirfile_madd_phase</b>(), and <b>dirfile_madd_string</b>() appeared in GetData-0.4.0.</p>
<p>The functions <b>dirfile_madd_clincom</b>(), <b>dirfile_madd_cpolynom</b>(), <b>dirfile_madd_polynom</b>(), and <b>dirfile_madd_sbit</b>() appeared in GetData-0.6.0.</p>
<p>In GetData-0.7.0, the functions were renamed to <b>gd_madd_bit</b>(), <b>gd_madd_clincom</b>(), <b>gd_madd_const</b>(), <b>gd_madd_cpolynom</b>(), <b>gd_madd_lincom</b>(), <b>gd_madd_linterp</b>(), <b>gd_madd_multiply</b>(), <b>gd_madd_phase</b>(), <b>gd_madd_polynom</b>(), <b>gd_madd_sbit</b>(), and <b>gd_madd_string</b>(). The functions <b>gd_madd_carray</b>(), <b>gd_madd_crecip</b>(), <b>gd_madd_divide</b>(), and <b>gd_madd_recip</b>() also appeared in this version.</p>
<p>In GetData-0.8.0, these functions first allowed adding metafields by providing the full (slashed) field name. The functions <b>gd_madd_mplex</b>() and <b>gd_madd_window</b>() also appeared in this version.</p>
<p>In GetData-0.10.0, the error return from these functions changed from -1 to a negative-valued error code. The functions <b>gd_madd_indir</b>(), <b>gd_madd_sarray</b>(), and <b>gd_madd_sindir</b>() also appeared in this version.</p>
 <h2>SEE ALSO</h2>
<p>the corresponding <b>gd_add_</b>&lt;entry-type&gt; functions (e.g. <b>gd_add_bit</b>(3)), <b>gd_entry</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_madd</b>(3), <b>gd_madd_spec</b>(3), <b>gd_metaflush</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>

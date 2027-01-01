---
title: "gd_entry(3)"
name: "gd_entry"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_entry/"
description: "gd_entry – retrieve a Dirfile field's metadata"
---

<p>gd_entry – retrieve a Dirfile field's metadata</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_entry(DIRFILE *dirfile, const char *field_code, gd_entry_t *entry);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_entry</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and retrieves the metadata associated with the field specified by <i>field_code</i>. If <i>field_code</i> contains a valid representation suffix, the suffix will be ignored.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
<p>The entry will be stored in the gd_entry_t structure indicated by the <i>entry</i> argument, which must be allocated by the caller. Members available in this structure depend on the field type of the field queried. See below for a complete description of this data type.</p>
<p>Strings members in <i>entry</i> filled by this function (including, depending on field type: <i>field</i>, elements of the <i>in_fields</i> and <i>scalar</i> arrays, the <b>LINTERP</b> <i>table</i> member) will by dynamically allocated by <b>gd_entry</b>(). Only strings provided by the gd_entry_t for the particular field type described will be allocated. By default, these strings are allocated using <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3), but this can be changed by specifying an alternate memory manager via <b>gd_alloc_funcs</b>(3). The caller is responsible for deallocating these strings. The <b>gd_free_entry_strings</b>(3) function is provided as a convenience to do this.</p>
<p>If the entry's metadata contains scalar field codes which cannot be dereferenced, the associated numerical field parameter will be initialised to zero. In this case, the <b>GD_EN_CALC</b> flag in the returned entry object will <i>NOT</i> be set.</p>
<p>The returned <i>entry</i> structure, including strings and their pointers may be freely modified by the caller.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_entry</b>() returns zero and writes the field metadata in the supplied gd_entry_t buffer. On error, the supplied gd_entry_t buffer is not modified. In this case, <b>gd_entry</b>() returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>THE ENTRY TYPE</h2>
<p>Members available in the gd_entry_t structure depend on the field type described. All gd_entry_t objects are guaranteed to have at least:</p>
 <pre>typedef struct {
  ...
  const char  *field;          /* field code */
  gd_entype_t  field_type;     /* field type */
  int          fragment_index; /* format fragment index */
  unsigned     flags;          /* entry flags */
  ...
} gd_entry_t;</pre> <p>The <i>field</i> member is the field code of the entry (i.e. its string name). If the call to <b>gd_entry</b>(3) is successful, this will be the field name specified as part of the <i>field_code</i> argument.</p>
<p>The <i>field_type</i> member indicates the field type of the entry. This is an integer type equal to one of the following symbols:</p>
<dl> 
 
<dd><b>GD_BIT_ENTRY</b>, <b>GD_CARRAY_ENTRY</b>, <b>GD_CONST_ENTRY</b>, <b>GD_DIVIDE_ENTRY</b>, <b>GD_INDEX_ENTRY</b>, <b>GD_LINCOM_ENTRY</b>, <b>GD_LINTERP_ENTRY</b>, <b>GD_MPLEX_ENTRY</b>, <b>GD_MULTIPLY_ENTRY</b>, <b>GD_PHASE_ENTRY</b>, <b>GD_POLYNOM_ENTRY</b>, <b>GD_RAW_ENTRY</b>, <b>GD_RECIP_ENTRY</b>, <b>GD_SBIT_ENTRY</b>, <b>GD_STRING_ENTRY</b>, <b>GD_WINDOW_ENTRY</b>.</dd>
</dl>
<p><b>GD_INDEX_ENTRY</b> is a special field type used only for the implicit <i>INDEX</i> field. The other entry types are explained in detail in <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5).</p>
<p>The <i>fragment_index</i> member indicates the format specification fragment in which this field is defined. This is an integer index to the Dirfile's list of parsed format specification fragments. The name of the file corresponding to <i>fragment_index</i> may be obtained by calling <b>gd_fragmentname</b>(3). A value of zero for this field indicates that the field is defined in the primary fragment, the file called <b>format</b> in the root dirfile directory (see <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)).</p>
<p>The <i>flags</i> member is a bitwise or'd collection of the following entry flags:</p>
<dl> 
<dt><b>GD_EN_CALC</b></dt> 
<dd>This bit is set only when the non-literal scalar parameter field codes specified in the <i>scalar</i> member have been resolved, and the corresponding numerical parameter have been initialised with these data. When one or more field code does not exist, or is invalid (ie. when <b>gd_validate</b>(3) would fail on the specified <i>field_code</i> with the error <b>GD_E_BAD_SCALAR</b>), then the unresolved numerical parameters are initialised to zero, and this flag is not be set. If the requested field does not allow non-literal scalar parameters (<b>CARRAY</b>, <b>CONST</b>, <b>DIVIDE</b>, <b>INDEX</b>, <b>LINTERP</b>, <b>MULTIPLY</b>, <b>STRING</b>), the value of this bit is unspecified.</dd> 
<dt><b>GD_EN_COMPSCAL</b></dt> 
<dd>For fields which permit complex valued parameters (<b>LINCOM</b>, <b>POLYNOM</b>, <b>RECIP</b>), this bit is set only when at least one parameter is complex valued. For other field types, the value of this bit is unspecified.</dd> 
<dt><b>GD_EN_HIDDEN</b></dt> 
<dd>This bit is set only when the field has been hidden by the <b>/HIDDEN</b> directive (see <b>gd_hidden</b>(3)).</dd>
</dl>
<p>Remaining fields in the gd_entry_t structure depend on the value of <i>field_type</i>. Callers are advised to check <i>field_type</i> before attempting to access the remaining members. Members for different field types may be stored in the same physical location in core. Accordingly, attempting to access a member not declared for the appropriate field type will have unspecified results.</p>
 <h3>Scalar Parameter Members</h3>
<p>A gd_entry_t describing any field type which permits non-literal scalar field parameters (<b>BIT</b>, <b>LINCOM</b>, <b>MPLEX</b>, <b>PHASE</b>, <b>POLYNOM</b>, <b>RAW</b>, <b>RECIP</b>, <b>SBIT</b>, or <b>WINDOW</b>) will also provide:</p>
 <pre>typedef struct {
  ...
  const char *scalar[GD_MAX_POLY_ORD + 1];   /* param. fields */
  int         scalar_ind[GD_MAX_POLY_ORD + 1];
                                            /* CARRAY indices */
  ...
} gd_entry_t;</pre> <p>Only certain elements of these arrays will be initialised:</p>
<ul> <li>For <b>BIT</b> and <b>SBIT</b> fields, the first element corresponds to <i>bitnum</i> and the second to <i>numbits</i>. The remainder are uninitialised.</li> <li>For <b>LINCOM</b> fields, the first <b>GD_MAX_LINCOM</b> elements correspond to the slopes (<i>cm</i>) and the next <b>GD_MAX_LINCOM</b> elements correspond to the offsets (<i>cb</i>). Only the first <i>n_fields</i> elements of these two sets are initialised. Notably, this means for <i>n_fields</i> &lt; GD_MAX_LINCOM, there will be uninitialised elements in the middle of these arrays between the element corresponding to <i>cm</i>[<i>n_fields</i> - 1] and the element corresponding to <i>cb</i>[0].</li> <li>For <b>MPLEX</b> fields, the first element corresponds to <i>count_val</i> and the second to <i>period</i>. The remainder are uninitialised.</li> <li>For <b>PHASE</b> fields, the first element corresponds to <i>shift</i>. The remainder are uninitialised.</li> <li>For <b>POLYNOM</b> fields, these arrays correspond with the co-efficients <i>ca</i>. Only the first <i>poly_ord</i> + 1 elements are initialised.</li> <li>For <b>RAW</b> fields, the first element corresponds to <i>spf</i>. The remainder are uninitialised.</li> <li>For <b>RECIP</b> fields, the first element corresponds to <i>cdividend</i>. The remainder are uninitialised.</li> <li>For <b>WINDOW</b> fields, the first element corresponds to <i>threshold</i>. The remainder are uninitialised.</li>
</ul>
<p>The <i>scalar</i> parameters are NULL if a literal parameter was used, or else a field code specifying the scalar parameters.</p>
<p>If an element of <i>scalar</i> specifies a <b>CARRAY</b> field, the corresponding <i>scalar_ind</i> will indicate the element of the <b>CARRAY</b> used. For <b>CONST</b> fields, <i>scalar_ind</i> will be -1.</p>
 <h3>BIT and SBIT Members</h3>
<p>A gd_entry_t describing a <b>BIT</b> or <b>SBIT</b> entry, will also provide:</p>
 <pre>typedef struct {
  ...
  const char *in_fields[1];     /* input field code */
  int         bitnum;           /* first bit */
  int         numbits;          /* bit length */
  ...
} gd_entry_t;</pre> <p>The <i>in_fields</i> member is an array of length one containing the input field code.</p>
<p>The <i>bitnum</i> member indicates the number of the first bit (counted from zero) extracted from the input. If this value was specified as a scalar field code, this will be the numerical value of that field, and <i>scalar</i>[0] will contain the field code itself, otherwise <i>scalar</i>[0] will be NULL.</p>
<p>The <i>numbits</i> member indicates the number of bits which are extracted from the input. If this value was specified as a scalar field code, this will be the numerical value of that field, and <i>scalar</i>[1] will contain the field code itself, otherwise <i>scalar</i>[1] will be NULL.</p>
 <h3>CARRAY Members</h3>
<p>A gd_entry_t describing a <b>CARRAY</b> entry, will also provide:</p>
 <pre>typedef struct {
  ...
  gd_type_t  const_type; /* data type in format specification */
  size_t     array_len;  /* length of array data */
  ...
} gd_entry_t;</pre> <p>The <i>const_type</i> member indicates the data type of the constant value stored in the format file metadata. See <b>gd_getdata</b>(3) for a list of valid values that a variable of type <b>gd_type_t</b> may take.</p>
<p>The <i>array_len</i> member gives the number of elements in the array.</p>
 <h3>CONST Members</h3>
<p>A gd_entry_t describing a <b>CONST</b> entry, will also provide:</p>
 <pre>typedef struct {
  ...
  gd_type_t  const_type; /* data type in format specification */
  ...
} gd_entry_t;</pre> <p>The <i>const_type</i> member indicates the data type of the constant value stored in the format file metadata. See <b>gd_getdata</b>(3) for a list of valid values that a variable of type <b>gd_type_t</b> may take.</p>
 <h3>DIVIDE, INDIR, MULTIPLY, and SINDIR Members</h3>
<p>A gd_entry_t describing a <b>DIVIDE</b>, <b>INDIR</b>, <b>MULTIPLY</b>, or <b>SINDIR</b> entry, will also provide:</p>
 <pre>typedef struct {
  ...
  const char *in_fields[2];     /* input field codes */
  ...
} gd_entry_t;</pre> <p>The <i>in_fields</i> member is an array of length two containing the input field codes.</p>
 <h3>INDEX Members</h3>
<p>A gd_entry_t describing an <b>INDEX</b> entry, which is used only for the implicit <i>INDEX</i> field, provides no additional data.</p>
 <h3>LINCOM Members</h3>
<p>A gd_entry_t describing a <b>LINCOM</b> entry, will also provide:</p>
 <pre>typedef struct {
  ...
  int            n_fields;                 /* # of inputs */
  const char    *in_fields[GD_MAX_LINCOM]; /* input fields(s) */
  double complex cm[GD_MAX_LINCOM];        /* scale factor(s) */
  double         m[GD_MAX_LINCOM];         /* scale factor(s) */
  double complex cb[GD_MAX_LINCOM];        /* offset terms(s) */
  double         b[GD_MAX_LINCOM];         /* offset terms(s) */
  ...
} gd_entry_t;</pre> <p>The <i>n_fields</i> member indicates the number of input fields. It will be between one and <b>GD_MAX_LINCOM</b> inclusive. <b>GD_MAX_LINCOM</b> is defined in getdata.h as the maximum number of input fields permitted by a <b>LINCOM</b>.</p>
<p>The <i>in_fields</i> member is an array of length <b>GD_MAX_LINCOM</b> containing the input field code(s). Only the first <i>n_fields</i> elements of this array are initialised. The remaining elements contain uninitialised data.</p>
<p>The <i>cm</i> and <i>cb</i> members are arrays of the scale factor(s) and offset term(s) for the <b>LINCOM</b>. Only the first <i>n_fields</i> elements of these array contain meaningful data. If any of these values were specified as a scalar field code, this will be the numerical value of that field. The field code corresponding to <i>cm</i>[<i>i</i>] will be stored in <i>scalar</i>[<i>i</i>] and the field code associated with <i>cb</i>[<i>i</i>] will be stored in <i>scalar</i>[<i>i</i> + <b>GD_MAX_LINCOM</b>]. Otherwise the corresponding <i>scalar</i> member will be NULL. See <b>NOTES</b> below on changes to the declaration of <i>cm</i> and <i>cb</i> when using the C89 GetData API.</p>
<p>The elements of <i>m</i> and <i>b</i> are the real parts of the corresponding elements of <i>cm</i> and <i>cb</i>.</p>
 <h3>LINTERP Members</h3>
<p>A gd_entry_t describing a <b>LINTERP</b> entry, will also provide:</p>
 <pre>typedef struct {
  ...
  const char *table             /* linterp table filename */
  const char *in_fields[1];     /* input field code */
  ...
} gd_entry_t;</pre> <p>The <i>table</i> member is the pathname to the look up table on disk. This the path as it appars in the format specification. It may be a path relative to the fragment directory. For an canonicalised, absolute version of this path, see <b>gd_linterp_tablename</b>(3).</p>
<p>The <i>in_fields</i> member is an array of length one containing the input field code.</p>
 <h3>MPLEX Members</h3>
<p>A gd_entry_t describing a <b>MPLEX</b> entry, will also provide:</p>
 <pre>typedef struct {
  ...
  const char *in_fields[2];   /* input field codes */
  int         count_val;      /* value of the multiplex index */
  int         period;         /* samples between successive
                                                      indices */
  ...
} gd_entry_t;</pre> <p>The <i>in_fields</i> member contains the field codes of the input field (element 0) and the multiplex index field (element 1).</p>
<p>The <i>count_val</i> member is the value of the multiplex index field when the output field is stored in the input field.</p>
<p>The <i>period</i> member is the number of samples between successive occurrances of <i>count_val</i> in the index vector, or zero, if this is not known or constant. This is only used to determine how far to look back for a starting value for the output field; see <b>gd_mplex_lookback</b>(3).</p>
 <h3>PHASE Members</h3>
<p>A gd_entry_t describing a <b>PHASE</b> entry, will also provide:</p>
 <pre>typedef struct {
  ...
  const char *in_fields[1];     /* input field code */
  gd_int64_t  shift;            /* phase shift */
  ...
} gd_entry_t;</pre> <p>The <i>in_fields</i> member is an array of length one containing the input field code.</p>
<p>The <i>shift</i> member indicates the shift in samples. The <b>gd_int64_t</b> type is a 64-bit signed integer type. A positive value indicates a shift forward in time (towards larger frame numbers). If this value was specified as a scalar field code, this will be the numerical value of that field, and <i>scalar</i>[0] will contain the field code itself, otherwise <i>scalar</i>[0] will be NULL.</p>
 <h3>POLYNOM Members</h3>
<p>A gd_entry_t describing a <b>POLYNOM</b> entry, will also provide:</p>
 <pre>typedef struct {
  ...
  int            poly_ord;                /* polynomial order */
  const char    *in_fields[1];            /* input field(s) */
  double complex ca[GD_MAX_POLY_ORD + 1]; /* co-efficients(s) */
  double         a[GD_MAX_POLY_ORD + 1];  /* co-efficients(s) */
  ...
} gd_entry_t;</pre> <p>The <i>poly_ord</i> member indicates the order of the polynomial. It will be between one and <b>GD_MAX_POLY_ORD</b> inclusive. <b>GD_MAX_POLY_ORD</b> is defined in getdata.h as the maximum order of polynomial permitted by a <b>POLYNOM</b>.</p>
<p>The <i>in_fields</i> member is an array of length one containing the input field code.</p>
<p>The <i>ca</i> members are arrays of the co-efficient(s) for the <b>POLYNOM</b>. Only the first <i>poly_ord</i> + 1 elements of this array contains meaningful data. If any of these values were specified as a scalar field code, this will be the numerical value of that field. The field code corresponding to <i>ca</i>[<i>i</i>] will be stored in <i>scalar</i>[<i>i</i>]. Otherwise the corresponding <i>scalar</i> member will be NULL. See <b>NOTES</b> below on changes to the declaration of <i>ca</i> when using the C89 GetData API.</p>
<p>The elements of <i>a</i> are the real parts of the corresponding elements of <i>ca</i>.</p>
 <h3>RAW Members</h3>
<p>A gd_entry_t describing a <b>RAW</b> entry, will also provide:</p>
 <pre>typedef struct {
  ...
  unsigned int  spf;          /* samples per frame on disk */
  gd_type_t     data_type;    /* data type on disk */
  ...
} gd_entry_t;</pre> <p>The <i>spf</i> member contains the samples per frame of the binary data on disk. If this value was specified as a scalar field code, this will be the numerical value of that field, and <i>scalar</i>[0] will contain the field code itself, otherwise <i>scalar</i>[0] will be NULL.</p>
<p>The <i>data_type</i> member indicates the data type of the binary data on disk. See <b>gd_getdata</b>(3) for a list of valid values that a variable of type <b>gd_type_t</b> may take.</p>
 <h3>RECIP Members</h3>
<p>A gd_entry_t describing a <b>RECIP</b> entry, will also provide:</p>
 <pre>typedef struct {
  ...
  const char    *in_fields[1];         /* input field code */
  double complex cdividend;            /* scalar dividend */
  double         dividend;             /* scalar dividend */
  ...
} gd_entry_t;</pre> <p>The <i>in_fields</i> member is an array of length one containing the input field code.</p>
<p>The <i>cdividend</i> member provides the constant dividend of the computed division. If this value was specified as a scalar field code, this will be the numerical value of that field, and <i>scalar</i>[0] will contain the field code itself, otherwise <i>scalar</i>[0] will be NULL. The <i>dividend</i> member contains the real part of <i>cdividend</i>.</p>
 <h3>STRING Members</h3>
<p>A gd_entry_t describing a <b>STRING</b> entry provides no additional data.</p>
 <h3>WINDOW Members</h3>
<p>A gd_entry_t describing a <b>WINDOW</b> entry, will also provide:</p>
 <pre>typedef struct {
  ...
  const char    *in_fields[2];  /* input field codes */
  gd_windop_t   windop;         /* comparison operator */
  gd_triplet_t  threshold;      /* the value compared against */
  ...
} gd_entry_t;</pre> <p>The <i>in_fields</i> member contains the field codes of the input field (element 0) and the check field (element 1).</p>
<p>The <i>windop</i> member equals one of the following symbols, indicating the particular comparison performed on the check field:</p>
<dl> 
<dt><b>GD_WINDOP_EQ</b></dt> 
<dd>data are extracted when the check field equals <i>threshold</i>;</dd> 
<dt><b>GD_WINDOP_GE</b></dt> 
<dd>data are extracted when the check field is greater than or equal to <i>threshold</i>;</dd> 
<dt><b>GD_WINDOP_GT</b></dt> 
<dd>data are extracted when the check field is strictly greater than <i>threshold</i>;</dd> 
<dt><b>GD_WINDOP_LE</b></dt> 
<dd>data are extracted when the check field is less than or equal to <i>threshold</i>;</dd> 
<dt><b>GD_WINDOP_LT</b></dt> 
<dd>data are extracted when the check field is strictly less than <i>threshold</i>;</dd> 
<dt><b>GD_WINDOP_NE</b></dt> 
<dd>data are extracted when the check field is not equal to <i>threshold</i>;</dd> 
<dt><b>GD_WINDOP_SET</b></dt> 
<dd>data are extracted when at least one bit in <i>threshold</i> is also set in the check field;</dd> 
<dt><b>GD_WINDOP_CLR</b></dt> 
<dd>data are extracted when at least one bit in <i>threshold</i> is not set in the check field.</dd>
</dl>
<p>The <i>threshold</i> is the value against which the check field is compared. The <b>gd_triplet_t</b> type is defined as:</p>
 <pre>typedef union {
  gd_int64_t i;
  gd_uint64_t u;
  double r;
} gd_triplet_t;</pre> <p>The particular element of the union to use depends on the value of <i>windop:</i></p>
<ul> <li>For <b>GD_WINDOP_EQ</b> and <b>GD_WINDOP_NE</b>, the signed integer element, <i>threshold</i><b>.</b><i>i,</i> is set;</li> <li>For <b>GD_WINDOP_SET</b> and <b>GD_WINDOP_CLR</b>, the unsigned integer element, <i>threshold</i><b>.</b><i>u,</i> is set;</li> <li>For all other values of <i>windop</i>, the floating point element, <i>threshold</i><b>.</b><i>r,</i> is set.  </li>
</ul> <h2>NOTES</h2>
<p>When using the C89 GetData API (by defining <b>GD_C89_API</b> before including getdata.h), the data types and names of several of the entry parameters are different. The following table lists the correspondences between members in the C99 and C89 APIs.</p>

<table> <tr> <td colspan="2" style="text-align: center;"><b>C99 API</b></td> <td colspan="2" style="text-align: center;"><b>C89 API</b></td> </tr> <tr> <td style="text-align: right;">int</td> <td>bitnum</td> <td style="text-align: right;">int</td> <td>u.bit.bitnum</td> </tr> <tr> <td style="text-align: right;">int</td> <td>numbits</td> <td style="text-align: right;">int</td> <td>u.bit.numbits</td> </tr> <tr> <td style="text-align: right;">int</td> <td>n_fields</td> <td style="text-align: right;">int</td> <td>u.lincom.n_fields</td> </tr> <tr> <td style="text-align: right;">double complex</td> <td>cm[]</td> <td style="text-align: right;">double</td> <td>u.lincom.cm[][2]</td> </tr> <tr> <td style="text-align: right;">double</td> <td>m[]</td> <td style="text-align: right;">double</td> <td>u.lincom.m[]</td> </tr> <tr> <td style="text-align: right;">double complex</td> <td>cb[]</td> <td style="text-align: right;">double</td> <td>u.lincom.cb[][2]</td> </tr> <tr> <td style="text-align: right;">double</td> <td>b[]</td> <td style="text-align: right;">double</td> <td>u.lincom.b[]</td> </tr> <tr> <td style="text-align: right;">const char*</td> <td>table</td> <td style="text-align: right;">const char*</td> <td>u.linterp.table</td> </tr> <tr> <td style="text-align: right;">int</td> <td>count_val</td> <td style="text-align: right;">int</td> <td>u.mplex.count_val</td> </tr> <tr> <td style="text-align: right;">int</td> <td>period</td> <td style="text-align: right;">int</td> <td>u.mplex.period</td> </tr> <tr> <td style="text-align: right;">gd_int64_t</td> <td>shift</td> <td style="text-align: right;">gd_int64_t</td> <td>u.phase.shift</td> </tr> <tr> <td style="text-align: right;">int</td> <td>poly_ord</td> <td style="text-align: right;">int</td> <td>u.polynom.poly_ord</td> </tr> <tr> <td style="text-align: right;">double complex</td> <td>ca[]</td> <td style="text-align: right;">double</td> <td>u.polynom.ca[][2]</td> </tr> <tr> <td style="text-align: right;">double</td> <td>a[]</td> <td style="text-align: right;">double</td> <td>u.polynom.a[]</td> </tr> <tr> <td style="text-align: right;">unsigned int</td> <td>spf</td> <td style="text-align: right;">unsigned int</td> <td>u.raw.spf</td> </tr> <tr> <td style="text-align: right;">gd_type_t</td> <td>data_type</td> <td style="text-align: right;">gd_type_t</td> <td>u.raw.data_type</td> </tr> <tr> <td style="text-align: right;">double complex</td> <td>cdividend</td> <td style="text-align: right;">double</td> <td>u.recip.cdividend[2]</td> </tr> <tr> <td style="text-align: right;">double</td> <td>dividend</td> <td style="text-align: right;">double</td> <td>u.recip.dividend</td> </tr> <tr> <td style="text-align: right;">gd_type_t</td> <td>const_type</td> <td style="text-align: right;">gd_type_t</td> <td>u.scalar.const_type</td> </tr> <tr> <td style="text-align: right;">size_t</td> <td>array_len</td> <td style="text-align: right;">size_t</td> <td>u.scalar.array_len</td> </tr> <tr> <td style="text-align: right;">gd_windop_t</td> <td>windop</td> <td style="text-align: right;">gd_windop_t</td> <td>u.window.windop</td> </tr> <tr> <td style="text-align: right;">gd_triplet_t</td> <td>threshold</td> <td style="text-align: right;">gd_triplet_t</td> <td>u.window.threshold</td> </tr>
</table>
<p>In the case of complex valued data in the C89 API, the first element of the two-element array is the real part of the complex number, and the second element is the imaginary part.</p>
 <h2>HISTORY</h2>
<p>The <b>get_entry</b>() function appeared in GetData-0.3.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_entry</b>().</p>
<p>In GetData-0.10.0, the error return from these functions changed from -1 to a negative-valued error code.</p>
 <h3>Changes to the gd_entry_t structure</h3>
<p>Field-type specific members have been added to the structure as support for those field types have been introduced to the library:</p>
<ul> <li><b>BIT</b>, <b>LINCOM</b>, <b>LINTERP</b>, <b>MULTIPLY</b>, <b>PHASE</b>, and <b>RAW</b> were supported in GetData-0.3.0 (Dirfile Standards Version 5).</li> <li><b>CONST</b> and <b>STRING</b> entries were introduced in GetData-0.4.0 (Dirfile Standards Version 6); this is also the first version that treats <i>INDEX</i> as a normal field. In earlier versions, trying to retrieve the metadata for the <i>INDEX</i> field would fail.</li> <li><b>POLYNOM</b> and <b>SBIT</b> entries were introduced in GetData-0.6.0 (Dirfile Standards Version 7).</li> <li><b>CARRAY</b>, <b>DIVIDE</b>, and <b>RECIP</b> entries were introduced in GetData-0.7.0 (Dirfile Standards Version 8).</li> <li><b>MPLEX</b> and <b>WINDOW</b> entries were introduced in GetData-0.8.0 (Dirfile Standards Version 9).</li> <li><b>INDIR</b>, <b>SARRAY</b>, and <b>SINDIR</b> entries were introduced in GetData-0.10.0 (Dirfile Standards Version 10).</li>
</ul>
<p>The <i>scalar</i> member appeared in GetData-0.6.0. This release also introduced the complex-valued scalar members (<i>cm</i>, <i>cb</i>, &amp;c.)</p>
<p>The <i>scalar_ind</i> member appeared in GetData-0.7.0. This was also the first release with a working ANSI C (C89) conforming alternate definition.</p>
<p>Before Getdata-0.8.4, the <i>period</i> member for <b>MPLEX</b> data was named <i>count_max</i>.</p>
<p>Before GetData-0.9.0, the <i>flags</i> member is missing. In it's place was:</p>

<p>int comp_scal; /* Scalar parameters are complex-valued */</p>
<p>which was non-zero to indicate complex-valued parameters, which is now indicated by the <b>GD_EN_COMPSCAL</b> flag.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <b>gd_alloc_funcs</b>(3), <b>gd_cbopen</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_field_list</b>(3), <b>gd_fragmentname</b>(3), <b>gd_free_entry_strings</b>(3), <b>gd_linterp_tablename</b>(3) <b>gd_mplex_lookback</b>(3), <b>gd_raw_filename</b>(3), <b>gd_validate</b>(3)</p>

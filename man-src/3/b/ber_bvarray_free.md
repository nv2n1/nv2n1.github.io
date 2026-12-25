---

title: "ber_bvarray_free(3)"
name: "ber_bvarray_free"
section: "3"
letter: "b"
url: "/docs/linux/man/3-ber_bvarray_free/"
description: "ber_int_t, ber_uint_t, ber_len_t, ber_slen_t, ber_tag_t, struct berval, BerValue, BerVarray, BerElement, ber_bvfree, ber_bvecfree, ber_bvecadd, ber_bvarray_free, ber_bvarray_add, ber_bvdup, ber_dupbv, ber_bvstr, ber_bvstrdup, ber_str2bv, ber_alloc_t, ber_init, ber_init2, ber_free – OpenLDAP LBER types and allocation functions"
---

<p>ber_int_t, ber_uint_t, ber_len_t, ber_slen_t, ber_tag_t, struct berval, BerValue, BerVarray, BerElement, ber_bvfree, ber_bvecfree, ber_bvecadd, ber_bvarray_free, ber_bvarray_add, ber_bvdup, ber_dupbv, ber_bvstr, ber_bvstrdup, ber_str2bv, ber_alloc_t, ber_init, ber_init2, ber_free - OpenLDAP LBER types and allocation functions</p> <h2>LIBRARY</h2>
<p>OpenLDAP LBER (liblber, -llber)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lber.h&gt;
typedef impl_tag_t ber_tag_t;
typedef impl_int_t ber_int_t;
typedef impl_uint_t ber_uint_t;
typedef impl_len_t ber_len_t;
typedef impl_slen_t ber_slen_t;
typedef struct berval {
    ber_len_t bv_len;
    char *bv_val;
} BerValue, *BerVarray;
typedef struct berelement BerElement;
void ber_bvfree(struct berval *bv);
void ber_bvecfree(struct berval **bvec);
void ber_bvecadd(struct berval ***bvec, struct
    berval *bv);
void ber_bvarray_free(struct berval
    *bvarray);
void ber_bvarray_add(BerVarray *bvarray, BerValue
    *bv);
struct berval *ber_bvdup(const struct berval
    *bv);
struct berval *ber_dupbv(const struct berval
    *dst, struct berval *src);
struct berval *ber_bvstr(const char
  *str);
struct berval *ber_bvstrdup(const char
  *str);
struct berval *ber_str2bv(const char *str,
    ber_len_t len, int dup, struct berval
    *bv);
BerElement *ber_alloc_t(int options);
BerElement *ber_init(struct berval *bv);
void ber_init2(BerElement *ber, struct berval
    *bv, int options);
void ber_free(BerElement *ber, int
    freebuf);</code></pre><h2>DESCRIPTION</h2>
<p>The following are the basic types and structures defined for use with the Lightweight BER library.</p>
<p><b>ber_int_t</b> is a signed integer of at least 32 bits. It is commonly equivalent to <b>int</b>. <b>ber_uint_t</b> is the unsigned variant of <b>ber_int_t</b>.</p>
<p><b>ber_len_t</b> is an unsigned integer of at least 32 bits used to represent a length. It is commonly equivalent to a <b>size_t</b>. <b>ber_slen_t</b> is the signed variant to <b>ber_len_t</b>.</p>
<p><b>ber_tag_t</b> is an unsigned integer of at least 32 bits used to represent a BER tag. It is commonly equivalent to a <b>unsigned long</b>.</p>
<p>The actual definitions of the integral impl_TYPE_t types are platform specific.</p>
<p><b>BerValue</b>, commonly used as <b>struct berval</b>, is used to hold an arbitrary sequence of octets. <b>bv_val</b> points to <b>bv_len</b> octets. <b>bv_val</b> is not necessarily terminated by a NULL (zero) octet. <b>ber_bvfree</b>() frees a BerValue, pointed to by <i>bv</i>, returned from this API. If <i>bv</i> is NULL, the routine does nothing.</p>
<p><b>ber_bvecfree</b>() frees an array of BerValues (and the array), pointed to by <i>bvec</i>, returned from this API. If <i>bvec</i> is NULL, the routine does nothing. <b>ber_bvecadd</b>() appends the <i>bv</i> pointer to the <i>bvec</i> array. Space for the array is allocated as needed. The end of the array is marked by a NULL pointer.</p>
<p><b>ber_bvarray_free</b>() frees an array of BerValues (and the array), pointed to by <i>bvarray</i>, returned from this API. If <i>bvarray</i> is NULL, the routine does nothing. <b>ber_bvarray_add</b>() appends the contents of the BerValue pointed to by <i>bv</i> to the <i>bvarray</i> array. Space for the new element is allocated as needed. The end of the array is marked by a BerValue with a NULL bv_val field.</p>
<p><b>ber_bvdup</b>() returns a copy of a BerValue. The routine returns NULL upon error (e.g. out of memory). The caller should use <b>ber_bvfree</b>() to deallocate the resulting BerValue. <b>ber_dupbv</b>() copies a BerValue from <i>src</i> to <i>dst</i>. If <i>dst</i> is NULL a new BerValue will be allocated to hold the copy. The routine returns NULL upon error, otherwise it returns a pointer to the copy. If <i>dst</i> is NULL the caller should use <b>ber_bvfree</b>() to deallocate the resulting BerValue, otherwise <b>ber_memfree</b>() should be used to deallocate the <i>dst-&gt;bv_val</i>. (The <b>ber_bvdup</b>() function is internally implemented as ber_dupbv(NULL, bv). <b>ber_bvdup</b>() is provided only for compatibility with an expired draft of the LDAP C API; <b>ber_dupbv</b>() is the preferred interface.)</p>
<p><b>ber_bvstr</b>() returns a BerValue containing the string pointed to by <i>str</i>. <b>ber_bvstrdup</b>() returns a BerValue containing a copy of the string pointed to by <i>str</i>. <b>ber_str2bv</b>() returns a BerValue containing the string pointed to by <i>str</i>, whose length may be optionally specified in <i>len</i>. If <i>dup</i> is non-zero, the BerValue will contain a copy of <i>str</i>. If <i>len</i> is zero, the number of bytes to copy will be determined by <b><a href="/docs/linux/man/3-strlen/">strlen</a></b>(3), otherwise <i>len</i> bytes will be copied. If <i>bv</i> is non-NULL, the result will be stored in the given BerValue, otherwise a new BerValue will be allocated to store the result. NOTE: Both <b>ber_bvstr</b>() and <b>ber_bvstrdup</b>() are implemented as macros using <b>ber_str2bv</b>() in this version of the library.</p>
<p><b>BerElement</b> is an opaque structure used to maintain state information used in encoding and decoding. <b>ber_alloc_t</b>() is used to create an empty BerElement structure. If <b>LBER_USE_DER</b> is specified for the <i>options</i> parameter then data lengths for data written to the BerElement will be encoded in the minimal number of octets required, otherwise they will always be written as four byte values. <b>ber_init</b>() creates a BerElement structure that is initialized with a copy of the data in its <i>bv</i> parameter. <b>ber_init2</b>() initializes an existing BerElement <i>ber</i> using the data in the <i>bv</i> parameter. The data is referenced directly, not copied. The <i>options</i> parameter is the same as for <b>ber_alloc_t</b>(). <b>ber_free</b>() frees a BerElement pointed to by <i>ber</i>. If <i>ber</i> is NULL, the routine does nothing. If <i>freebuf</i> is zero, the internal buffer is not freed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-lber-encode/">lber-encode</a></b>(3), <b><a href="/docs/linux/man/3-lber-decode/">lber-decode</a></b>(3), <b><a href="/docs/linux/man/3-lber-memory/">lber-memory</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>

---
title: "OSSL_PARAM_set_octet_string_or_ptr(3)"
name: "ossl_param_set_octet_string_or_ptr"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_param_set_octet_string_or_ptr/"
description: "OSSL_PARAM_double, OSSL_PARAM_int, OSSL_PARAM_int32, OSSL_PARAM_int64, OSSL_PARAM_long, OSSL_PARAM_size_t, OSSL_PARAM_time_t, OSSL_PARAM_uint, OSSL_PARAM_uint32, OSSL_PARAM_uint64, OSSL_PARAM_ulong, OSSL_PARAM_BN, OSSL_PARAM_utf8_string, OSSL_PARAM_octet_string, OSSL_PARAM_utf8_ptr, OSSL_PARAM_octet_ptr, OSSL_PARAM_END, OSSL_PARAM_DEFN, OSSL_PARAM_construct_double, OSSL_PARAM_construct_int, OSSL_PARAM_construct_int32, OSSL_PARAM_construct_int64, OSSL_PARAM_construct_long, OSSL_PARAM_construct_size_t, OSSL_PARAM_construct_time_t, OSSL_PARAM_construct_uint, OSSL_PARAM_construct_uint32, OSSL_PARAM_construct_uint64, OSSL_PARAM_construct_ulong, OSSL_PARAM_construct_BN, OSSL_PARAM_construct_utf8_string, OSSL_PARAM_construct_utf8_ptr, OSSL_PARAM_construct_octet_string, OSSL_PARAM_construct_octet_ptr, OSSL_PARAM_construct_end, OSSL_PARAM_locate, OSSL_PARAM_locate_const, OSSL_PARAM_get_double, OSSL_PARAM_get_int, OSSL_PARAM_get_int32, OSSL_PARAM_get_int64, OSSL_PARAM_get_long, OSSL_PARAM_get_size_t, OSSL_PARAM_get_time_t, OSSL_PARAM_get_uint, OSSL_PARAM_get_uint32, OSSL_PARAM_get_uint64, OSSL_PARAM_get_ulong, OSSL_PARAM_get_BN, OSSL_PARAM_get_utf8_string, OSSL_PARAM_get_octet_string, OSSL_PARAM_get_utf8_ptr, OSSL_PARAM_get_octet_ptr, OSSL_PARAM_get_utf8_string_ptr, OSSL_PARAM_get_octet_string_ptr, OSSL_PARAM_set_double, OSSL_PARAM_set_int, OSSL_PARAM_set_int32, OSSL_PARAM_set_int64, OSSL_PARAM_set_long, OSSL_PARAM_set_size_t, OSSL_PARAM_set_time_t, OSSL_PARAM_set_uint, OSSL_PARAM_set_uint32, OSSL_PARAM_set_uint64, OSSL_PARAM_set_ulong, OSSL_PARAM_set_BN, OSSL_PARAM_set_utf8_string, OSSL_PARAM_set_octet_string, OSSL_PARAM_set_utf8_ptr, OSSL_PARAM_set_octet_ptr, OSSL_PARAM_set_octet_string_or_ptr, OSSL_PARAM_UNMODIFIED, OSSL_PARAM_modified, OSSL_PARAM_set_all_unmodified – OSSL_PARAM helpers"
---

<p>OSSL_PARAM_double, OSSL_PARAM_int, OSSL_PARAM_int32, OSSL_PARAM_int64, OSSL_PARAM_long, OSSL_PARAM_size_t, OSSL_PARAM_time_t, OSSL_PARAM_uint, OSSL_PARAM_uint32, OSSL_PARAM_uint64, OSSL_PARAM_ulong, OSSL_PARAM_BN, OSSL_PARAM_utf8_string, OSSL_PARAM_octet_string, OSSL_PARAM_utf8_ptr, OSSL_PARAM_octet_ptr, OSSL_PARAM_END, OSSL_PARAM_DEFN, OSSL_PARAM_construct_double, OSSL_PARAM_construct_int, OSSL_PARAM_construct_int32, OSSL_PARAM_construct_int64, OSSL_PARAM_construct_long, OSSL_PARAM_construct_size_t, OSSL_PARAM_construct_time_t, OSSL_PARAM_construct_uint, OSSL_PARAM_construct_uint32, OSSL_PARAM_construct_uint64, OSSL_PARAM_construct_ulong, OSSL_PARAM_construct_BN, OSSL_PARAM_construct_utf8_string, OSSL_PARAM_construct_utf8_ptr, OSSL_PARAM_construct_octet_string, OSSL_PARAM_construct_octet_ptr, OSSL_PARAM_construct_end, OSSL_PARAM_locate, OSSL_PARAM_locate_const, OSSL_PARAM_get_double, OSSL_PARAM_get_int, OSSL_PARAM_get_int32, OSSL_PARAM_get_int64, OSSL_PARAM_get_long, OSSL_PARAM_get_size_t, OSSL_PARAM_get_time_t, OSSL_PARAM_get_uint, OSSL_PARAM_get_uint32, OSSL_PARAM_get_uint64, OSSL_PARAM_get_ulong, OSSL_PARAM_get_BN, OSSL_PARAM_get_utf8_string, OSSL_PARAM_get_octet_string, OSSL_PARAM_get_utf8_ptr, OSSL_PARAM_get_octet_ptr, OSSL_PARAM_get_utf8_string_ptr, OSSL_PARAM_get_octet_string_ptr, OSSL_PARAM_set_double, OSSL_PARAM_set_int, OSSL_PARAM_set_int32, OSSL_PARAM_set_int64, OSSL_PARAM_set_long, OSSL_PARAM_set_size_t, OSSL_PARAM_set_time_t, OSSL_PARAM_set_uint, OSSL_PARAM_set_uint32, OSSL_PARAM_set_uint64, OSSL_PARAM_set_ulong, OSSL_PARAM_set_BN, OSSL_PARAM_set_utf8_string, OSSL_PARAM_set_octet_string, OSSL_PARAM_set_utf8_ptr, OSSL_PARAM_set_octet_ptr, OSSL_PARAM_set_octet_string_or_ptr, OSSL_PARAM_UNMODIFIED, OSSL_PARAM_modified, OSSL_PARAM_set_all_unmodified - OSSL_PARAM helpers</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/params.h&gt;
 /*
  * TYPE in function names is one of:
  * double, int, int32, int64, long, size_t, time_t, uint, uint32, uint64, ulong
  * Corresponding TYPE in function arguments is one of:
  * double, int, int32_t, int64_t, long, size_t, time_t, unsigned int, uint32_t,
  * uint64_t, unsigned long
  */
 #define OSSL_PARAM_TYPE(key, address)
 #define OSSL_PARAM_BN(key, address, size)
 #define OSSL_PARAM_utf8_string(key, address, size)
 #define OSSL_PARAM_octet_string(key, address, size)
 #define OSSL_PARAM_utf8_ptr(key, address, size)
 #define OSSL_PARAM_octet_ptr(key, address, size)
 #define OSSL_PARAM_END
 #define OSSL_PARAM_UNMODIFIED
 #define OSSL_PARAM_DEFN(key, type, addr, sz)    \
    { (key), (type), (addr), (sz), OSSL_PARAM_UNMODIFIED }
 OSSL_PARAM OSSL_PARAM_construct_TYPE(const char *key, TYPE *buf);
 OSSL_PARAM OSSL_PARAM_construct_BN(const char *key, unsigned char *buf,
                                    size_t bsize);
 OSSL_PARAM OSSL_PARAM_construct_utf8_string(const char *key, char *buf,
                                             size_t bsize);
 OSSL_PARAM OSSL_PARAM_construct_octet_string(const char *key, void *buf,
                                              size_t bsize);
 OSSL_PARAM OSSL_PARAM_construct_utf8_ptr(const char *key, char **buf,
                                          size_t bsize);
 OSSL_PARAM OSSL_PARAM_construct_octet_ptr(const char *key, void **buf,
                                           size_t bsize);
 OSSL_PARAM OSSL_PARAM_construct_end(void);
 OSSL_PARAM *OSSL_PARAM_locate(OSSL_PARAM *array, const char *key);
 const OSSL_PARAM *OSSL_PARAM_locate_const(const OSSL_PARAM *array,
                                           const char *key);
 int OSSL_PARAM_get_TYPE(const OSSL_PARAM *p, TYPE *val);
 int OSSL_PARAM_set_TYPE(OSSL_PARAM *p, TYPE val);
 int OSSL_PARAM_get_BN(const OSSL_PARAM *p, BIGNUM **val);
 int OSSL_PARAM_set_BN(OSSL_PARAM *p, const BIGNUM *val);
 int OSSL_PARAM_get_utf8_string(const OSSL_PARAM *p, char **val,
                                size_t max_len);
 int OSSL_PARAM_set_utf8_string(OSSL_PARAM *p, const char *val);
 int OSSL_PARAM_get_octet_string(const OSSL_PARAM *p, void **val,
                                 size_t max_len, size_t *used_len);
 int OSSL_PARAM_set_octet_string(OSSL_PARAM *p, const void *val, size_t len);
 int OSSL_PARAM_get_utf8_ptr(const OSSL_PARAM *p, const char **val);
 int OSSL_PARAM_set_utf8_ptr(OSSL_PARAM *p, const char *val);
 int OSSL_PARAM_get_octet_ptr(const OSSL_PARAM *p, const void **val,
                              size_t *used_len);
 int OSSL_PARAM_set_octet_ptr(OSSL_PARAM *p, const void *val,
                              size_t used_len);
 int OSSL_PARAM_get_utf8_string_ptr(const OSSL_PARAM *p, const char **val);
 int OSSL_PARAM_get_octet_string_ptr(const OSSL_PARAM *p, const void **val,
                                     size_t *used_len);
 int OSSL_PARAM_modified(const OSSL_PARAM *param);
 void OSSL_PARAM_set_all_unmodified(OSSL_PARAM *params);
int OSSL_PARAM_set_octet_string_or_ptr(OSSL_PARAM *p, const void *val,
size_t len);</code></pre><h2>DESCRIPTION</h2>
<p>A collection of utility functions that simplify and add type safety to the <b>OSSL_PARAM</b>(3) arrays. The following <b><i>TYPE</i></b><b></b> names are supported:</p>
<ul> <li>double</li> <li>int</li> <li>int32 (int32_t)</li> <li>int64 (int64_t)</li> <li>long int (long)</li> <li>time_t</li> <li>size_t</li> <li>uint32 (uint32_t)</li> <li>uint64 (uint64_t)</li> <li>unsigned int (uint)</li> <li>unsigned long int (ulong)</li>
</ul>
<p><b>OSSL_PARAM_TYPE()</b> are a series of macros designed to assist initialising an array of <b>OSSL_PARAM</b>(3) structures. Each of these macros defines a parameter of the specified <b><i>TYPE</i></b><b></b> with the provided <i>key</i> and parameter variable <i>address</i>.</p>
<p><b>OSSL_PARAM_utf8_string()</b>, <b>OSSL_PARAM_octet_string()</b>, <b>OSSL_PARAM_utf8_ptr()</b>, <b>OSSL_PARAM_octet_ptr()</b>, <b>OSSL_PARAM_BN()</b> are macros that provide support for defining UTF8 strings, OCTET strings and big numbers. A parameter with name <i>key</i> is defined. The storage for this parameter is at <i>address</i> and is of <i>size</i> bytes.</p>
<p>OSSL_PARAM_END provides an end of parameter list marker. This should terminate all <b>OSSL_PARAM</b>(3) arrays.</p>
<p>The <b>OSSL_PARAM_DEFN()</b> macro provides the ability to construct a single <b>OSSL_PARAM</b>(3) (typically used in the construction of <b>OSSL_PARAM</b> arrays). The <i>key</i>, <i>type</i>, <i>addr</i> and <i>sz</i> arguments correspond to the <i>key</i>, <i>data_type</i>, <i>data</i> and <i>data_size</i> fields of the <b>OSSL_PARAM</b>(3) structure as described on the <b>OSSL_PARAM</b>(3) page.</p>
<p><b>OSSL_PARAM_construct_TYPE()</b> are a series of functions that create <b>OSSL_PARAM</b>(3) records dynamically. A parameter with name <i>key</i> is created. The parameter will use storage pointed to by <i>buf</i> and return size of <i>ret</i>.</p>
<p><b>OSSL_PARAM_construct_BN()</b> is a function that constructs a large integer <b>OSSL_PARAM</b>(3) structure. A parameter with name <i>key</i>, storage <i>buf</i>, size <i>bsize</i> and return size <i>rsize</i> is created.</p>
<p><b>OSSL_PARAM_construct_utf8_string()</b> is a function that constructs a UTF8 string <b>OSSL_PARAM</b>(3) structure. A parameter with name <i>key</i>, storage <i>buf</i> and size <i>bsize</i> is created. If <i>bsize</i> is zero, the string length is determined using <b><a href="/docs/linux/man/3-strlen/">strlen</a></b>(3). Generally pass zero for <i>bsize</i> instead of calling <b><a href="/docs/linux/man/3-strlen/">strlen</a></b>(3) yourself.</p>
<p><b>OSSL_PARAM_construct_octet_string()</b> is a function that constructs an OCTET string <b>OSSL_PARAM</b>(3) structure. A parameter with name <i>key</i>, storage <i>buf</i> and size <i>bsize</i> is created.</p>
<p><b>OSSL_PARAM_construct_utf8_ptr()</b> is a function that constructs a UTF8 string pointer <b>OSSL_PARAM</b>(3) structure. A parameter with name <i>key</i>, storage pointer <i>*buf</i> and size <i>bsize</i> is created.</p>
<p><b>OSSL_PARAM_construct_octet_ptr()</b> is a function that constructs an OCTET string pointer <b>OSSL_PARAM</b>(3) structure. A parameter with name <i>key</i>, storage pointer <i>*buf</i> and size <i>bsize</i> is created.</p>
<p><b>OSSL_PARAM_construct_end()</b> is a function that constructs the terminating <b>OSSL_PARAM</b>(3) structure.</p>
<p><b>OSSL_PARAM_locate()</b> is a function that searches an <i>array</i> of parameters for the one matching the <i>key</i> name.</p>
<p><b>OSSL_PARAM_locate_const()</b> behaves exactly like <b>OSSL_PARAM_locate()</b> except for the presence of <i>const</i> for the <i>array</i> argument and its return value.</p>
<p><b>OSSL_PARAM_get_TYPE()</b> retrieves a value of type <b><i>TYPE</i></b><b></b> from the parameter <i>p</i>. The value is copied to the address <i>val</i>. Type coercion takes place as discussed in the NOTES section.</p>
<p><b>OSSL_PARAM_set_TYPE()</b> stores a value <i>val</i> of type <b><i>TYPE</i></b><b></b> into the parameter <i>p</i>. If the parameter's <i>data</i> field is NULL, then only its <i>return_size</i> field will be assigned the size the parameter's <i>data</i> buffer should have. Type coercion takes place as discussed in the NOTES section.</p>
<p><b>OSSL_PARAM_get_BN()</b> retrieves a BIGNUM from the parameter pointed to by <i>p</i>. The BIGNUM referenced by <i>val</i> is updated and is allocated if <i>*val</i> is NULL.</p>
<p><b>OSSL_PARAM_set_BN()</b> stores the BIGNUM <i>val</i> into the parameter <i>p</i>. If the parameter's <i>data</i> field is NULL, then only its <i>return_size</i> field will be assigned the size the parameter's <i>data</i> buffer should have.</p>
<p><b>OSSL_PARAM_get_utf8_string()</b> retrieves a UTF8 string from the parameter pointed to by <i>p</i>. The string is stored into <i>*val</i> with a size limit of <i>max_len</i>, which must be large enough to accommodate a terminating NUL byte, otherwise this function will fail. If <i>*val</i> is NULL, memory is allocated for the string (including the terminating NUL byte) and <i>max_len</i> is ignored. If memory is allocated by this function, it must be freed by the caller.</p>
<p><b>OSSL_PARAM_set_utf8_string()</b> sets a UTF8 string from the parameter pointed to by <i>p</i> to the value referenced by <i>val</i>. If the parameter's <i>data</i> field isn't NULL, its <i>data_size</i> must indicate that the buffer is large enough to accommodate the string that <i>val</i> points at, not including the terminating NUL byte, or this function will fail. A terminating NUL byte is added only if the parameter's <i>data_size</i> indicates the buffer is longer than the string length, otherwise the string will not be NUL terminated. If the parameter's <i>data</i> field is NULL, then only its <i>return_size</i> field will be assigned the minimum size the parameter's <i>data</i> buffer should have to accommodate the string, not including a terminating NUL byte.</p>
<p><b>OSSL_PARAM_get_octet_string()</b> retrieves an OCTET string from the parameter pointed to by <i>p</i>. The OCTETs are either stored into <i>*val</i> with a length limit of <i>max_len</i> or, in the case when <i>*val</i> is NULL, memory is allocated and <i>max_len</i> is ignored. <i>*used_len</i> is populated with the number of OCTETs stored. If <i>val</i> is NULL then the OCTETS are not stored, but <i>*used_len</i> is still populated. If memory is allocated by this function, it must be freed by the caller.</p>
<p><b>OSSL_PARAM_set_octet_string()</b> sets an OCTET string from the parameter pointed to by <i>p</i> to the value referenced by <i>val</i>. If the parameter's <i>data</i> field is NULL, then only its <i>return_size</i> field will be assigned the size the parameter's <i>data</i> buffer should have.</p>
<p><b>OSSL_PARAM_get_utf8_ptr()</b> retrieves the UTF8 string pointer from the parameter referenced by <i>p</i> and stores it in <i>*val</i>.</p>
<p><b>OSSL_PARAM_set_utf8_ptr()</b> sets the UTF8 string pointer in the parameter referenced by <i>p</i> to the values <i>val</i>.</p>
<p><b>OSSL_PARAM_get_octet_ptr()</b> retrieves the OCTET string pointer from the parameter referenced by <i>p</i> and stores it in <i>*val</i>. The length of the OCTET string is stored in <i>*used_len</i>.</p>
<p><b>OSSL_PARAM_set_octet_ptr()</b> sets the OCTET string pointer in the parameter referenced by <i>p</i> to the values <i>val</i>. The length of the OCTET string is provided by <i>used_len</i>.</p>
<p><b>OSSL_PARAM_get_utf8_string_ptr()</b> retrieves the pointer to a UTF8 string from the parameter pointed to by <i>p</i>, and stores that pointer in <i>*val</i>. This is different from <b>OSSL_PARAM_get_utf8_string()</b>, which copies the string.</p>
<p><b>OSSL_PARAM_get_octet_string_ptr()</b> retrieves the pointer to a octet string from the parameter pointed to by <i>p</i>, and stores that pointer in <i>*val</i>, along with the string's length in <i>*used_len</i>. This is different from <b>OSSL_PARAM_get_octet_string()</b>, which copies the string.</p>
<p>The OSSL_PARAM_UNMODIFIED macro is used to detect if a parameter was set. On creation, via either the macros or construct calls, the <i>return_size</i> field is set to this. If the parameter is set using the calls defined herein, the <i>return_size</i> field is changed.</p>
<p><b>OSSL_PARAM_modified()</b> queries if the parameter <i>param</i> has been set or not using the calls defined herein.</p>
<p><b>OSSL_PARAM_set_all_unmodified()</b> resets the unused indicator for all parameters in the array <i>params</i>.</p>
<p><b>OSSL_PARAM_set_octet_string_or_ptr()</b> sets an OCTET string or string pointer from the parameter pointed to by <i>p</i> to the value referenced by <i>val</i>. If <i>p</i> is an OCTET string and the parameter's <i>data</i> field is NULL, then only its <i>return_size</i> field will be assigned the size the parameter's <i>data</i> buffer should have. The length of the OCTET string is provided by <i>len</i>.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_PARAM_construct_TYPE()</b>, <b>OSSL_PARAM_construct_BN()</b>, <b>OSSL_PARAM_construct_utf8_string()</b>, <b>OSSL_PARAM_construct_octet_string()</b>, <b>OSSL_PARAM_construct_utf8_ptr()</b> and <b>OSSL_PARAM_construct_octet_ptr()</b> return a populated <b>OSSL_PARAM</b>(3) structure.</p>
<p><b>OSSL_PARAM_locate()</b> and <b>OSSL_PARAM_locate_const()</b> return a pointer to the matching <b>OSSL_PARAM</b>(3) object. They return NULL on error or when no object matching <i>key</i> exists in the <i>array</i>.</p>
<p><b>OSSL_PARAM_modified()</b> returns 1 if the parameter was set and 0 otherwise.</p>
<p>All other functions return 1 on success and 0 on failure.</p> <h2>NOTES</h2>
<p>Native types will be converted as required only if the value is exactly representable by the target type or parameter. Apart from that, the functions must be used appropriately for the expected type of the parameter.</p>
<p><b>OSSL_PARAM_get_BN()</b> and <b>OSSL_PARAM_set_BN()</b> only support nonnegative <b>BIGNUM</b>s when the desired data type is <b>OSSL_PARAM_UNSIGNED_INTEGER</b>. <b>OSSL_PARAM_construct_BN()</b> currently constructs an <b>OSSL_PARAM</b>(3) structure with the data type <b>OSSL_PARAM_UNSIGNED_INTEGER</b>.</p>
<p>For <b>OSSL_PARAM_construct_utf8_ptr()</b> and <b>OSSL_PARAM_consstruct_octet_ptr()</b>, <i>bsize</i> is not relevant if the purpose is to send the <b>OSSL_PARAM</b>(3) array to a <i>responder</i>, i.e. to get parameter data back. In that case, <i>bsize</i> can safely be given zero. See &quot;DESCRIPTION&quot; in <b>OSSL_PARAM</b>(3) for further information on the possible purposes.</p> <h2>EXAMPLES</h2>
<p>Reusing the examples from <b>OSSL_PARAM</b>(3) to just show how <b>OSSL_PARAM</b>(3) arrays can be handled using the macros and functions defined herein.</p> <h3>Example 1</h3>
<p>This example is for setting parameters on some object:</p>

<pre>    #include &lt;openssl/core.h&gt;
    const char *foo = &quot;some string&quot;;
    size_t foo_l = strlen(foo);
    const char bar[] = &quot;some other string&quot;;
    const OSSL_PARAM set[] = {
        OSSL_PARAM_utf8_ptr(&quot;foo&quot;, &amp;foo, foo_l),
        OSSL_PARAM_utf8_string(&quot;bar&quot;, bar, sizeof(bar) - 1),
        OSSL_PARAM_END
    };
</pre> <h3>Example 2</h3>
<p>This example is for requesting parameters on some object, and also demonstrates that the requester isn't obligated to request all available parameters:</p>

<pre>    const char *foo = NULL;
    char bar[1024];
    OSSL_PARAM request[] = {
        OSSL_PARAM_utf8_ptr(&quot;foo&quot;, &amp;foo, 0),
        OSSL_PARAM_utf8_string(&quot;bar&quot;, bar, sizeof(bar)),
        OSSL_PARAM_END
    };
</pre>
<p>A <i>responder</i> that receives this array (as &quot;params&quot; in this example) could fill in the parameters like this:</p>

<pre>    /* OSSL_PARAM *params */
    OSSL_PARAM *p;
    if ((p = OSSL_PARAM_locate(params, &quot;foo&quot;)) != NULL)
        OSSL_PARAM_set_utf8_ptr(p, &quot;foo value&quot;);
    if ((p = OSSL_PARAM_locate(params, &quot;bar&quot;)) != NULL)
        OSSL_PARAM_set_utf8_string(p, &quot;bar value&quot;);
    if ((p = OSSL_PARAM_locate(params, &quot;cookie&quot;)) != NULL)
        OSSL_PARAM_set_utf8_ptr(p, &quot;cookie value&quot;);
</pre> <h3>Example 3</h3>
<p>This example shows a special case where <i>-Wincompatible-pointer-types-discards-qualifiers</i> may be set during compilation. The value for <i>buf</i> cannot be a <i>const char *</i> type string. An alternative in this case would be to use <b>OSSL_PARAM</b> macro abbreviated calls rather than the specific callers which allows you to define the sha1 argument as a standard character array (<i>char[]</i>).</p>
<p>For example, this code:</p>

<pre>    OSSL_PARAM params[2];
    params[0] = OSSL_PARAM_construct_utf8_string(&quot;digest&quot;, &quot;SHA1&quot;, 0);
    params[1] = OSSL_PARAM_construct_end();
</pre>
<p>Can be made compatible with the following version:</p>

<pre>    char sha1[] = &quot;SHA1&quot;; /* sha1 is defined as char[] in this case */
    OSSL_PARAM params[2];
    params[0] = OSSL_PARAM_construct_utf8_string(&quot;digest&quot;, sha1, 0);
    params[1] = OSSL_PARAM_construct_end();
</pre> <h2>SEE ALSO</h2>
<p><b>openssl-core.h</b>(7), <b>OSSL_PARAM</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.0.</p>
<p>OSSL_PARAM_set_octet_string_or_ptr was added in OpenSSL 3.6.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

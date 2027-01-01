---
title: "coap_delete_bin_const(3)"
name: "coap_delete_bin_const"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_delete_bin_const/"
description: "coap_delete_bin_const – Work with CoAP string functions"
---

<p>coap_string, coap_new_string, coap_delete_string, coap_new_str_const, coap_delete_str_const, coap_new_binary, coap_delete_binary, coap_resize_binary, coap_new_bin_const, coap_delete_bin_const, coap_make_str_const, coap_string_equal, coap_binary_equal - Work with CoAP string functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
coap_string_t *coap_new_string(size_t size);
void coap_delete_string(coap_string_t *string);
coap_str_const_t *coap_new_str_const(const uint8_t *data, size_t size);
void coap_delete_str_const(coap_str_const_t *string);
coap_str_const_t *coap_make_str_const(const char *string);
int coap_string_equal(coap_string_t *string1, coap_string_t *string2);
coap_binary_t *coap_new_binary(size_t size);
void coap_delete_binary(coap_binary_t *binary);
coap_binary_t *coap_resize_binary(coap_binary_t *binary, size_t new_size);
coap_bin_const_t *coap_new_bin_const(const uint8_t *data, size_t size);
void coap_delete_bin_const(coap_bin_const_t *binary);
int coap_binary_equal(coap_binary_t *binary1, coap_binary_t *binary2);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>There is support for storing strings (usually readable data) and for storing binary data. These are used by a number of functions and provide the information in some of the callbacks.</p>
<p>There are 4 supported string/binary types as follows</p>
 <pre>/*
 * Coap string data definition
 */
typedef struct coap_string_t {
  size_t length;    /* length of string */
  uint8_t *s;       /* string data */
} coap_string_t;
/*
 * Coap string data definition with const data
 */
typedef struct coap_str_const_t {
  size_t length;    /* length of string */
  const uint8_t *s; /* read-only string data */
} coap_str_const_t;
/*
 * Coap binary data definition
 */
typedef struct coap_binary_t {
  size_t length;    /* length of binary data */
  uint8_t *s;       /* binary data */
} coap_binary_t;
/*
 * Coap binary data definition with const data
 */
typedef struct coap_bin_const_t {
  size_t length;    /* length of binary data */
  const uint8_t *s; /* read-only binary data */
} coap_bin_const_t;</pre> <h2>FUNCTIONS</h2>
<p><b>Function: coap_new_string()</b></p>
<p>The <b>coap_new_string</b>() function allocates a new coap_string_t of <i>size</i> where <i>s</i> points to uninitialized data of length <i>size</i> with an extra trailing NULL at <i>size</i> + 1. <i>length</i> is set to <i>size</i>.</p>
<p><b>Function: coap_delete_string()</b></p>
<p>The <b>coap_delete_string</b>() function is used to delete the coap_string_t created by <b>coap_new_string</b>().</p>
<p><b>Function: coap_new_str_const()</b></p>
<p>The <b>coap_new_str_const</b>() function allocates a coap_str_const_t of <i>size</i> where <i>s</i> is filled in with <i>data</i> and has a trailing NULL added. <i>length</i> is set to <i>size</i>. <i>s</i> is read-only.</p>
<p><b>Function: coap_delete_str_const()</b></p>
<p>The <b>coap_delete_str_const</b>() function is used to delete the coap_str_const_t created by <b>coap_new_str_const</b>().</p>
<p><b>Function: coap_make_str_const()</b></p>
<p>The <b>coap_make_str_const</b>() function is used to take some read-only text and uses a static coap_str_const_t for use in different function calls. There are two static entries that are cycled through so that a single function call can call <b>coap_make_str_const</b>() twice.</p>
<p><b>Function: coap_string_equal()</b></p>
<p>The <b>coap_string_equal</b>() function is used to compare two different string objects <i>string1</i> and <i>string2</i>.</p>
<p><b>Function: coap_new_binary()</b></p>
<p>The <b>coap_new_binary</b>() function allocates a new coap_binary_t of <i>size</i> where <i>s</i> points to uninitialized data of length <i>size</i>. <i>length</i> is set to <i>size</i>.</p>
<p><b>Function: coap_resize_binary()</b></p>
<p>The <b>coap_resize_binary</b>() function is used resize the size of <i>s</i> to the new size of <i>new_size</i>. The data between the old <i>length</i> and the <i>new_size</i> is unitialized. <i>length</i> is set to <i>new_size</i>.</p>
<p><b>Function: coap_delete_binary()</b></p>
<p>The <b>coap_delete_binary</b>() function is used to delete the coap_binary_t created by <b>coap_new_binary</b>().</p>
<p><b>Function: coap_new_bin_const()</b></p>
<p>The <b>coap_new_bin_const</b>() function allocates a coap_bin_const_t of <i>size</i> where <i>s</i> is filled in with in with <i>data</i> and has a trailing NULL added. <i>length</i> is set to <i>size</i>. <i>s</i> is read-only.</p>
<p><b>Function: coap_delete_bin_const()</b></p>
<p>The <b>coap_delete_bin_const</b>() function is used to delete the coap_bin_const_t created by <b>coap_new_bin_const</b>().</p>
<p><b>Function: coap_binary_equal()</b></p>
<p>The <b>coap_binary_equal</b>() function is used to compare two different binary objects <i>binary1</i> and <i>binary2</i>.</p> <h2>RETURN VALUES</h2>
<p><b>coap_new_string</b>() returns a pointer to an allocated coap_string_t or NULL if there was a failure.</p>
<p><b>coap_new_str_const</b>() returns a pointer to an allocated coap_str_const_t or NULL if there was a failure.</p>
<p><b>coap_make_str_const</b>() returns a pointer to a structure in static memory that has a pointer to the provided string.</p>
<p><b>coap_new_binary</b>() returns a pointer to an allocated coap_binary_t or NULL if there was a failure.</p>
<p><b>coap_resize_binary</b>() returns a pointer to an re-allocated coap_binary_t or NULL if there was a failure.</p>
<p><b>coap_new_bin_const</b>() returns a pointer to an allocated coap_bin_const_t or NULL if there was a failure.</p>
<p><b>coap_string_equal</b>() and <b>coap_binary_equal</b>() return 1 on a precise match, else 0.</p> <h2>SEE ALSO</h2>
<p><b>coap_attribute</b>(3), <b>coap_context</b>(3), <b>coap_handler</b>(3), <b>coap_pdu_setup</b>(3) and <b>coap_resource</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>

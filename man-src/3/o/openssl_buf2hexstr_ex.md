---
title: "OPENSSL_buf2hexstr_ex(3)"
name: "openssl_buf2hexstr_ex"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_buf2hexstr_ex/"
description: "OPENSSL_hexchar2int, OPENSSL_hexstr2buf_ex, OPENSSL_hexstr2buf, OPENSSL_buf2hexstr_ex, OPENSSL_buf2hexstr – Hex encoding and decoding functions"
---

<p>OPENSSL_hexchar2int, OPENSSL_hexstr2buf_ex, OPENSSL_hexstr2buf, OPENSSL_buf2hexstr_ex, OPENSSL_buf2hexstr – Hex encoding and decoding functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crypto.h&gt;
 int OPENSSL_hexchar2int(unsigned char c);
 int OPENSSL_hexstr2buf_ex(unsigned char *buf, size_t buf_n, long *buflen,
                           const char *str, const char sep);
 unsigned char *OPENSSL_hexstr2buf(const char *str, long *len);
 int OPENSSL_buf2hexstr_ex(char *str, size_t str_n, size_t *strlength,
                           const unsigned char *buf, long buflen,
                           const char sep);
 char *OPENSSL_buf2hexstr(const unsigned char *buf, long buflen);</code></pre><h2>DESCRIPTION</h2>
<p><b>OPENSSL_hexchar2int()</b> converts a hexadecimal character to its numeric equivalent.</p>
<p><b>OPENSSL_hexstr2buf_ex()</b> decodes the hex string <b>str</b> and places the resulting string of bytes in the given <i>buf</i>. The character <i>sep</i> is the separator between the bytes, setting this to '\0' means that there is no separator. <i>buf_n</i> gives the size of the buffer. If <i>buflen</i> is not NULL, it is filled in with the result length. To find out how large the result will be, call this function with NULL for <i>buf</i>. Colons between two-character hex &quot;bytes&quot; are accepted and ignored. An odd number of hex digits is an error.</p>
<p><b>OPENSSL_hexstr2buf()</b> does the same thing as <b>OPENSSL_hexstr2buf_ex()</b>, but allocates the space for the result, and returns the result. It uses a default separator of ':'. The memory is allocated by calling <b>OPENSSL_malloc()</b> and should be released by calling <b>OPENSSL_free()</b>.</p>
<p><b>OPENSSL_buf2hexstr_ex()</b> encodes the contents of the given <i>buf</i> with length <i>buflen</i> and places the resulting hexadecimal character string in the given <i>str</i>. The character <i>sep</i> is the separator between the bytes, setting this to '\0' means that there is no separator. <i>str_n</i> gives the size of the of the string buffer. If <i>strlength</i> is not NULL, it is filled in with the result length. To find out how large the result will be, call this function with NULL for <i>str</i>.</p>
<p><b>OPENSSL_buf2hexstr()</b> does the same thing as <b>OPENSSL_buf2hexstr_ex()</b>, but allocates the space for the result, and returns the result. It uses a default separator of ':'. The memory is allocated by calling <b>OPENSSL_malloc()</b> and should be released by calling <b>OPENSSL_free()</b>.</p> <h2>RETURN VALUES</h2>
<p>OPENSSL_hexchar2int returns the value of a decoded hex character, or -1 on error.</p>
<p><b>OPENSSL_buf2hexstr()</b> and <b>OPENSSL_hexstr2buf()</b> return a pointer to allocated memory, or NULL on error.</p>
<p><b>OPENSSL_buf2hexstr_ex()</b> and <b>OPENSSL_hexstr2buf_ex()</b> return 1 on success, or 0 on error.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

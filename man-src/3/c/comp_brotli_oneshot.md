---
title: "COMP_brotli_oneshot(3)"
name: "comp_brotli_oneshot"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comp_brotli_oneshot/"
description: "COMP_CTX_new, COMP_CTX_get_method, COMP_CTX_get_type, COMP_get_type, COMP_get_name, COMP_CTX_free, COMP_compress_block, COMP_expand_block, COMP_zlib, COMP_zlib_oneshot, COMP_brotli, COMP_brotli_oneshot, COMP_zstd, COMP_zstd_oneshot, BIO_f_zlib, BIO_f_brotli, BIO_f_zstd – Compression support"
---

<p>COMP_CTX_new, COMP_CTX_get_method, COMP_CTX_get_type, COMP_get_type, COMP_get_name, COMP_CTX_free, COMP_compress_block, COMP_expand_block, COMP_zlib, COMP_zlib_oneshot, COMP_brotli, COMP_brotli_oneshot, COMP_zstd, COMP_zstd_oneshot, BIO_f_zlib, BIO_f_brotli, BIO_f_zstd - Compression support</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/comp.h&gt;
 COMP_CTX *COMP_CTX_new(COMP_METHOD *meth);
 void COMP_CTX_free(COMP_CTX *ctx);
 const COMP_METHOD *COMP_CTX_get_method(const COMP_CTX *ctx);
 int COMP_CTX_get_type(const COMP_CTX* comp);
 int COMP_get_type(const COMP_METHOD *meth);
 const char *COMP_get_name(const COMP_METHOD *meth);
 int COMP_compress_block(COMP_CTX *ctx, unsigned char *out, int olen,
                         unsigned char *in, int ilen);
 int COMP_expand_block(COMP_CTX *ctx, unsigned char *out, int olen,
                       unsigned char *in, int ilen);
 COMP_METHOD *COMP_zlib(void);
 COMP_METHOD *COMP_zlib_oneshot(void);
 COMP_METHOD *COMP_brotli(void);
 COMP_METHOD *COMP_brotli_oneshot(void);
 COMP_METHOD *COMP_zstd(void);
 COMP_METHOD *COMP_zstd_oneshot(void);
 const BIO_METHOD *BIO_f_zlib(void);
 const BIO_METHOD *BIO_f_brotli(void);
 const BIO_METHOD *BIO_f_zstd(void);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide compression support for OpenSSL. Compression is used within the OpenSSL library to support TLS record and certificate compression.</p>
<p><b>COMP_CTX_new()</b> is used to create a new <b>COMP_CTX</b> structure used to compress data.</p>
<p><b>COMP_CTX_free()</b> is used to free the returned <b>COMP_CTX</b>. If the argument is NULL, nothing is done.</p>
<p><b>COMP_CTX_get_method()</b> returns the <b>COMP_METHOD</b> of the given <i>ctx</i>.</p>
<p><b>COMP_CTX_get_type()</b> and <b>COMP_get_type()</b> return the NID for the <b>COMP_CTX</b> and <b>COMP_METHOD</b>, respectively. <b>COMP_get_name()</b> returns the name of the algorithm of the given <b>COMP_METHOD</b>.</p>
<p><b>COMP_compress_block()</b> compresses <b>ilen</b> bytes from the buffer <i>in</i> into the buffer <b>out</b> of size <i>olen</i> using the algorithm specified by <i>ctx</i>.</p>
<p><b>COMP_expand_block()</b> expands <i>ilen</i> bytes from the buffer <i>in</i> into the buffer <i>out</i> of size <i>olen</i> using the algorithm specified by <i>ctx</i>.</p>
<p>Methods (<b>COMP_METHOD</b>) may be specified by one of these functions. These functions will be available even if their corresponding compression algorithm is not configured into the OpenSSL library. In such a case, NULL will be returned.</p>
<ul> <li><b>COMP_zlib()</b> returns a <b>COMP_METHOD</b> for stream-based ZLIB compression.</li> <li><b>COMP_zlib_oneshot()</b> returns a <b>COMP_METHOD</b> for one-shot ZLIB compression.</li> <li><b>COMP_brotli()</b> returns a <b>COMP_METHOD</b> for stream-based Brotli compression.</li> <li><b>COMP_brotli_oneshot()</b> returns a <b>COMP_METHOD</b> for one-shot Brotli compression.</li> <li><b>COMP_zstd()</b> returns a <b>COMP_METHOD</b> for stream-based Zstandard compression.</li> <li><b>COMP_zstd_oneshot()</b> returns a <b>COMP_METHOD</b> for one-shot Zstandard compression.</li>
</ul>
<p><b>BIO_f_zlib()</b>, <b>BIO_f_brotli()</b> <b>BIO_f_zstd()</b> each return a <b>BIO_METHOD</b> that may be used to create a <b>BIO</b> via <b>BIO_new(3)</b> to read and write compressed files or streams. The functions are only available if the corresponding algorithm is compiled into the OpenSSL library. NULL may be returned if the algorithm fails to load dynamically.</p> <h2>NOTES</h2>
<p>While compressing non-compressible data, the output may be larger than the input. Care should be taken to size output buffers appropriate for both compression and expansion.</p>
<p>Compression support and compression algorithms must be enabled and built into the library before use. Refer to the INSTALL.md file when configuring OpenSSL.</p>
<p>ZLIB may be found at &lt;https://zlib.net&gt;</p>
<p>Brotli may be found at &lt;https://github.com/google/brotli&gt;.</p>
<p>Zstandard may be found at &lt;https://github.com/facebook/zstd&gt;.</p>
<p>Compression of SSL/TLS records is not recommended, as it has been shown to lead to the CRIME attack &lt;https://en.wikipedia.org/wiki/CRIME&gt;. It is disabled by default, and may be enabled by clearing the SSL_OP_NO_COMPRESSION option and setting the security level as appropriate. See the documentation for the <b>SSL_CTX_set_options</b>(3) and <b>SSL_set_options</b>(3) functions.</p>
<p>Compression is also used to support certificate compression as described in RFC8879 &lt;https://datatracker.ietf.org/doc/html/rfc8879&gt;. It may be disabled via the SSL_OP_NO_TX_CERTIFICATE_COMPRESSION and SSL_OP_NO_RX_CERTIFICATE_COMPRESSION options of the <b>SSL_CTX_set_options</b>(3) or <b>SSL_set_options</b>(3) functions.</p>
<p><b>COMP_zlib()</b>, <b>COMP_brotli()</b> and <b>COMP_zstd()</b> are stream-based compression methods. Internal state (including compression dictionary) is maintained between calls. If an error is returned, the stream is corrupted, and should be closed.</p>
<p><b>COMP_zlib_oneshot()</b>, <b>COMP_brotli_oneshot()</b> and <b>COMP_zstd_oneshot()</b> are not stream-based. These methods do not maintain state between calls. An error in one call does not affect future calls.</p> <h2>RETURN VALUES</h2>
<p><b>COMP_CTX_new()</b> returns a <b>COMP_CTX</b> on success, or NULL on failure.</p>
<p><b>COMP_CTX_get_method()</b>, <b>COMP_zlib()</b>, <b>COMP_zlib_oneshot()</b>, <b>COMP_brotli()</b>, <b>COMP_brotli_oneshot()</b>, <b>COMP_zstd()</b>, and <b>COMP_zstd_oneshot()</b> return a <b>COMP_METHOD</b> on success, or NULL on failure.</p>
<p><b>COMP_CTX_get_type()</b> and <b>COMP_get_type()</b> return a NID value. On failure, NID_undef is returned.</p>
<p><b>COMP_compress_block()</b> and <b>COMP_expand_block()</b> return the number of bytes stored in the output buffer <i>out</i>. This may be 0. On failure, -1 is returned.</p>
<p><b>COMP_get_name()</b> returns a <b>const char *</b> that must not be freed on success, or NULL on failure.</p>
<p><b>BIO_f_zlib()</b>, <b>BIO_f_brotli()</b> and <b>BIO_f_zstd()</b> return NULL on error, and a <b>BIO_METHOD</b> on success.</p> <h2>SEE ALSO</h2>
<p><b>BIO_new</b>(3), <b>SSL_CTX_set_options</b>(3), <b>SSL_set_options</b>(3)</p> <h2>HISTORY</h2>
<p>Brotli and Zstandard functions were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

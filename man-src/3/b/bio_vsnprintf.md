---
title: "BIO_vsnprintf(3)"
name: "bio_vsnprintf"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_vsnprintf/"
description: "BIO_printf, BIO_vprintf, BIO_snprintf, BIO_vsnprintf – formatted output to a BIO"
---

<p>BIO_printf, BIO_vprintf, BIO_snprintf, BIO_vsnprintf – formatted output to a BIO</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 int BIO_printf(BIO *bio, const char *format, ...);
 int BIO_vprintf(BIO *bio, const char *format, va_list args);
 int BIO_snprintf(char *buf, size_t n, const char *format, ...);
 int BIO_vsnprintf(char *buf, size_t n, const char *format, va_list args);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_printf()</b> is similar to the standard C <b>printf()</b> function, except that the output is sent to the specified BIO, <i>bio</i>, rather than standard output. All common format specifiers are supported.</p>
<p><b>BIO_vprintf()</b> is similar to the <b>vprintf()</b> function found on many platforms, the output is sent to the specified BIO, <i>bio</i>, rather than standard output. All common format specifiers are supported. The argument list <i>args</i> is a stdarg argument list.</p>
<p><b>BIO_snprintf()</b> is for platforms that do not have the common <b>snprintf()</b> function. It is like <b>sprintf()</b> except that the size parameter, <i>n</i>, specifies the size of the output buffer.</p>
<p><b>BIO_vsnprintf()</b> is to <b>BIO_snprintf()</b> as <b>BIO_vprintf()</b> is to <b>BIO_printf()</b>.</p> <h2>RETURN VALUES</h2>
<p>All functions return the number of bytes written, or -1 on error. For <b>BIO_snprintf()</b> and <b>BIO_vsnprintf()</b> this includes when the output buffer is too small.</p> <h2>NOTES</h2>
<p>Except when <i>n</i> is 0, both <b>BIO_snprintf()</b> and <b>BIO_vsnprintf()</b> always terminate their output with '\0'. This includes cases where -1 is returned, such as when there is insufficient space to output the whole string.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

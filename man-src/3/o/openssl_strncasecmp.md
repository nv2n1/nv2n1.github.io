---
title: "OPENSSL_strncasecmp(3)"
name: "openssl_strncasecmp"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_strncasecmp/"
description: "OPENSSL_strcasecmp, OPENSSL_strncasecmp – compare two strings ignoring case"
---

<p>OPENSSL_strcasecmp, OPENSSL_strncasecmp – compare two strings ignoring case</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crypto.h&gt;
 int OPENSSL_strcasecmp(const char *s1, const char *s2);
 int OPENSSL_strncasecmp(const char *s1, const char *s2, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The OPENSSL_strcasecmp function performs a byte-by-byte comparison of the strings <b>s1</b> and <b>s2</b>, ignoring the case of the characters.</p>
<p>The OPENSSL_strncasecmp function is similar, except that it compares no more than <b>n</b> bytes of <b>s1</b> and <b>s2</b>.</p>
<p>In POSIX-compatible system and on Windows these functions use &quot;C&quot; locale for case insensitive. Otherwise the comparison is done in current locale.</p> <h2>RETURN VALUES</h2>
<p>Both functions return an integer less than, equal to, or greater than zero if s1 is found, respectively, to be less than, to match, or be greater than s2.</p> <h2>NOTES</h2>
<p>OpenSSL extensively uses case insensitive comparison of ASCII strings. Though OpenSSL itself is locale-agnostic, the applications using OpenSSL libraries may unpredictably suffer when they use localization (e.g. Turkish locale is well-known with a specific I/i cases). These functions use C locale for string comparison.</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.0.3.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

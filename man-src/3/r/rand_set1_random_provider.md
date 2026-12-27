---
title: "RAND_set1_random_provider(3)"
name: "rand_set1_random_provider"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rand_set1_random_provider/"
description: "RAND_bytes, RAND_priv_bytes, RAND_bytes_ex, RAND_priv_bytes_ex, RAND_pseudo_bytes, RAND_set1_random_provider – generate random data"
---

<p>RAND_bytes, RAND_priv_bytes, RAND_bytes_ex, RAND_priv_bytes_ex, RAND_pseudo_bytes, RAND_set1_random_provider – generate random data</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rand.h&gt;
 int RAND_bytes(unsigned char *buf, int num);
 int RAND_priv_bytes(unsigned char *buf, int num);
 int RAND_bytes_ex(OSSL_LIB_CTX *ctx, unsigned char *buf, size_t num,
                   unsigned int strength);
 int RAND_priv_bytes_ex(OSSL_LIB_CTX *ctx, unsigned char *buf, size_t num,
                        unsigned int strength);
 int RAND_set1_random_provider(OSSL_LIB_CTX *ctx, OSSL_PROVIDER *p);</code></pre><p>The following function has been deprecated since OpenSSL 1.1.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int RAND_pseudo_bytes(unsigned char *buf, int num);</code></pre><h2>DESCRIPTION</h2>
<p><b>RAND_bytes()</b> generates <b>num</b> random bytes using a cryptographically secure pseudo random generator (CSPRNG) and stores them in <b>buf</b>. <b>buf</b> <b>MUST NOT</b> be NULL.</p>
<p><b>RAND_priv_bytes()</b> has the same semantics as <b>RAND_bytes()</b>. It is intended to be used for generating values that should remain private. If using the default RAND_METHOD, this function uses a separate &quot;private&quot; PRNG instance so that a compromise of the &quot;public&quot; PRNG instance will not affect the secrecy of these private values, as described in <b>RAND</b>(7) and <b>EVP_RAND</b>(7).</p>
<p><b>RAND_bytes_ex()</b> and <b>RAND_priv_bytes_ex()</b> are the same as <b>RAND_bytes()</b> and <b>RAND_priv_bytes()</b> except that they both take additional <i>strength</i> and <i>ctx</i> parameters. The bytes generated will have a security strength of at least <i>strength</i> bits. The DRBG used for the operation is the public or private DRBG associated with the specified <i>ctx</i>. The parameter can be NULL, in which case the default library context is used (see <b>OSSL_LIB_CTX</b>(3). If the default RAND_METHOD has been changed then for compatibility reasons the RAND_METHOD will be used in preference and the DRBG of the library context ignored.</p>
<p><b>RAND_set1_random_provider()</b> specifies a provider, <i>prov</i>, which will be used by the library context <i>ctx</i> for all of the generate calls above instead of the built-in DRBGs and entropy source. Pass NULL for the provider to disable the random provider functionality. In this case, the built-in DRBGs and entropy source will be used. This call should not be considered thread safe.</p> <h2>NOTES</h2>
<p>By default, the OpenSSL CSPRNG supports a security level of 256 bits, provided it was able to seed itself from a trusted entropy source. On all major platforms supported by OpenSSL (including the Unix-like platforms and Windows), OpenSSL is configured to automatically seed the CSPRNG on first use using the operating systems's random generator.</p>
<p>If the entropy source fails or is not available, the CSPRNG will enter an error state and refuse to generate random bytes. For that reason, it is important to always check the error return value of <b>RAND_bytes()</b> and <b>RAND_priv_bytes()</b> and not take randomness for granted.</p>
<p>On other platforms, there might not be a trusted entropy source available or OpenSSL might have been explicitly configured to use different entropy sources. If you are in doubt about the quality of the entropy source, don't hesitate to ask your operating system vendor or post a question on GitHub or the openssl-users mailing list.</p> <h2>RETURN VALUES</h2>
<p><b>RAND_bytes()</b> and <b>RAND_priv_bytes()</b> return 1 on success, -1 if not supported by the current RAND method, or 0 on other failure. The error code can be obtained by <b>ERR_get_error</b>(3).</p>
<p><b>RAND_set1_random_provider()</b> returns 1 on success and 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-rand_add/">RAND_add</a></b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>RAND_priv_bytes</b>(3), <b>ERR_get_error</b>(3), <b>RAND</b>(7), <b>EVP_RAND</b>(7)</p> <h2>HISTORY</h2>
<ul> <li><b>RAND_pseudo_bytes()</b> was deprecated in OpenSSL 1.1.0; use <b>RAND_bytes()</b> instead.</li> <li>The <b>RAND_priv_bytes()</b> function was added in OpenSSL 1.1.1.</li> <li>The <b>RAND_bytes_ex()</b> and <b>RAND_priv_bytes_ex()</b> functions were added in OpenSSL 3.0</li> <li>The <b>RAND_set1_random_provider()</b> function was added in OpenSSL 3.5</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

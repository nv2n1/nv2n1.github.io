---
title: "kcapi_akcipher_setkey(3)"
name: "kcapi_akcipher_setkey"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_akcipher_setkey/"
description: "kcapi_akcipher_setkey – set the private key for the cipher handle"
---

<p>kcapi_akcipher_setkey – set the private key for the cipher handle</p> <h2>SYNOPSIS</h2>
<pre><code>int kcapi_akcipher_setkey(struct kcapi_handle * handle, const uint8_t * key, uint32_t keylen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>key</i></p>
<p>[in] key buffer in DER format</p>
<p><i>keylen</i></p>
<p>[in] length of key buffer</p> <h2>DESCRIPTION</h2>
<p>With this function, the caller sets the key for subsequent cipher operations.</p>
<p>The key must be in DER format as follows</p>
<p>SEQUENCE { version INTEGER, n INTEGER ({ rsa_get_n }), e INTEGER ({ rsa_get_e }), d INTEGER ({ rsa_get_d }), prime1 INTEGER, prime2 INTEGER, exponent1 INTEGER, exponent2 INTEGER, coefficient INTEGER }</p>
<p>After the caller provided the key, the caller may securely destroy the key as it is now maintained by the kernel.</p>
<p><i>return</i> upon success the value of the maximum size for the asymmetric operation is returned (e.g. the modulus size); a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>

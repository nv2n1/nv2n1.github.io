---
title: "kcapi_pbkdf(3)"
name: "kcapi_pbkdf"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_pbkdf/"
description: "kcapi_pbkdf – Password-based Key Derivation Function"
---

<p>kcapi_pbkdf – Password-based Key Derivation Function</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_pbkdf(const char * hashname, const uint8_t * pw, uint32_t pwlen, const uint8_t * salt, size_t saltlen, uint32_t count, uint8_t * key, size_t keylen);</code></pre><h2>ARGUMENTS</h2>
<p><i>hashname</i></p>
<p>[in] kernel crypto API name of a keyed hash (e.g. hmac(sha1))</p>
<p><i>pw</i></p>
<p>[in] Password a key shall be derived from</p>
<p><i>pwlen</i></p>
<p>[in] Length of password string</p>
<p><i>salt</i></p>
<p>[in] Salt as defined in SP800-132</p>
<p><i>saltlen</i></p>
<p>[in] Length of salt buffer</p>
<p><i>count</i></p>
<p>[in] Numbers of iterations to be performed for the PBKDF</p>
<p><i>key</i></p>
<p>[out] Buffer to store the generated key in</p>
<p><i>keylen</i></p>
<p>[in] Size of the key to be generated (i.e. length of the key buffer)</p> <h2>DESCRIPTION</h2>
<p>This function is an implementation of the PBKDF as defined in SP800-132.</p>
<p><i>return</i> 0 upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>

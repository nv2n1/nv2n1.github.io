---
title: "EVP_PKEY_CTX_add1_hkdf_info(3)"
name: "evp_pkey_ctx_add1_hkdf_info"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_ctx_add1_hkdf_info/"
description: "EVP_PKEY_CTX_set_hkdf_md, EVP_PKEY_CTX_set1_hkdf_salt, EVP_PKEY_CTX_set1_hkdf_key, EVP_PKEY_CTX_add1_hkdf_info, EVP_PKEY_CTX_set_hkdf_mode – HMAC-based Extract-and-Expand key derivation algorithm"
---

<p>EVP_PKEY_CTX_set_hkdf_md, EVP_PKEY_CTX_set1_hkdf_salt, EVP_PKEY_CTX_set1_hkdf_key, EVP_PKEY_CTX_add1_hkdf_info, EVP_PKEY_CTX_set_hkdf_mode – HMAC-based Extract-and-Expand key derivation algorithm</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/kdf.h&gt;
 int EVP_PKEY_CTX_set_hkdf_mode(EVP_PKEY_CTX *pctx, int mode);
 int EVP_PKEY_CTX_set_hkdf_md(EVP_PKEY_CTX *pctx, const EVP_MD *md);
 int EVP_PKEY_CTX_set1_hkdf_salt(EVP_PKEY_CTX *pctx, unsigned char *salt,
                                 int saltlen);
 int EVP_PKEY_CTX_set1_hkdf_key(EVP_PKEY_CTX *pctx, unsigned char *key,
                                int keylen);
 int EVP_PKEY_CTX_add1_hkdf_info(EVP_PKEY_CTX *pctx, unsigned char *info,
                                 int infolen);</code></pre><h2>DESCRIPTION</h2>
<p>The EVP_PKEY_HKDF algorithm implements the HKDF key derivation function. HKDF follows the &quot;extract-then-expand&quot; paradigm, where the KDF logically consists of two modules. The first stage takes the input keying material and &quot;extracts&quot; from it a fixed-length pseudorandom key K. The second stage &quot;expands&quot; the key K into several additional pseudorandom keys (the output of the KDF).</p>
<p><b>EVP_PKEY_CTX_set_hkdf_mode()</b> sets the mode for the HKDF operation. There are three modes that are currently defined:</p>
<dl> 
<dt>EVP_PKEY_HKDEF_MODE_EXTRACT_AND_EXPAND</dt> 
<dd>This is the default mode. Calling <b>EVP_PKEY_derive</b>(3) on an EVP_PKEY_CTX set up for HKDF will perform an extract followed by an expand operation in one go. The derived key returned will be the result after the expand operation. The intermediate fixed-length pseudorandom key K is not returned. <p>In this mode the digest, key, salt and info values must be set before a key is derived or an error occurs.</p> </dd> 
<dt>EVP_PKEY_HKDEF_MODE_EXTRACT_ONLY</dt> 
<dd>In this mode calling <b>EVP_PKEY_derive</b>(3) will just perform the extract operation. The value returned will be the intermediate fixed-length pseudorandom key K. <p>The digest, key and salt values must be set before a key is derived or an error occurs.</p> </dd> 
<dt>EVP_PKEY_HKDEF_MODE_EXPAND_ONLY</dt> 
<dd>In this mode calling <b>EVP_PKEY_derive</b>(3) will just perform the expand operation. The input key should be set to the intermediate fixed-length pseudorandom key K returned from a previous extract operation. <p>The digest, key and info values must be set before a key is derived or an error occurs.</p> </dd>
</dl>
<p><b>EVP_PKEY_CTX_set_hkdf_md()</b> sets the message digest associated with the HKDF.</p>
<p><b>EVP_PKEY_CTX_set1_hkdf_salt()</b> sets the salt to <b>saltlen</b> bytes of the buffer <b>salt</b>. Any existing value is replaced.</p>
<p><b>EVP_PKEY_CTX_set1_hkdf_key()</b> sets the key to <b>keylen</b> bytes of the buffer <b>key</b>. Any existing value is replaced.</p>
<p><b>EVP_PKEY_CTX_add1_hkdf_info()</b> sets the info value to <b>infolen</b> bytes of the buffer <b>info</b>. If a value is already set, it is appended to the existing value.</p> <h2>STRING CTRLS</h2>
<p>HKDF also supports string based control operations via <b>EVP_PKEY_CTX_ctrl_str</b>(3). The <b>type</b> parameter &quot;md&quot; uses the supplied <b>value</b> as the name of the digest algorithm to use. The <b>type</b> parameter &quot;mode&quot; uses the values &quot;EXTRACT_AND_EXPAND&quot;, &quot;EXTRACT_ONLY&quot; and &quot;EXPAND_ONLY&quot; to determine the mode to use. The <b>type</b> parameters &quot;salt&quot;, &quot;key&quot; and &quot;info&quot; use the supplied <b>value</b> parameter as a <b>seed</b>, <b>key</b> or <b>info</b> value. The names &quot;hexsalt&quot;, &quot;hexkey&quot; and &quot;hexinfo&quot; are similar except they take a hex string which is converted to binary.</p> <h2>NOTES</h2>
<p>A context for HKDF can be obtained by calling:</p>

<pre> EVP_PKEY_CTX *pctx = EVP_PKEY_CTX_new_id(EVP_PKEY_HKDF, NULL);
</pre>
<p>The total length of the info buffer cannot exceed 2048 bytes in length: this should be more than enough for any normal use of HKDF.</p>
<p>The output length of an HKDF expand operation is specified via the length parameter to the <b>EVP_PKEY_derive</b>(3) function. Since the HKDF output length is variable, passing a <b>NULL</b> buffer as a means to obtain the requisite length is not meaningful with HKDF in any mode that performs an expand operation. Instead, the caller must allocate a buffer of the desired length, and pass that buffer to <b>EVP_PKEY_derive</b>(3) along with (a pointer initialized to) the desired length. Passing a <b>NULL</b> buffer to obtain the length is allowed when using EVP_PKEY_HKDEF_MODE_EXTRACT_ONLY.</p> <h2>RETURN VALUES</h2>
<p>All these functions return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p> <h2>EXAMPLES</h2>
<p>This example derives 10 bytes using SHA-256 with the secret key &quot;secret&quot;, salt value &quot;salt&quot; and info value &quot;label&quot;:</p>

<pre> EVP_PKEY_CTX *pctx;
 unsigned char out[10];
 size_t outlen = sizeof(out);
 pctx = EVP_PKEY_CTX_new_id(EVP_PKEY_HKDF, NULL);
 if (EVP_PKEY_derive_init(pctx) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set_hkdf_md(pctx, EVP_sha256()) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set1_hkdf_salt(pctx, &quot;salt&quot;, 4) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set1_hkdf_key(pctx, &quot;secret&quot;, 6) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_add1_hkdf_info(pctx, &quot;label&quot;, 5) &lt;= 0)
     /* Error */
 if (EVP_PKEY_derive(pctx, out, &amp;outlen) &lt;= 0)
     /* Error */
</pre> <h2>CONFORMING TO</h2>
<p>RFC 5869</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_CTX_ctrl_str</b>(3), <b>EVP_PKEY_derive</b>(3)</p> <h2>HISTORY</h2>
<p>All of the functions described here were converted from macros to functions in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

---
title: "EVP_PKEY_CTX_set_rsa_pss_keygen_mgf1_md_name(3)"
name: "evp_pkey_ctx_set_rsa_pss_keygen_mgf1_md_name"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_ctx_set_rsa_pss_keygen_mgf1_md_name/"
description: "EVP_PKEY_CTX_set_rsa_pss_keygen_md, EVP_PKEY_CTX_set_rsa_pss_keygen_md_name, EVP_PKEY_CTX_set_rsa_pss_keygen_mgf1_md, EVP_PKEY_CTX_set_rsa_pss_keygen_mgf1_md_name, EVP_PKEY_CTX_set_rsa_pss_keygen_saltlen – EVP_PKEY RSA-PSS algorithm support functions"
---

<p>EVP_PKEY_CTX_set_rsa_pss_keygen_md, EVP_PKEY_CTX_set_rsa_pss_keygen_md_name, EVP_PKEY_CTX_set_rsa_pss_keygen_mgf1_md, EVP_PKEY_CTX_set_rsa_pss_keygen_mgf1_md_name, EVP_PKEY_CTX_set_rsa_pss_keygen_saltlen - EVP_PKEY RSA-PSS algorithm support functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;
 int EVP_PKEY_CTX_set_rsa_pss_keygen_md(EVP_PKEY_CTX *pctx,
                                        const EVP_MD *md);
 int EVP_PKEY_CTX_set_rsa_pss_keygen_md_name(EVP_PKEY_CTX *ctx,
                                             const char *mdname,
                                             const char *mdprops);
 int EVP_PKEY_CTX_set_rsa_pss_keygen_mgf1_md(EVP_PKEY_CTX *pctx,
                                             const EVP_MD *md);
 int EVP_PKEY_CTX_set_rsa_pss_keygen_mgf1_md_name(EVP_PKEY_CTX *pctx,
                                                  const char *mdname);
 int EVP_PKEY_CTX_set_rsa_pss_keygen_saltlen(EVP_PKEY_CTX *pctx,
                                             int saltlen);</code></pre><h2>DESCRIPTION</h2>
<p>These are the functions that implement <b>RSA-PSS</b>(7).</p> <h3>Signing and Verification</h3>
<p>The macro <b>EVP_PKEY_CTX_set_rsa_padding()</b> is supported but an error is returned if an attempt is made to set the padding mode to anything other than <b>PSS</b>. It is otherwise similar to the <b>RSA</b> version.</p>
<p>The <b>EVP_PKEY_CTX_set_rsa_pss_saltlen()</b> macro is used to set the salt length. If the key has usage restrictions then an error is returned if an attempt is made to set the salt length below the minimum value. It is otherwise similar to the <b>RSA</b> operation except detection of the salt length (using RSA_PSS_SALTLEN_AUTO) is not supported for verification if the key has usage restrictions.</p>
<p>The <b>EVP_PKEY_CTX_set_signature_md</b>(3) and <b>EVP_PKEY_CTX_set_rsa_mgf1_md</b>(3) functions are used to set the digest and MGF1 algorithms respectively. If the key has usage restrictions then an error is returned if an attempt is made to set the digest to anything other than the restricted value. Otherwise these are similar to the <b>RSA</b> versions.</p> <h3>Key Generation</h3>
<p>As with RSA key generation the <b>EVP_PKEY_CTX_set_rsa_keygen_bits()</b> and <b>EVP_PKEY_CTX_set_rsa_keygen_pubexp()</b> macros are supported for RSA-PSS: they have exactly the same meaning as for the RSA algorithm.</p>
<p>Optional parameter restrictions can be specified when generating a PSS key. If any restrictions are set (using the macros described below) then <b>all</b> parameters are restricted. For example, setting a minimum salt length also restricts the digest and MGF1 algorithms. If any restrictions are in place then they are reflected in the corresponding parameters of the public key when (for example) a certificate request is signed.</p>
<p><b>EVP_PKEY_CTX_set_rsa_pss_keygen_md()</b> restricts the digest algorithm the generated key can use to <i>md</i>. <b>EVP_PKEY_CTX_set_rsa_pss_keygen_md_name()</b> does the same thing, but passes the algorithm by name rather than by <b>EVP_MD</b>.</p>
<p><b>EVP_PKEY_CTX_set_rsa_pss_keygen_mgf1_md()</b> restricts the MGF1 algorithm the generated key can use to <i>md</i>. <b>EVP_PKEY_CTX_set_rsa_pss_keygen_mgf1_md_name()</b> does the same thing, but passes the algorithm by name rather than by <b>EVP_MD</b>.</p>
<p><b>EVP_PKEY_CTX_set_rsa_pss_keygen_saltlen()</b> restricts the minimum salt length to <i>saltlen</i>.</p> <h2>NOTES</h2>
<p>A context for the <b>RSA-PSS</b> algorithm can be obtained by calling:</p>

<pre> EVP_PKEY_CTX *pctx = EVP_PKEY_CTX_new_id(EVP_PKEY_RSA_PSS, NULL);
</pre> <h2>RETURN VALUES</h2>
<p>All these functions return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p> <h2>SEE ALSO</h2>
<p><b>RSA-PSS</b>(7), <b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_CTX_ctrl_str</b>(3), <b>EVP_PKEY_derive</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

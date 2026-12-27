---
title: "EVP_PKEY_print_private_fp(3)"
name: "evp_pkey_print_private_fp"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_print_private_fp/"
description: "EVP_PKEY_print_public, EVP_PKEY_print_private, EVP_PKEY_print_params, EVP_PKEY_print_public_fp, EVP_PKEY_print_private_fp, EVP_PKEY_print_params_fp – public key algorithm printing routines"
---

<p>EVP_PKEY_print_public, EVP_PKEY_print_private, EVP_PKEY_print_params, EVP_PKEY_print_public_fp, EVP_PKEY_print_private_fp, EVP_PKEY_print_params_fp – public key algorithm printing routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_print_public(BIO *out, const EVP_PKEY *pkey,
                           int indent, ASN1_PCTX *pctx);
 int EVP_PKEY_print_public_fp(FILE *fp, const EVP_PKEY *pkey,
                              int indent, ASN1_PCTX *pctx);
 int EVP_PKEY_print_private(BIO *out, const EVP_PKEY *pkey,
                            int indent, ASN1_PCTX *pctx);
 int EVP_PKEY_print_private_fp(FILE *fp, const EVP_PKEY *pkey,
                               int indent, ASN1_PCTX *pctx);
 int EVP_PKEY_print_params(BIO *out, const EVP_PKEY *pkey,
                           int indent, ASN1_PCTX *pctx);
 int EVP_PKEY_print_params_fp(FILE *fp, const EVP_PKEY *pkey,
                              int indent, ASN1_PCTX *pctx);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>EVP_PKEY_print_public()</b>, <b>EVP_PKEY_print_private()</b> and <b>EVP_PKEY_print_params()</b> print out the public, private or parameter components of key <i>pkey</i> respectively. The key is sent to <b>BIO</b> <i>out</i> in human readable form. The parameter <i>indent</i> indicates how far the printout should be indented.</p>
<p>The <i>pctx</i> parameter allows the print output to be finely tuned by using ASN1 printing options. If <i>pctx</i> is set to NULL then default values will be used.</p>
<p>The functions <b>EVP_PKEY_print_public_fp()</b>, <b>EVP_PKEY_print_private_fp()</b> and <b>EVP_PKEY_print_params_fp()</b> do the same as the <b>BIO</b> based functions but use <b>FILE</b> <i>fp</i> instead.</p> <h2>NOTES</h2>
<p>Currently no public key algorithms include any options in the <i>pctx</i> parameter.</p>
<p>If the key does not include all the components indicated by the function then only those contained in the key will be printed. For example passing a public key to <b>EVP_PKEY_print_private()</b> will only print the public components.</p> <h2>RETURN VALUES</h2>
<p>These functions all return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_keygen</b>(3)</p> <h2>HISTORY</h2>
<p>The functions <b>EVP_PKEY_print_public()</b>, <b>EVP_PKEY_print_private()</b>, and <b>EVP_PKEY_print_params()</b> were added in OpenSSL 1.0.0.</p>
<p>The functions <b>EVP_PKEY_print_public_fp()</b>, <b>EVP_PKEY_print_private_fp()</b>, and <b>EVP_PKEY_print_params_fp()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

---
title: "SRP_user_pwd_set1_ids(3)"
name: "srp_user_pwd_set1_ids"
section: "3"
letter: "s"
url: "/docs/linux/man/3-srp_user_pwd_set1_ids/"
description: "SRP_user_pwd_new, SRP_user_pwd_free, SRP_user_pwd_set1_ids, SRP_user_pwd_set_gN, SRP_user_pwd_set0_sv – Functions to create a record of SRP user verifier information"
---

<p>SRP_user_pwd_new, SRP_user_pwd_free, SRP_user_pwd_set1_ids, SRP_user_pwd_set_gN, SRP_user_pwd_set0_sv – Functions to create a record of SRP user verifier information</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/srp.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> SRP_user_pwd *SRP_user_pwd_new(void);
 void SRP_user_pwd_free(SRP_user_pwd *user_pwd);
 int SRP_user_pwd_set1_ids(SRP_user_pwd *user_pwd, const char *id, const char *info);
 void SRP_user_pwd_set_gN(SRP_user_pwd *user_pwd, const BIGNUM *g, const BIGNUM *N);
 int SRP_user_pwd_set0_sv(SRP_user_pwd *user_pwd, BIGNUM *s, BIGNUM *v);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. There are no available replacement functions at this time.</p>
<p>The <b>SRP_user_pwd_new()</b> function allocates a structure to store a user verifier record.</p>
<p>The <b>SRP_user_pwd_free()</b> function frees up the <b>user_pwd</b> structure. If <b>user_pwd</b> is NULL, nothing is done.</p>
<p>The <b>SRP_user_pwd_set1_ids()</b> function sets the username to <b>id</b> and the optional user info to <b>info</b> for <b>user_pwd</b>. The library allocates new copies of <b>id</b> and <b>info</b>, the caller still owns the original memory.</p>
<p>The <b>SRP_user_pwd_set0_sv()</b> function sets the user salt to <b>s</b> and the verifier to <b>v</b> for <b>user_pwd</b>. The library takes ownership of the values, they should not be freed by the caller.</p>
<p>The <b>SRP_user_pwd_set_gN()</b> function sets the SRP group parameters for <b>user_pwd</b>. The memory is not freed by <b>SRP_user_pwd_free()</b>, the caller must make sure it is freed once it is no longer used.</p> <h2>RETURN VALUES</h2>
<p><b>SRP_user_pwd_set1_ids()</b> returns 1 on success and 0 on failure or if <b>id</b> was NULL.</p>
<p><b>SRP_user_pwd_set0_sv()</b> returns 1 if both <b>s</b> and <b>v</b> are not NULL, 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>openssl-srp</b>(1), <b>SRP_create_verifier</b>(3), <b>SRP_VBASE_new</b>(3), <b>SSL_CTX_set_srp_password</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were made public in OpenSSL 3.0 and are deprecated.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

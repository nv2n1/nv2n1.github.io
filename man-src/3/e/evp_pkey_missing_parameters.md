---
title: "EVP_PKEY_missing_parameters(3)"
name: "evp_pkey_missing_parameters"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_missing_parameters/"
description: "EVP_PKEY_missing_parameters, EVP_PKEY_copy_parameters, EVP_PKEY_parameters_eq, EVP_PKEY_cmp_parameters, EVP_PKEY_eq, EVP_PKEY_cmp – public key parameter and comparison functions"
---

<p>EVP_PKEY_missing_parameters, EVP_PKEY_copy_parameters, EVP_PKEY_parameters_eq, EVP_PKEY_cmp_parameters, EVP_PKEY_eq, EVP_PKEY_cmp – public key parameter and comparison functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_missing_parameters(const EVP_PKEY *pkey);
 int EVP_PKEY_copy_parameters(EVP_PKEY *to, const EVP_PKEY *from);
 int EVP_PKEY_parameters_eq(const EVP_PKEY *a, const EVP_PKEY *b);
 int EVP_PKEY_eq(const EVP_PKEY *a, const EVP_PKEY *b);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int EVP_PKEY_cmp_parameters(const EVP_PKEY *a, const EVP_PKEY *b);
 int EVP_PKEY_cmp(const EVP_PKEY *a, const EVP_PKEY *b);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>EVP_PKEY_missing_parameters()</b> returns 1 if the public key parameters of <b>pkey</b> are missing and 0 if they are present or the algorithm doesn't use parameters.</p>
<p>The function <b>EVP_PKEY_copy_parameters()</b> copies the parameters from key <b>from</b> to key <b>to</b>. An error is returned if the parameters are missing in <b>from</b> or present in both <b>from</b> and <b>to</b> and mismatch. If the parameters in <b>from</b> and <b>to</b> are both present and match this function has no effect.</p>
<p>The function <b>EVP_PKEY_parameters_eq()</b> checks the parameters of keys <b>a</b> and <b>b</b> for equality.</p>
<p>The function <b>EVP_PKEY_eq()</b> checks the keys <b>a</b> and <b>b</b> for equality, including their parameters if they are available.</p> <h2>NOTES</h2>
<p>The main purpose of the functions <b>EVP_PKEY_missing_parameters()</b> and <b>EVP_PKEY_copy_parameters()</b> is to handle public keys in certificates where the parameters are sometimes omitted from a public key if they are inherited from the CA that signed it.</p>
<p>The deprecated functions <b>EVP_PKEY_cmp()</b> and <b>EVP_PKEY_cmp_parameters()</b> differ in their return values compared to other <b>_cmp()</b> functions. They are aliases for <b>EVP_PKEY_eq()</b> and <b>EVP_PKEY_parameters_eq()</b>.</p>
<p>The function <b>EVP_PKEY_cmp()</b> previously only checked the key parameters (if there are any) and the public key, assuming that there always was a public key and that private key equality could be derived from that. Because it's no longer assumed that the private key in an <b>EVP_PKEY</b>(3) is always accompanied by a public key, the comparison can not rely on public key comparison alone.</p>
<p>Instead, <b>EVP_PKEY_eq()</b> (and therefore also <b>EVP_PKEY_cmp()</b>) now compares:</p>
<dl> 
<dt>1.</dt> 
<dd>the key parameters (if there are any)</dd> 
<dt>2.</dt> 
<dd>the public keys or the private keys of the two <b>EVP_PKEY</b>s, depending on what they both contain.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The function <b>EVP_PKEY_missing_parameters()</b> returns 1 if the public key parameters of <b>pkey</b> are missing and 0 if they are present or the algorithm doesn't use parameters.</p>
<p>These functions <b>EVP_PKEY_copy_parameters()</b> returns 1 for success and 0 for failure.</p>
<p>The functions <b>EVP_PKEY_cmp_parameters()</b>, <b>EVP_PKEY_parameters_eq()</b>, <b>EVP_PKEY_cmp()</b> and <b>EVP_PKEY_eq()</b> return 1 if their inputs match, 0 if they don't match, -1 if the key types are different and -2 if the operation is not supported.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_keygen</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>EVP_PKEY_cmp()</b> and <b>EVP_PKEY_cmp_parameters()</b> functions were deprecated in OpenSSL 3.0.</p>
<p>The <b>EVP_PKEY_eq()</b> and <b>EVP_PKEY_parameters_eq()</b> were added in OpenSSL 3.0 to replace <b>EVP_PKEY_cmp()</b> and <b>EVP_PKEY_cmp_parameters()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

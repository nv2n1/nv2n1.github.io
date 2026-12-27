---
title: "SRP_VBASE_get1_by_user(3)"
name: "srp_vbase_get1_by_user"
section: "3"
letter: "s"
url: "/docs/linux/man/3-srp_vbase_get1_by_user/"
description: "SRP_VBASE_new, SRP_VBASE_free, SRP_VBASE_init, SRP_VBASE_add0_user, SRP_VBASE_get1_by_user, SRP_VBASE_get_by_user – Functions to create and manage a stack of SRP user verifier information"
---

<p>SRP_VBASE_new, SRP_VBASE_free, SRP_VBASE_init, SRP_VBASE_add0_user, SRP_VBASE_get1_by_user, SRP_VBASE_get_by_user – Functions to create and manage a stack of SRP user verifier information</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/srp.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> SRP_VBASE *SRP_VBASE_new(char *seed_key);
 void SRP_VBASE_free(SRP_VBASE *vb);
 int SRP_VBASE_init(SRP_VBASE *vb, char *verifier_file);
 int SRP_VBASE_add0_user(SRP_VBASE *vb, SRP_user_pwd *user_pwd);
 SRP_user_pwd *SRP_VBASE_get1_by_user(SRP_VBASE *vb, char *username);
 SRP_user_pwd *SRP_VBASE_get_by_user(SRP_VBASE *vb, char *username);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. There are no available replacement functions at this time.</p>
<p>The <b>SRP_VBASE_new()</b> function allocates a structure to store server side SRP verifier information. If <b>seed_key</b> is not NULL a copy is stored and used to generate dummy parameters for users that are not found by <b>SRP_VBASE_get1_by_user()</b>. This allows the server to hide the fact that it doesn't have a verifier for a particular username, as described in section 2.5.1.3 'Unknown SRP' of RFC 5054. The seed string should contain random NUL terminated binary data (therefore the random data should not contain NUL bytes!).</p>
<p>The <b>SRP_VBASE_free()</b> function frees up the <b>vb</b> structure. If <b>vb</b> is NULL, nothing is done.</p>
<p>The <b>SRP_VBASE_init()</b> function parses the information in a verifier file and populates the <b>vb</b> structure. The verifier file is a text file containing multiple entries, whose format is: flag base64(verifier) base64(salt) username gNid userinfo(optional) where the flag can be 'V' (valid) or 'R' (revoked). Note that the base64 encoding used here is non-standard so it is recommended to use <b>openssl-srp</b>(1) to generate this file.</p>
<p>The <b>SRP_VBASE_add0_user()</b> function adds the <b>user_pwd</b> verifier information to the <b>vb</b> structure. See <b>SRP_user_pwd_new</b>(3) to create and populate this record. The library takes ownership of <b>user_pwd</b>, it should not be freed by the caller.</p>
<p>The <b>SRP_VBASE_get1_by_user()</b> function returns the password info for the user whose username matches <b>username</b>. It replaces the deprecated <b>SRP_VBASE_get_by_user()</b>. If no matching user is found but a seed_key and default gN parameters have been set, dummy authentication information is generated from the seed_key, allowing the server to hide the fact that it doesn't have a verifier for a particular username. When using SRP as a TLS authentication mechanism, this will cause the handshake to proceed normally but the first client will be rejected with a &quot;bad_record_mac&quot; alert, as if the password was incorrect. If no matching user is found and the seed_key is not set, NULL is returned. Ownership of the returned pointer is released to the caller, it must be freed with <b>SRP_user_pwd_free()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>SRP_VBASE_init()</b> returns <b>SRP_NO_ERROR</b> (0) on success and a positive value on failure. The error codes are <b>SRP_ERR_OPEN_FILE</b> if the file could not be opened, <b>SRP_ERR_VBASE_INCOMPLETE_FILE</b> if the file could not be parsed, <b>SRP_ERR_MEMORY</b> on memory allocation failure and <b>SRP_ERR_VBASE_BN_LIB</b> for invalid decoded parameter values.</p>
<p><b>SRP_VBASE_add0_user()</b> returns 1 on success and 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>openssl-srp</b>(1), <b>SRP_create_verifier</b>(3), <b>SRP_user_pwd_new</b>(3), <b>SSL_CTX_set_srp_password</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SRP_VBASE_add0_user()</b> function was added in OpenSSL 3.0.</p>
<p>All other functions were added in OpenSSL 1.0.1.</p>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

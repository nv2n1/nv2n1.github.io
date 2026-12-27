---
title: "SSL_CTX_set_default_passwd_cb_userdata(3)"
name: "ssl_ctx_set_default_passwd_cb_userdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_default_passwd_cb_userdata/"
description: "SSL_CTX_set_default_passwd_cb, SSL_CTX_set_default_passwd_cb_userdata, SSL_CTX_get_default_passwd_cb, SSL_CTX_get_default_passwd_cb_userdata, SSL_set_default_passwd_cb, SSL_set_default_passwd_cb_userdata, SSL_get_default_passwd_cb, SSL_get_default_passwd_cb_userdata – set or get passwd callback for encrypted PEM file handling"
---

<p>SSL_CTX_set_default_passwd_cb, SSL_CTX_set_default_passwd_cb_userdata, SSL_CTX_get_default_passwd_cb, SSL_CTX_get_default_passwd_cb_userdata, SSL_set_default_passwd_cb, SSL_set_default_passwd_cb_userdata, SSL_get_default_passwd_cb, SSL_get_default_passwd_cb_userdata - set or get passwd callback for encrypted PEM file handling</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_CTX_set_default_passwd_cb(SSL_CTX *ctx, pem_password_cb *cb);
 void SSL_CTX_set_default_passwd_cb_userdata(SSL_CTX *ctx, void *u);
 pem_password_cb *SSL_CTX_get_default_passwd_cb(SSL_CTX *ctx);
 void *SSL_CTX_get_default_passwd_cb_userdata(SSL_CTX *ctx);
 void SSL_set_default_passwd_cb(SSL *s, pem_password_cb *cb);
 void SSL_set_default_passwd_cb_userdata(SSL *s, void *u);
 pem_password_cb *SSL_get_default_passwd_cb(SSL *s);
 void *SSL_get_default_passwd_cb_userdata(SSL *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_default_passwd_cb()</b> sets the default password callback called when loading/storing a PEM certificate with encryption.</p>
<p><b>SSL_CTX_set_default_passwd_cb_userdata()</b> sets a pointer to userdata, <b>u</b>, which will be provided to the password callback on invocation.</p>
<p><b>SSL_CTX_get_default_passwd_cb()</b> returns a function pointer to the password callback currently set in <b>ctx</b>. If no callback was explicitly set, the NULL pointer is returned.</p>
<p><b>SSL_CTX_get_default_passwd_cb_userdata()</b> returns a pointer to the userdata currently set in <b>ctx</b>. If no userdata was explicitly set, the NULL pointer is returned.</p>
<p><b>SSL_set_default_passwd_cb()</b>, <b>SSL_set_default_passwd_cb_userdata()</b>, <b>SSL_get_default_passwd_cb()</b> and <b>SSL_get_default_passwd_cb_userdata()</b> perform the same function as their SSL_CTX counterparts, but using an SSL object.</p>
<p>The password callback, which must be provided by the application, hands back the password to be used during decryption. On invocation a pointer to userdata is provided. The function must store the password into the provided buffer <b>buf</b> which is of size <b>size</b>. The actual length of the password must be returned to the calling function. <b>rwflag</b> indicates whether the callback is used for reading/decryption (rwflag=0) or writing/encryption (rwflag=1). For more details, see <b>pem_password_cb</b>(3).</p> <h2>NOTES</h2>
<p>When loading or storing private keys, a password might be supplied to protect the private key. The way this password can be supplied may depend on the application. If only one private key is handled, it can be practical to have the callback handle the password dialog interactively. If several keys have to be handled, it can be practical to ask for the password once, then keep it in memory and use it several times. In the last case, the password could be stored into the userdata storage and the callback only returns the password already stored.</p>
<p>When asking for the password interactively, the callback can use <b>rwflag</b> to check, whether an item shall be encrypted (rwflag=1). In this case the password dialog may ask for the same password twice for comparison in order to catch typos, that would make decryption impossible.</p>
<p>Other items in PEM formatting (certificates) can also be encrypted, it is however not usual, as certificate information is considered public.</p> <h2>RETURN VALUES</h2>
<p>These functions do not provide diagnostic information.</p> <h2>EXAMPLES</h2>
<p>The following example returns the password provided as userdata to the calling function. The password is considered to be a '\0' terminated string. If the password does not fit into the buffer, the password is truncated.</p>

<pre> int my_cb(char *buf, int size, int rwflag, void *u)
 {
     strncpy(buf, (char *)u, size);
     buf[size - 1] = '\0';
     return strlen(buf);
 }
</pre> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_use_certificate</b>(3)</p> <h2>HISTORY</h2>
<p><b>SSL_CTX_get_default_passwd_cb()</b>, <b>SSL_CTX_get_default_passwd_cb_userdata()</b>, <b>SSL_set_default_passwd_cb()</b> and <b>SSL_set_default_passwd_cb_userdata()</b> were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2019 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

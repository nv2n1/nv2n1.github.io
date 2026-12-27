---
title: "SSL_add_store_cert_subjects_to_stack(3)"
name: "ssl_add_store_cert_subjects_to_stack"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_add_store_cert_subjects_to_stack/"
description: "SSL_load_client_CA_file_ex, SSL_load_client_CA_file, SSL_add_file_cert_subjects_to_stack, SSL_add_dir_cert_subjects_to_stack, SSL_add_store_cert_subjects_to_stack – load certificate names"
---

<p>SSL_load_client_CA_file_ex, SSL_load_client_CA_file, SSL_add_file_cert_subjects_to_stack, SSL_add_dir_cert_subjects_to_stack, SSL_add_store_cert_subjects_to_stack – load certificate names</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 STACK_OF(X509_NAME) *SSL_load_client_CA_file_ex(const char *file,
                                                 OSSL_LIB_CTX *libctx,
                                                 const char *propq);
 STACK_OF(X509_NAME) *SSL_load_client_CA_file(const char *file);
 int SSL_add_file_cert_subjects_to_stack(STACK_OF(X509_NAME) *stack,
                                         const char *file);
 int SSL_add_dir_cert_subjects_to_stack(STACK_OF(X509_NAME) *stack,
                                        const char *dir);
 int SSL_add_store_cert_subjects_to_stack(STACK_OF(X509_NAME) *stack,
                                          const char *store);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_load_client_CA_file_ex()</b> reads certificates from <i>file</i> and returns a STACK_OF(X509_NAME) with the subject names found. The library context <i>libctx</i> and property query <i>propq</i> are used when fetching algorithms from providers.</p>
<p><b>SSL_load_client_CA_file()</b> is similar to <b>SSL_load_client_CA_file_ex()</b> but uses NULL for the library context <i>libctx</i> and property query <i>propq</i>.</p>
<p><b>SSL_add_file_cert_subjects_to_stack()</b> reads certificates from <i>file</i>, and adds their subject name to the already existing <i>stack</i>.</p>
<p><b>SSL_add_dir_cert_subjects_to_stack()</b> reads certificates from every file in the directory <i>dir</i>, and adds their subject name to the already existing <i>stack</i>.</p>
<p><b>SSL_add_store_cert_subjects_to_stack()</b> loads certificates from the <i>store</i> URI, and adds their subject name to the already existing <i>stack</i>.</p> <h2>NOTES</h2>
<p><b>SSL_load_client_CA_file()</b> reads a file of PEM formatted certificates and extracts the X509_NAMES of the certificates found. While the name suggests the specific usage as support function for <b>SSL_CTX_set_client_CA_list</b>(3), it is not limited to CA certificates.</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur for <b>SSL_load_client_CA_file_ex()</b>, and <b>SSL_load_client_CA_file()</b>:</p>
<dl> 
<dt>NULL</dt> 
<dd>The operation failed, check out the error stack for the reason.</dd> 
<dt>Pointer to STACK_OF(X509_NAME)</dt> 
<dd>Pointer to the subject names of the successfully read certificates.</dd>
</dl>
<p>The following return values can occur for <b>SSL_add_file_cert_subjects_to_stack()</b>, <b>SSL_add_dir_cert_subjects_to_stack()</b>, and <b>SSL_add_store_cert_subjects_to_stack()</b>:</p>
<dl> 
<dt>0 (Failure)</dt> 
<dd>The operation failed.</dd> 
<dt>1 (Success)</dt> 
<dd>The operation succeeded.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Load names of CAs from file and use it as a client CA list:</p>

<pre> SSL_CTX *ctx;
 STACK_OF(X509_NAME) *cert_names;
 ...
 cert_names = SSL_load_client_CA_file(&quot;/path/to/CAfile.pem&quot;);
 if (cert_names != NULL)
     SSL_CTX_set_client_CA_list(ctx, cert_names);
 else
     /* error */
 ...
</pre> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>ossl_store</b>(7), <b>SSL_CTX_set_client_CA_list</b>(3)</p> <h2>HISTORY</h2>
<p><b>SSL_load_client_CA_file_ex()</b> and <b>SSL_add_store_cert_subjects_to_stack()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

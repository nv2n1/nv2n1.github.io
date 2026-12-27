---
title: "SSL_CTX_set_default_verify_paths(3)"
name: "ssl_ctx_set_default_verify_paths"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_default_verify_paths/"
description: "SSL_CTX_load_verify_dir, SSL_CTX_load_verify_file, SSL_CTX_load_verify_store, SSL_CTX_set_default_verify_paths, SSL_CTX_set_default_verify_dir, SSL_CTX_set_default_verify_file, SSL_CTX_set_default_verify_store, SSL_CTX_load_verify_locations – set default locations for trusted CA certificates"
---

<p>SSL_CTX_load_verify_dir, SSL_CTX_load_verify_file, SSL_CTX_load_verify_store, SSL_CTX_set_default_verify_paths, SSL_CTX_set_default_verify_dir, SSL_CTX_set_default_verify_file, SSL_CTX_set_default_verify_store, SSL_CTX_load_verify_locations - set default locations for trusted CA certificates</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_CTX_load_verify_dir(SSL_CTX *ctx, const char *CApath);
 int SSL_CTX_load_verify_file(SSL_CTX *ctx, const char *CAfile);
 int SSL_CTX_load_verify_store(SSL_CTX *ctx, const char *CAstore);
 int SSL_CTX_set_default_verify_paths(SSL_CTX *ctx);
 int SSL_CTX_set_default_verify_dir(SSL_CTX *ctx);
 int SSL_CTX_set_default_verify_file(SSL_CTX *ctx);
 int SSL_CTX_set_default_verify_store(SSL_CTX *ctx);
 int SSL_CTX_load_verify_locations(SSL_CTX *ctx, const char *CAfile,
                                   const char *CApath);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_load_verify_locations()</b>, <b>SSL_CTX_load_verify_dir()</b>, <b>SSL_CTX_load_verify_file()</b>, <b>SSL_CTX_load_verify_store()</b> specifies the locations for <b>ctx</b>, at which CA certificates for verification purposes are located. The certificates available via <b>CAfile</b>, <b>CApath</b> and <b>CAstore</b> are trusted. <b>ctx</b> <b>MUST NOT</b> be NULL</p>
<p>Details of the certificate verification and chain checking process are described in &quot;Certification Path Validation&quot; in <b>openssl-verification-options</b>(1).</p>
<p><b>SSL_CTX_set_default_verify_paths()</b> specifies that the default locations from which CA certificates are loaded should be used. There is one default directory, one default file and one default store. The default CA certificates directory is called <i>certs</i> in the default OpenSSL directory, and this is also the default store. Alternatively the <b>SSL_CERT_DIR</b> environment variable can be defined to override this location. The default CA certificates file is called <i>cert.pem</i> in the default OpenSSL directory. Alternatively the <b>SSL_CERT_FILE</b> environment variable can be defined to override this location. <b>ctx</b> <b>MUST NOT</b> be NULL.</p>
<p><b>SSL_CTX_set_default_verify_dir()</b> is similar to <b>SSL_CTX_set_default_verify_paths()</b> except that just the default directory is used.</p>
<p><b>SSL_CTX_set_default_verify_file()</b> is similar to <b>SSL_CTX_set_default_verify_paths()</b> except that just the default file is used.</p>
<p><b>SSL_CTX_set_default_verify_store()</b> is similar to <b>SSL_CTX_set_default_verify_paths()</b> except that just the default store is used.</p> <h2>NOTES</h2>
<p>If <b>CAfile</b> is not NULL, it points to a file of CA certificates in PEM format. The file can contain several CA certificates identified by</p>

<pre> -----BEGIN CERTIFICATE-----
 ... (CA certificate in base64 encoding) ...
 -----END CERTIFICATE-----
</pre>
<p>sequences. Before, between, and after the certificates text is allowed which can be used e.g. for descriptions of the certificates.</p>
<p>The <b>CAfile</b> is processed on execution of the <b>SSL_CTX_load_verify_locations()</b> function.</p>
<p>If <b>CApath</b> is not NULL, it points to a directory containing CA certificates in PEM format. The files each contain one CA certificate. The files are looked up by the CA subject name hash value, which must hence be available. If more than one CA certificate with the same name hash value exist, the extension must be different (e.g. 9d66eef0.0, 9d66eef0.1 etc). The search is performed in the ordering of the extension number, regardless of other properties of the certificates. Use the <b>openssl rehash</b> utility to create the necessary links.</p>
<p>The certificates in <b>CApath</b> are only looked up when required, e.g. when building the certificate chain or when actually performing the verification of a peer certificate.</p>
<p>When looking up CA certificates for chain building, the OpenSSL library will search for suitable certificates first in <b>CAfile</b>, then in <b>CApath</b>. Details of the chain building process are described in &quot;Certification Path Building&quot; in <b>openssl-verification-options</b>(1).</p>
<p>If <b>CAstore</b> is not NULL, it's a URI for to a store, which may represent a single container or a whole catalogue of containers. Apart from the <b>CAstore</b> not necessarily being a local file or directory, it's generally treated the same way as a <b>CApath</b>.</p>
<p>In server mode, when requesting a client certificate, the server must send the list of CAs of which it will accept client certificates. This list is not influenced by the contents of <b>CAfile</b> or <b>CApath</b> and must explicitly be set using the <b>SSL_CTX_set_client_CA_list</b>(3) family of functions.</p>
<p>When building its own certificate chain, an OpenSSL client/server will try to fill in missing certificates from <b>CAfile</b>/<b>CApath</b>, if the certificate chain was not explicitly specified (see <b>SSL_CTX_add_extra_chain_cert</b>(3), <b>SSL_CTX_use_certificate</b>(3).</p> <h2>WARNINGS</h2>
<p>If several CA certificates matching the name, key identifier, and serial number condition are available, only the first one will be examined. This may lead to unexpected results if the same CA certificate is available with different expiration dates. If a &quot;certificate expired&quot; verification error occurs, no other certificate will be searched. Make sure to not have expired certificates mixed with valid ones.</p> <h2>RETURN VALUES</h2>
<p>For SSL_CTX_load_verify_locations the following return values can occur:</p>
<dl> 
<dt>0</dt> 
<dd>The operation failed because <b>CAfile</b> and <b>CApath</b> are NULL or the processing at one of the locations specified failed. Check the error stack to find out the reason.</dd> 
<dt>1</dt> 
<dd>The operation succeeded.</dd>
</dl>
<p><b>SSL_CTX_set_default_verify_paths()</b>, <b>SSL_CTX_set_default_verify_dir()</b> and <b>SSL_CTX_set_default_verify_file()</b> all return 1 on success or 0 on failure. A missing default location is still treated as a success.</p> <h2>EXAMPLES</h2>
<p>Generate a CA certificate file with descriptive text from the CA certificates ca1.pem ca2.pem ca3.pem:</p>

<pre> #!/bin/sh
 rm CAfile.pem
 for i in ca1.pem ca2.pem ca3.pem ; do
     openssl x509 -in $i -text &gt;&gt; CAfile.pem
 done
</pre>
<p>Prepare the directory /some/where/certs containing several CA certificates for use as <b>CApath</b>:</p>

<pre> cd /some/where/certs
 openssl rehash .
</pre> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_client_CA_list</b>(3), <b>SSL_get_client_CA_list</b>(3), <b>SSL_CTX_use_certificate</b>(3), <b>SSL_CTX_add_extra_chain_cert</b>(3), <b>SSL_CTX_set_cert_store</b>(3), <b>SSL_CTX_set_client_CA_list</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

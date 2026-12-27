---
title: "X509_get_default_cert_file_env(3)"
name: "x509_get_default_cert_file_env"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_get_default_cert_file_env/"
description: "X509_get_default_cert_file, X509_get_default_cert_file_env, X509_get_default_cert_dir, X509_get_default_cert_dir_env – retrieve default locations for trusted CA certificates"
---

<p>X509_get_default_cert_file, X509_get_default_cert_file_env, X509_get_default_cert_dir, X509_get_default_cert_dir_env – retrieve default locations for trusted CA certificates</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 const char *X509_get_default_cert_file(void);
 const char *X509_get_default_cert_dir(void);
 const char *X509_get_default_cert_file_env(void);
 const char *X509_get_default_cert_dir_env(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>X509_get_default_cert_file()</b> function returns the default path to a file containing trusted CA certificates. OpenSSL will use this as the default path when it is asked to load trusted CA certificates from a file and no other path is specified. If the file exists, CA certificates are loaded from the file.</p>
<p>The <b>X509_get_default_cert_dir()</b> function returns a default delimiter-separated list of paths to a directories containing trusted CA certificates named in the hashed format. OpenSSL will use this as the default list of paths when it is asked to load trusted CA certificates from a directory and no other path is specified. If a given directory in the list exists, OpenSSL attempts to lookup CA certificates in this directory by calculating a filename based on a hash of the certificate's subject name.</p>
<p><b>X509_get_default_cert_file_env()</b> returns an environment variable name which is recommended to specify a nondefault value to be used instead of the value returned by <b>X509_get_default_cert_file()</b>. The value returned by the latter function is not affected by these environment variables; you must check for this environment variable yourself, using this function to retrieve the correct environment variable name. If an environment variable is not set, the value returned by the <b>X509_get_default_cert_file()</b> should be used.</p>
<p><b>X509_get_default_cert_dir_env()</b> returns the environment variable name which is recommended to specify a nondefault value to be used instead of the value returned by <b>X509_get_default_cert_dir()</b>. The value specified by this environment variable can also be a store URI (but see BUGS below).</p> <h2>BUGS</h2>
<p>By default (for example, when <b>X509_STORE_set_default_paths</b>(3) is used), the environment variable name returned by <b>X509_get_default_cert_dir_env()</b> is interpreted both as a delimiter-separated list of paths, and as a store URI. This is ambiguous. For example, specifying a value of <b>&quot;file:///etc/certs&quot;</b> would cause instantiation of the &quot;file&quot; store provided as part of the default provider, but would also cause an <b>X509_LOOKUP_hash_dir</b>(3) instance to look for certificates in the directory <b>&quot;file&quot;</b> (relative to the current working directory) and the directory <b>&quot;///etc/certs&quot;</b>. This can be avoided by avoiding use of the environment variable mechanism and using other methods to construct X509_LOOKUP instances.</p> <h2>RETURN VALUES</h2>
<p>These functions return pointers to constant strings with static storage duration.</p> <h2>SEE ALSO</h2>
<p><b>X509_LOOKUP</b>(3), <b>SSL_CTX_set_default_verify_file</b>(3), <b>SSL_CTX_set_default_verify_dir</b>(3), <b>SSL_CTX_set_default_verify_store</b>(3), <b>SSL_CTX_load_verify_file</b>(3), <b>SSL_CTX_load_verify_dir</b>(3), <b>SSL_CTX_load_verify_store</b>(3), <b>SSL_CTX_load_verify_locations</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

---
title: "X509_STORE_set_default_paths_ex(3)"
name: "x509_store_set_default_paths_ex"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_store_set_default_paths_ex/"
description: "X509_STORE, X509_STORE_add_cert, X509_STORE_add_crl, X509_STORE_set_depth, X509_STORE_set_flags, X509_STORE_set_purpose, X509_STORE_set_trust, X509_STORE_add_lookup, X509_STORE_load_file_ex, X509_STORE_load_file, X509_STORE_load_path, X509_STORE_load_store_ex, X509_STORE_load_store, X509_STORE_set_default_paths_ex, X509_STORE_set_default_paths, X509_STORE_load_locations_ex, X509_STORE_load_locations – X509_STORE manipulation"
---

<p>X509_STORE, X509_STORE_add_cert, X509_STORE_add_crl, X509_STORE_set_depth, X509_STORE_set_flags, X509_STORE_set_purpose, X509_STORE_set_trust, X509_STORE_add_lookup, X509_STORE_load_file_ex, X509_STORE_load_file, X509_STORE_load_path, X509_STORE_load_store_ex, X509_STORE_load_store, X509_STORE_set_default_paths_ex, X509_STORE_set_default_paths, X509_STORE_load_locations_ex, X509_STORE_load_locations - X509_STORE manipulation</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_vfy.h&gt;
 typedef x509_store_st X509_STORE;
 int X509_STORE_add_cert(X509_STORE *xs, const X509 *x);
 int X509_STORE_add_crl(X509_STORE *xs, X509_CRL *x);
 int X509_STORE_set_depth(X509_STORE *store, int depth);
 int X509_STORE_set_flags(X509_STORE *xs, unsigned long flags);
 int X509_STORE_set_purpose(X509_STORE *xs, int purpose);
 int X509_STORE_set_trust(X509_STORE *xs, int trust);
 X509_LOOKUP *X509_STORE_add_lookup(X509_STORE *store,
                                    X509_LOOKUP_METHOD *meth);
 int X509_STORE_set_default_paths_ex(X509_STORE *xs, OSSL_LIB_CTX *libctx,
                                     const char *propq);
 int X509_STORE_set_default_paths(X509_STORE *xs);
 int X509_STORE_load_file_ex(X509_STORE *xs, const char *file,
                             OSSL_LIB_CTX *libctx, const char *propq);
 int X509_STORE_load_file(X509_STORE *xs, const char *file);
 int X509_STORE_load_path(X509_STORE *xs, const char *dir);
 int X509_STORE_load_store_ex(X509_STORE *xs, const char *uri,
                              OSSL_LIB_CTX *libctx, const char *propq);
 int X509_STORE_load_store(X509_STORE *xs, const char *uri);
 int X509_STORE_load_locations_ex(X509_STORE *xs, const char *file,
                                  const char *dir, OSSL_LIB_CTX *libctx,
                                  const char *propq);
 int X509_STORE_load_locations(X509_STORE *xs,
                               const char *file, const char *dir);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>X509_STORE</b> structure is intended to be a consolidated mechanism for holding information about X.509 certificates and CRLs, and constructing and validating chains of certificates terminating in trusted roots. It admits multiple lookup mechanisms and efficient scaling performance with large numbers of certificates, and a great deal of flexibility in how validation and policy checks are performed.</p>
<p>Details of the chain building and checking process are described in &quot;Certification Path Building&quot; in <b>openssl-verification-options</b>(1) and &quot;Certification Path Validation&quot; in <b>openssl-verification-options</b>(1).</p>
<p><b>X509_STORE_new</b>(3) creates an empty <b>X509_STORE</b> structure, which contains no information about trusted certificates or where such certificates are located on disk, and is generally not usable. Normally, trusted certificates will be added to the <b>X509_STORE</b> to prepare it for use, via mechanisms such as <b>X509_STORE_add_lookup()</b> and <b>X509_LOOKUP_file()</b>, or <b>PEM_read_bio_X509_AUX()</b> and <b>X509_STORE_add_cert()</b>. CRLs can also be added, and many behaviors configured as desired.</p>
<p>Once the <b>X509_STORE</b> is suitably configured, <b>X509_STORE_CTX_new()</b> is used to instantiate a single-use <b>X509_STORE_CTX</b> for each chain-building and verification operation. That process includes providing the end-entity certificate to be verified and an additional set of untrusted certificates that may be used in chain-building. As such, it is expected that the certificates included in the <b>X509_STORE</b> are certificates that represent trusted entities such as root certificate authorities (CAs). OpenSSL represents these trusted certificates internally as <b>X509</b> objects with an associated <b>X509_CERT_AUX</b>, as are produced by <b>PEM_read_bio_X509_AUX()</b> and similar routines that refer to X509_AUX. The public interfaces that operate on such trusted certificates still operate on pointers to <b>X509</b> objects, though.</p>
<p><b>X509_STORE_add_cert()</b> and <b>X509_STORE_add_crl()</b> add the respective object to the <b>X509_STORE</b>'s local storage. Untrusted objects should not be added in this way. The added object's reference count is incremented by one, hence the caller retains ownership of the object and needs to free it when it is no longer needed.</p>
<p><b>X509_STORE_set_depth()</b>, <b>X509_STORE_set_flags()</b>, <b>X509_STORE_set_purpose()</b>, <b>X509_STORE_set_trust()</b>, and <b>X509_STORE_set1_param()</b> set the default values for the corresponding values used in certificate chain validation. Their behavior is documented in the corresponding <b>X509_VERIFY_PARAM</b> manual pages, e.g., <b>X509_VERIFY_PARAM_set_depth</b>(3). The <b>X509_STORE</b> <b>MUST NOT</b> be NULL.</p>
<p><b>X509_STORE_add_lookup()</b> finds or creates a <b>X509_LOOKUP</b>(3) with the <b>X509_LOOKUP_METHOD</b>(3) <i>meth</i> and adds it to the <b>X509_STORE</b> <i>store</i>. This also associates the <b>X509_STORE</b> with the lookup, so <b>X509_LOOKUP</b> functions can look up objects in that store.</p>
<p><b>X509_STORE_load_file_ex()</b> loads trusted certificate(s) into an <b>X509_STORE</b> from a given file. The library context <i>libctx</i> and property query <i>propq</i> are used when fetching algorithms from providers.</p>
<p><b>X509_STORE_load_file()</b> is similar to <b>X509_STORE_load_file_ex()</b> but uses NULL for the library context <i>libctx</i> and property query <i>propq</i>.</p>
<p><b>X509_STORE_load_path()</b> loads trusted certificate(s) into an <b>X509_STORE</b> from a given directory path. The certificates in the directory must be in hashed form, as documented in <b>X509_LOOKUP_hash_dir</b>(3).</p>
<p><b>X509_STORE_load_store_ex()</b> loads trusted certificate(s) into an <b>X509_STORE</b> from a store at a given URI. The library context <i>libctx</i> and property query <i>propq</i> are used when fetching algorithms from providers.</p>
<p><b>X509_STORE_load_store()</b> is similar to <b>X509_STORE_load_store_ex()</b> but uses NULL for the library context <i>libctx</i> and property query <i>propq</i>.</p>
<p><b>X509_STORE_load_locations_ex()</b> combines <b>X509_STORE_load_file_ex()</b> and <b>X509_STORE_load_path()</b> for a given file and/or directory path. It is permitted to specify just a file, just a directory, or both paths.</p>
<p><b>X509_STORE_load_locations()</b> is similar to <b>X509_STORE_load_locations_ex()</b> but uses NULL for the library context <i>libctx</i> and property query <i>propq</i>.</p>
<p><b>X509_STORE_set_default_paths_ex()</b> is somewhat misnamed, in that it does not set what default paths should be used for loading certificates. Instead, it loads certificates into the <b>X509_STORE</b> from the hardcoded default paths. The library context <i>libctx</i> and property query <i>propq</i> are used when fetching algorithms from providers.</p>
<p><b>X509_STORE_set_default_paths()</b> is similar to <b>X509_STORE_set_default_paths_ex()</b> but uses NULL for the library context <i>libctx</i> and property query <i>propq</i>.</p> <h2>RETURN VALUES</h2>
<p><b>X509_STORE_add_cert()</b>, <b>X509_STORE_add_crl()</b>, <b>X509_STORE_set_depth()</b>, <b>X509_STORE_set_flags()</b>, <b>X509_STORE_set_purpose()</b>, <b>X509_STORE_set_trust()</b>, <b>X509_STORE_load_file_ex()</b>, <b>X509_STORE_load_file()</b>, <b>X509_STORE_load_path()</b>, <b>X509_STORE_load_store_ex()</b>, <b>X509_STORE_load_store()</b>, <b>X509_STORE_load_locations_ex()</b>, <b>X509_STORE_load_locations()</b>, <b>X509_STORE_set_default_paths_ex()</b> and <b>X509_STORE_set_default_paths()</b> return 1 on success or 0 on failure.</p>
<p><b>X509_STORE_add_lookup()</b> returns the found or created <b>X509_LOOKUP</b>(3), or NULL on error.</p> <h2>SEE ALSO</h2>
<p><b>X509_LOOKUP_hash_dir</b>(3). <b>X509_VERIFY_PARAM_set_depth</b>(3). <b>X509_STORE_new</b>(3), <b>X509_STORE_get0_param</b>(3)</p> <h2>HISTORY</h2>
<p>The functions <b>X509_STORE_set_default_paths_ex()</b>, <b>X509_STORE_load_file_ex()</b>, <b>X509_STORE_load_store_ex()</b> and <b>X509_STORE_load_locations_ex()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

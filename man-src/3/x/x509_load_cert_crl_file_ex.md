---
title: "X509_load_cert_crl_file_ex(3)"
name: "x509_load_cert_crl_file_ex"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_load_cert_crl_file_ex/"
description: "X509_LOOKUP_hash_dir, X509_LOOKUP_file, X509_LOOKUP_store, X509_load_cert_file_ex, X509_load_cert_file, X509_load_crl_file, X509_load_cert_crl_file_ex, X509_load_cert_crl_file – Default OpenSSL certificate lookup methods"
---

<p>X509_LOOKUP_hash_dir, X509_LOOKUP_file, X509_LOOKUP_store, X509_load_cert_file_ex, X509_load_cert_file, X509_load_crl_file, X509_load_cert_crl_file_ex, X509_load_cert_crl_file – Default OpenSSL certificate lookup methods</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_vfy.h&gt;
 X509_LOOKUP_METHOD *X509_LOOKUP_hash_dir(void);
 X509_LOOKUP_METHOD *X509_LOOKUP_file(void);
 X509_LOOKUP_METHOD *X509_LOOKUP_store(void);
 int X509_load_cert_file_ex(X509_LOOKUP *ctx, const char *file, int type,
                            OSSL_LIB_CTX *libctx, const char *propq);
 int X509_load_cert_file(X509_LOOKUP *ctx, const char *file, int type);
 int X509_load_crl_file(X509_LOOKUP *ctx, const char *file, int type);
 int X509_load_cert_crl_file_ex(X509_LOOKUP *ctx, const char *file, int type,
                                OSSL_LIB_CTX *libctx, const char *propq);
 int X509_load_cert_crl_file(X509_LOOKUP *ctx, const char *file, int type);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_LOOKUP_hash_dir</b> and <b>X509_LOOKUP_file</b>, and <b>X509_LOOKUP_store</b> are certificate and CRL lookup methods to use with <b>X509_STORE</b>, provided by OpenSSL library.</p>
<p>Users of the library typically do not need to create instances of these methods manually, they would be created automatically by <b>X509_STORE_load_locations</b>(3) or <b>SSL_CTX_load_verify_locations</b>(3) functions.</p>
<p>Internally loading of certificates and CRLs is implemented via functions <b>X509_load_cert_crl_file</b>, <b>X509_load_cert_file</b> and <b>X509_load_crl_file</b>. These functions support parameter <i>type</i>, which can be one of constants <b>FILETYPE_PEM</b>, <b>FILETYPE_ASN1</b> and <b>FILETYPE_DEFAULT</b>. They load certificates and/or CRLs from specified file into memory cache of <b>X509_STORE</b> objects which given <b>ctx</b> parameter is associated with.</p>
<p>Functions <b>X509_load_cert_file</b> and <b>X509_load_crl_file</b> can load both PEM and DER formats depending of type value. Because DER format cannot contain more than one certificate or CRL object (while PEM can contain several concatenated PEM objects) <b>X509_load_cert_crl_file</b> with <b>FILETYPE_ASN1</b> is equivalent to <b>X509_load_cert_file</b>.</p>
<p>Constant <b>FILETYPE_DEFAULT</b> with NULL filename causes these functions to load default certificate store file (see <b>X509_STORE_set_default_paths</b>(3).</p>
<p>Functions return number of objects loaded from file or 0 in case of error.</p>
<p>Both methods support adding several certificate locations into one <b>X509_STORE</b>.</p>
<p>This page documents certificate store formats used by these methods and caching policy.</p> <h3>File Method</h3>
<p>The <b>X509_LOOKUP_file</b> method loads all the certificates or CRLs present in a file into memory at the time the file is added as a lookup source.</p>
<p>File format is ASCII text which contains concatenated PEM certificates and CRLs.</p>
<p>This method should be used by applications which work with a small set of CAs.</p> <h3>Hashed Directory Method</h3>
<p><b>X509_LOOKUP_hash_dir</b> is a more advanced method, which loads certificates and CRLs on demand, and caches them in memory once they are loaded. As of OpenSSL 1.0.0, it also checks for newer CRLs upon each lookup, so that newer CRLs are as soon as they appear in the directory.</p>
<p>The directory should contain one certificate or CRL per file in PEM format, with a filename of the form <i>hash</i>.<i>N</i> for a certificate, or <i>hash</i>.<b>r</b><i>N</i> for a CRL. The <i>hash</i> is the value returned by the <b>X509_NAME_hash_ex</b>(3) function applied to the subject name for certificates or issuer name for CRLs. The hash can also be obtained via the <b>-hash</b> option of the <b>openssl-x509</b>(1) or <b>openssl-crl</b>(1) commands.</p>
<p>The .<i>N</i> or .<b>r</b><i>N</i> suffix is a sequence number that starts at zero, and is incremented consecutively for each certificate or CRL with the same <i>hash</i> value. Gaps in the sequence numbers are not supported, it is assumed that there are no more objects with the same hash beyond the first missing number in the sequence.</p>
<p>Sequence numbers make it possible for the directory to contain multiple certificates with same subject name hash value. For example, it is possible to have in the store several certificates with same subject or several CRLs with same issuer (and, for example, different validity period).</p>
<p>When checking for new CRLs once one CRL for given hash value is loaded, hash_dir lookup method checks only for certificates with sequence number greater than that of the already cached CRL.</p>
<p>Note that the hash algorithm used for subject name hashing changed in OpenSSL 1.0.0, and all certificate stores have to be rehashed when moving from OpenSSL 0.9.8 to 1.0.0.</p>
<p>OpenSSL includes a <b>openssl-rehash</b>(1) utility which creates symlinks with hashed names for all files with <i>.pem</i> suffix in a given directory.</p> <h3>OSSL_STORE Method</h3>
<p><b>X509_LOOKUP_store</b> is a method that allows access to any store of certificates and CRLs through any loader supported by <b>ossl_store</b>(7). It works with the help of URIs, which can be direct references to certificates or CRLs, but can also be references to catalogues of such objects (that behave like directories).</p>
<p><b>X509_LOOKUP_store</b> ignores in its input anything else besides certificates and CRLs since OpenSSL 4.0.</p>
<p>This method overlaps the &quot;File Method&quot; and &quot;Hashed Directory Method&quot; because of the 'file:' scheme loader. It does no caching of its own, but can use a caching <b>ossl_store</b>(7) loader, and therefore depends on the loader's capability.</p> <h2>RETURN VALUES</h2>
<p><b>X509_LOOKUP_hash_dir()</b>, <b>X509_LOOKUP_file()</b> and <b>X509_LOOKUP_store()</b> always return a valid <b>X509_LOOKUP_METHOD</b> structure.</p>
<p><b>X509_load_cert_file()</b>, <b>X509_load_crl_file()</b> and <b>X509_load_cert_crl_file()</b> return the number of loaded objects or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>PEM_read_PrivateKey</b>(3), <b>X509_STORE_load_locations</b>(3), <b>SSL_CTX_load_verify_locations</b>(3), <b>X509_LOOKUP_meth_new</b>(3), <b>ossl_store</b>(7)</p> <h2>HISTORY</h2>
<p>The functions <b>X509_load_cert_file_ex()</b>, <b>X509_load_cert_crl_file_ex()</b> and <b>X509_LOOKUP_store()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

---
title: "OSSL_STORE_INFO_set0_NAME_description(3)"
name: "ossl_store_info_set0_name_description"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_store_info_set0_name_description/"
description: "OSSL_STORE_INFO, OSSL_STORE_INFO_get_type, OSSL_STORE_INFO_get0_NAME, OSSL_STORE_INFO_get0_NAME_description, OSSL_STORE_INFO_get0_PARAMS, OSSL_STORE_INFO_get0_PUBKEY, OSSL_STORE_INFO_get0_PKEY, OSSL_STORE_INFO_get0_CERT, OSSL_STORE_INFO_get0_CRL, OSSL_STORE_INFO_get0_SKEY, OSSL_STORE_INFO_get1_NAME, OSSL_STORE_INFO_get1_NAME_description, OSSL_STORE_INFO_get1_PARAMS, OSSL_STORE_INFO_get1_PUBKEY, OSSL_STORE_INFO_get1_PKEY, OSSL_STORE_INFO_get1_CERT, OSSL_STORE_INFO_get1_CRL, OSSL_STORE_INFO_get1_SKEY, OSSL_STORE_INFO_type_string, OSSL_STORE_INFO_free, OSSL_STORE_INFO_new_NAME, OSSL_STORE_INFO_set0_NAME_description, OSSL_STORE_INFO_new_PARAMS, OSSL_STORE_INFO_new_PUBKEY, OSSL_STORE_INFO_new_PKEY, OSSL_STORE_INFO_new_CERT, OSSL_STORE_INFO_new_CRL, OSSL_STORE_INFO_new, OSSL_STORE_INFO_new_SKEY, OSSL_STORE_INFO_get0_data – Functions to manipulate OSSL_STORE_INFO objects"
---

<p>OSSL_STORE_INFO, OSSL_STORE_INFO_get_type, OSSL_STORE_INFO_get0_NAME, OSSL_STORE_INFO_get0_NAME_description, OSSL_STORE_INFO_get0_PARAMS, OSSL_STORE_INFO_get0_PUBKEY, OSSL_STORE_INFO_get0_PKEY, OSSL_STORE_INFO_get0_CERT, OSSL_STORE_INFO_get0_CRL, OSSL_STORE_INFO_get0_SKEY, OSSL_STORE_INFO_get1_NAME, OSSL_STORE_INFO_get1_NAME_description, OSSL_STORE_INFO_get1_PARAMS, OSSL_STORE_INFO_get1_PUBKEY, OSSL_STORE_INFO_get1_PKEY, OSSL_STORE_INFO_get1_CERT, OSSL_STORE_INFO_get1_CRL, OSSL_STORE_INFO_get1_SKEY, OSSL_STORE_INFO_type_string, OSSL_STORE_INFO_free, OSSL_STORE_INFO_new_NAME, OSSL_STORE_INFO_set0_NAME_description, OSSL_STORE_INFO_new_PARAMS, OSSL_STORE_INFO_new_PUBKEY, OSSL_STORE_INFO_new_PKEY, OSSL_STORE_INFO_new_CERT, OSSL_STORE_INFO_new_CRL, OSSL_STORE_INFO_new, OSSL_STORE_INFO_new_SKEY, OSSL_STORE_INFO_get0_data - Functions to manipulate OSSL_STORE_INFO objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/store.h&gt;
 typedef struct ossl_store_info_st OSSL_STORE_INFO;
 int OSSL_STORE_INFO_get_type(const OSSL_STORE_INFO *store_info);
 const char *OSSL_STORE_INFO_get0_NAME(const OSSL_STORE_INFO *store_info);
 char *OSSL_STORE_INFO_get1_NAME(const OSSL_STORE_INFO *store_info);
 const char *OSSL_STORE_INFO_get0_NAME_description(const OSSL_STORE_INFO
                                                   *store_info);
 char *OSSL_STORE_INFO_get1_NAME_description(const OSSL_STORE_INFO *store_info);
 EVP_PKEY *OSSL_STORE_INFO_get0_PARAMS(const OSSL_STORE_INFO *store_info);
 EVP_PKEY *OSSL_STORE_INFO_get1_PARAMS(const OSSL_STORE_INFO *store_info);
 EVP_PKEY *OSSL_STORE_INFO_get0_PUBKEY(const OSSL_STORE_INFO *info);
 EVP_PKEY *OSSL_STORE_INFO_get1_PUBKEY(const OSSL_STORE_INFO *info);
 EVP_PKEY *OSSL_STORE_INFO_get0_PKEY(const OSSL_STORE_INFO *store_info);
 EVP_PKEY *OSSL_STORE_INFO_get1_PKEY(const OSSL_STORE_INFO *store_info);
 X509 *OSSL_STORE_INFO_get0_CERT(const OSSL_STORE_INFO *store_info);
 X509 *OSSL_STORE_INFO_get1_CERT(const OSSL_STORE_INFO *store_info);
 X509_CRL *OSSL_STORE_INFO_get0_CRL(const OSSL_STORE_INFO *store_info);
 X509_CRL *OSSL_STORE_INFO_get1_CRL(const OSSL_STORE_INFO *store_info);
 EVP_SKEY *OSSL_STORE_INFO_get0_SKEY(const OSSL_STORE_INFO *store_info);
 EVP_SKEY *OSSL_STORE_INFO_get1_SKEY(const OSSL_STORE_INFO *store_info);
 const char *OSSL_STORE_INFO_type_string(int type);
 void OSSL_STORE_INFO_free(OSSL_STORE_INFO *store_info);
 OSSL_STORE_INFO *OSSL_STORE_INFO_new_NAME(char *name);
 int OSSL_STORE_INFO_set0_NAME_description(OSSL_STORE_INFO *info, char *desc);
 OSSL_STORE_INFO *OSSL_STORE_INFO_new_PARAMS(DSA *dsa_params);
 OSSL_STORE_INFO *OSSL_STORE_INFO_new_PUBKEY(EVP_PKEY *pubkey);
 OSSL_STORE_INFO *OSSL_STORE_INFO_new_PKEY(EVP_PKEY *pkey);
 OSSL_STORE_INFO *OSSL_STORE_INFO_new_CERT(X509 *x509);
 OSSL_STORE_INFO *OSSL_STORE_INFO_new_CRL(X509_CRL *crl);
 OSSL_STORE_INFO *OSSL_STORE_INFO_new_SKEY(EVP_SKEY *skey);
 OSSL_STORE_INFO *OSSL_STORE_INFO_new(int type, void *data);
 void *OSSL_STORE_INFO_get0_data(int type, const OSSL_STORE_INFO *info);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are primarily useful for applications to retrieve supported objects from <b>OSSL_STORE_INFO</b> objects and for scheme specific loaders to create <b>OSSL_STORE_INFO</b> holders.</p> <h3>Types</h3>
<p><b>OSSL_STORE_INFO</b> is an opaque type that's just an intermediary holder for the objects that have been retrieved by <b>OSSL_STORE_load()</b> and similar functions. Supported OpenSSL type object can be extracted using one of STORE_INFO_get0_&lt;TYPE&gt;() where &lt;TYPE&gt; can be NAME, PARAMS, PKEY, CERT, or CRL. The life time of this extracted object is as long as the life time of the <b>OSSL_STORE_INFO</b> it was extracted from, so care should be taken not to free the latter too early. As an alternative, STORE_INFO_get1_&lt;TYPE&gt;() extracts a duplicate (or the same object with its reference count increased), which can be used after the containing <b>OSSL_STORE_INFO</b> has been freed. The object returned by STORE_INFO_get1_&lt;TYPE&gt;() must be freed separately by the caller. See &quot;SUPPORTED OBJECTS&quot; for more information on the types that are supported.</p> <h3>Functions</h3>
<p><b>OSSL_STORE_INFO_get_type()</b> takes a <b>OSSL_STORE_INFO</b> and returns the STORE type number for the object inside.</p>
<p><b>STORE_INFO_get_type_string()</b> takes a STORE type number and returns a short string describing it.</p>
<p><b>OSSL_STORE_INFO_get0_NAME()</b>, <b>OSSL_STORE_INFO_get0_NAME_description()</b>, <b>OSSL_STORE_INFO_get0_PARAMS()</b>, <b>OSSL_STORE_INFO_get0_PUBKEY()</b>, <b>OSSL_STORE_INFO_get0_PKEY()</b>, <b>OSSL_STORE_INFO_get0_CERT()</b>, <b>OSSL_STORE_INFO_get0_CRL()</b>, <b>OSSL_STORE_INFO_get0_SKEY()</b> all take a <b>OSSL_STORE_INFO</b> and return the object it holds if the <b>OSSL_STORE_INFO</b> type (as returned by <b>OSSL_STORE_INFO_get_type()</b>) matches the function, otherwise NULL.</p>
<p><b>OSSL_STORE_INFO_get1_NAME()</b>, <b>OSSL_STORE_INFO_get1_NAME_description()</b>, <b>OSSL_STORE_INFO_get1_PARAMS()</b>, <b>OSSL_STORE_INFO_get1_PUBKEY()</b>, <b>OSSL_STORE_INFO_get1_PKEY()</b>, <b>OSSL_STORE_INFO_get1_CERT()</b> and <b>OSSL_STORE_INFO_get1_CRL()</b>, <b>OSSL_STORE_INFO_get1_SKEY()</b> all take a <b>OSSL_STORE_INFO</b> and return a duplicate the object it holds if the <b>OSSL_STORE_INFO</b> type (as returned by <b>OSSL_STORE_INFO_get_type()</b>) matches the function, otherwise NULL.</p>
<p><b>OSSL_STORE_INFO_free()</b> frees a <b>OSSL_STORE_INFO</b> and its contained type. If the argument is NULL, nothing is done.</p>
<p><b>OSSL_STORE_INFO_new_NAME()</b> , <b>OSSL_STORE_INFO_new_PARAMS()</b>, , <b>OSSL_STORE_INFO_new_PUBKEY()</b>, <b>OSSL_STORE_INFO_new_PKEY()</b>, <b>OSSL_STORE_INFO_new_CERT()</b>, <b>OSSL_STORE_INFO_new_CRL()</b> and <b>OSSL_STORE_INFO_new_SKEY()</b> create a <b>OSSL_STORE_INFO</b> object to hold the given input object. On success the input object is consumed.</p>
<p>Additionally, for <b>OSSL_STORE_INFO_NAME</b> objects, <b>OSSL_STORE_INFO_set0_NAME_description()</b> can be used to add an extra description. This description is meant to be human readable and should be used for information printout.</p>
<p><b>OSSL_STORE_INFO_new()</b> creates a <b>OSSL_STORE_INFO</b> with an arbitrary <i>type</i> number and <i>data</i> structure. It's the responsibility of the caller to define type numbers other than the ones defined by <i>&lt;openssl/store.h&gt;</i>, and to handle freeing the associated data structure on their own. <i>Using type numbers that are defined by &lt;openssl/store.h&gt; may cause</i> <i>undefined behaviours, including crashes</i>.</p>
<p><b>OSSL_STORE_INFO_get0_data()</b> returns the data pointer that was passed to <b>OSSL_STORE_INFO_new()</b> if <i>type</i> matches the type number in <i>info</i>.</p>
<p><b>OSSL_STORE_INFO_new()</b> and <b>OSSL_STORE_INFO_get0_data()</b> may be useful for applications that define their own STORE data, but must be used with care.</p> <h2>SUPPORTED OBJECTS</h2>
<p>Currently supported object types are:</p>
<dl> 
<dt>OSSL_STORE_INFO_NAME</dt> 
<dd>A name is exactly that, a name. It's like a name in a directory, but formatted as a complete URI. For example, the path in URI &quot;file:/foo/bar/&quot; could include a file named &quot;cookie.pem&quot;, and in that case, the returned <b>OSSL_STORE_INFO_NAME</b> object would have the URI &quot;file:/foo/bar/cookie.pem&quot;, which can be used by the application to get the objects in that file. This can be applied to all schemes that can somehow support a listing of object URIs. <p>For &quot;file:&quot; URIs that are used without the explicit scheme, the returned name will be the path of each object, so if &quot;/foo/bar&quot; was given and that path has the file &quot;cookie.pem&quot;, the name &quot;/foo/bar/cookie.pem&quot; will be returned.</p> <p>The returned URI is considered canonical and must be unique and permanent for the storage where the object (or collection of objects) resides. Each loader is responsible for ensuring that it only returns canonical URIs. However, it's possible that certain schemes allow an object (or collection thereof) to be reached with alternative URIs; just because one URI is canonical doesn't mean that other variants can't be used.</p> <p>At the discretion of the loader that was used to get these names, an extra description may be attached as well.</p> </dd> 
<dt>OSSL_STORE_INFO_PARAMS</dt> 
<dd>Key parameters.</dd> 
<dt>OSSL_STORE_INFO_PKEY</dt> 
<dd>A keypair or just a private key (possibly with key parameters).</dd> 
<dt>OSSL_STORE_INFO_PUBKEY</dt> 
<dd>A public key (possibly with key parameters).</dd> 
<dt>OSSL_STORE_INFO_CERT</dt> 
<dd>An X.509 certificate.</dd> 
<dt>OSSL_STORE_INFO_CRL</dt> 
<dd>A X.509 certificate revocation list.</dd> 
<dt>OSSL_STORE_INFO_SKEY</dt> 
<dd>A symmetric key object.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>OSSL_STORE_INFO_get_type()</b> returns the STORE type number of the given <b>OSSL_STORE_INFO</b>. There is no error value.</p>
<p><b>OSSL_STORE_INFO_get0_NAME()</b>, <b>OSSL_STORE_INFO_get0_NAME_description()</b>, <b>OSSL_STORE_INFO_get0_PARAMS()</b>, <b>OSSL_STORE_INFO_get0_PKEY()</b>, <b>OSSL_STORE_INFO_get0_CERT()</b>, <b>OSSL_STORE_INFO_get0_CRL()</b> and <b>OSSL_STORE_INFO_get0_SKEY()</b> all return a pointer to the OpenSSL object on success, NULL otherwise.</p>
<p><b>OSSL_STORE_INFO_get1_NAME()</b>, <b>OSSL_STORE_INFO_get1_NAME_description()</b>, <b>OSSL_STORE_INFO_get1_PARAMS()</b>, <b>OSSL_STORE_INFO_get1_PKEY()</b>, <b>OSSL_STORE_INFO_get1_CERT()</b>, <b>OSSL_STORE_INFO_get1_CRL()</b> and <b>OSSL_STORE_INFO_get1_SKEY()</b> all return a pointer to a duplicate of the OpenSSL object on success, NULL otherwise.</p>
<p><b>OSSL_STORE_INFO_type_string()</b> returns a string on success, or NULL on failure.</p>
<p><b>OSSL_STORE_INFO_new_NAME()</b>, <b>OSSL_STORE_INFO_new_PARAMS()</b>, <b>OSSL_STORE_INFO_new_PKEY()</b>, <b>OSSL_STORE_INFO_new_CERT()</b>, <b>OSSL_STORE_INFO_new_CRL()</b> and <b>OSSL_STORE_INFO_new_SKEY()</b> return a <b>OSSL_STORE_INFO</b> pointer on success, or NULL on failure.</p>
<p><b>OSSL_STORE_INFO_set0_NAME_description()</b> returns 1 on success, or 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>ossl_store</b>(7), <b>OSSL_STORE_open</b>(3), <b>OSSL_STORE_register_loader</b>(3)</p> <h2>HISTORY</h2>
<p>The OSSL_STORE API was added in OpenSSL 1.1.1.</p>
<p>The OSSL_STORE_INFO_PUBKEY object type was added in OpenSSL 3.0.</p>
<p><b>OSSL_STORE_INFO_get0_SKEY()</b>, <b>OSSL_STORE_INFO_get1_SKEY()</b> and <b>OSSL_STORE_INFO_new_SKEY()</b> were added in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

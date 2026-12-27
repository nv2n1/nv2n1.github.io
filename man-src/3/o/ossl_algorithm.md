---
title: "OSSL_ALGORITHM(3)"
name: "ossl_algorithm"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_algorithm/"
description: "OSSL_ALGORITHM – OpenSSL Core type to define a fetchable algorithm"
---

<p>OSSL_ALGORITHM – OpenSSL Core type to define a fetchable algorithm</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/core.h&gt;
 typedef struct ossl_algorithm_st OSSL_ALGORITHM;
 struct ossl_algorithm_st {
     const char *algorithm_names;     /* key */
     const char *property_definition; /* key */
     const OSSL_DISPATCH *implementation;
     const char *algorithm_description;
 };</code></pre><h2>DESCRIPTION</h2>
<p>The <b>OSSL_ALGORITHM</b> type is a <i>public structure</i> that describes an algorithm that a <b>provider</b>(7) provides. Arrays of this type are returned by providers on demand from the OpenSSL libraries to describe what algorithms the providers provide implementations of, and with what properties.</p>
<p>Arrays of this type must be terminated with a tuple where <i>algorithm_names</i> is NULL.</p>
<p>This type of array is typically returned by the provider's operation querying function, further described in &quot;Provider Functions&quot; in <b>provider-base</b>(7).</p> <h3><b>OSSL_ALGORITHM</b> fields</h3>
<dl> 
<dt><i>algorithm_names</i></dt> 
<dd>This string is a colon separated set of names / identities, and is used by the appropriate fetching functionality (such as <b>EVP_CIPHER_fetch</b>(3), <b>EVP_MD_fetch</b>(3), etc) to find the desired algorithm. <p>Multiple names / identities allow a specific algorithm implementation to be fetched multiple ways. For example, the RSA algorithm has the following known identities:</p> </dd>
</dl> <ul> <li>&quot;RSA&quot;</li> <li>&quot;rsaEncryption&quot; <p>This is the name of the algorithm's OBJECT IDENTIFIER (OID), as given by the PKCS#1 RFC's ASN.1 module &lt;https://www.rfc-editor.org/rfc/rfc8017#appendix-C&gt;</p> </li> <li>1.2.840.113549.1.1.1 <p>This is the OID itself for &quot;rsaEncryption&quot;, in canonical decimal text form.</p> </li>
</ul> <p>The resulting <i>algorithm_names</i> string would look like this:</p>

<pre> &quot;RSA:rsaEncryption:1.2.840.113549.1.1.1&quot;
</pre>
<p>The OpenSSL libraries use the first of the algorithm names as the main or canonical name, on a per algorithm implementation basis.</p>
<p>See the notes &quot;On the subject of algorithm names&quot; below for a more in depth discussion on <i>algorithm_names</i> and how that may interact with applications and libraries, including OpenSSL's.</p> <dl> 
<dt><i>property_definition</i></dt> 
<dd>This string defines a set of properties associated with a particular algorithm implementation, and is used by the appropriate fetching functionality (such as <b>EVP_CIPHER_fetch</b>(3), <b>EVP_MD_fetch</b>(3), etc) for a finer grained lookup of an algorithm implementation, which is useful in case multiple implementations of the same algorithm are available. <p>See <b>property</b>(7) for a further description of the contents of this string.</p> </dd> 
<dt><i>implementation</i></dt> 
<dd>Pointer to an <b>OSSL_DISPATCH</b>(3) array, containing pointers to the functions of a particular algorithm implementation.</dd> 
<dt><i>algorithm_description</i></dt> 
<dd>A string with a short human-readable description of the algorithm.</dd>
</dl> <h2>NOTES</h2> <h3>On the subject of algorithm names</h3>
<p>Providers may find the need to register ASN.1 OIDs for algorithms using <b>OBJ_create</b>(3) (via the <b>core_obj_create</b> upcall described in <b>provider-base</b>(7), because some application or library -- possibly still the OpenSSL libraries, even -- use NIDs to look up algorithms.</p>
<p>In that scenario, you must make sure that the corresponding <b>OSSL_ALGORITHM</b>'s <i>algorithm_names</i> includes both the short and the long name.</p>
<p>Most of the time, registering ASN.1 OIDs like this shouldn't be necessary, and applications and libraries are encouraged to use <b>OBJ_obj2txt</b>(3) to get a text representation of the OID, which may be a long or short name for OIDs that are registered, or the OID itself in canonical decimal text form if not (or if <b>OBJ_obj2txt</b>(3) is called with <i>no_name</i> = 1).</p>
<p>It's recommended to make sure that the corresponding <b>OSSL_ALGORITHM</b>'s <i>algorithm_names</i> include known names as well as the OID itself in canonical decimal text form. That should cover all scenarios.</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7), <b>provider-base</b>(7), <b>openssl-core.h</b>(7), <b>openssl-core_dispatch.h</b>(7), <b>OSSL_DISPATCH</b>(3)</p> <h2>HISTORY</h2>
<p><b>OSSL_ALGORITHM</b> was added in OpenSSL 3.0</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

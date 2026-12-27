---
title: "BIO_free_all(3)"
name: "bio_free_all"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_free_all/"
description: "BIO_new_ex, BIO_new, BIO_up_ref, BIO_free, BIO_vfree, BIO_free_all – BIO allocation and freeing functions"
---

<p>BIO_new_ex, BIO_new, BIO_up_ref, BIO_free, BIO_vfree, BIO_free_all – BIO allocation and freeing functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 BIO *BIO_new_ex(OSSL_LIB_CTX *libctx, const BIO_METHOD *type);
 BIO *BIO_new(const BIO_METHOD *type);
 int BIO_up_ref(BIO *a);
 int BIO_free(BIO *a);
 void BIO_vfree(BIO *a);
 void BIO_free_all(BIO *a);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>BIO_new_ex()</b> function returns a new BIO using method <b>type</b> associated with the library context <i>libctx</i> (see <b>OSSL_LIB_CTX</b>(3)). The library context may be NULL to indicate the default library context. <i>type</i> <b>MUST NOT</b> be NULL.</p>
<p>The <b>BIO_new()</b> is the same as <b>BIO_new_ex()</b> except the default library context is always used.</p>
<p><b>BIO_up_ref()</b> increments the reference count associated with the BIO object.</p>
<p><b>BIO_free()</b> frees up a single BIO, <b>BIO_vfree()</b> also frees up a single BIO but it does not return a value. If <b>a</b> is NULL nothing is done. Calling <b>BIO_free()</b> may also have some effect on the underlying I/O structure, for example it may close the file being referred to under certain circumstances. For more details see the individual BIO_METHOD descriptions.</p>
<p><b>BIO_free_all()</b> frees up an entire BIO chain, it does not halt if an error occurs freeing up an individual BIO in the chain. If <b>a</b> is NULL nothing is done.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_new_ex()</b> and <b>BIO_new()</b> return a newly created BIO or NULL if the call fails.</p>
<p><b>BIO_up_ref()</b> and <b>BIO_free()</b> return 1 for success and 0 for failure.</p>
<p><b>BIO_free_all()</b> and <b>BIO_vfree()</b> do not return values.</p> <h2>NOTES</h2>
<p>If <b>BIO_free()</b> is called on a BIO chain it will only free one BIO resulting in a memory leak.</p>
<p>Calling <b>BIO_free_all()</b> on a single BIO has the same effect as calling <b>BIO_free()</b> on it other than the discarded return value.</p> <h2>HISTORY</h2>
<p><b>BIO_set()</b> was removed in OpenSSL 1.1.0 as BIO type is now opaque.</p>
<p><b>BIO_new_ex()</b> was added in OpenSSL 3.0.</p> <h2>EXAMPLES</h2>
<p>Create a memory BIO:</p>

<pre> BIO *mem = BIO_new(BIO_s_mem());
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

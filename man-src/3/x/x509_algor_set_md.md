---
title: "X509_ALGOR_set_md(3)"
name: "x509_algor_set_md"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_algor_set_md/"
description: "X509_ALGOR_dup, X509_ALGOR_set0, X509_ALGOR_get0, X509_ALGOR_set_md, X509_ALGOR_cmp, X509_ALGOR_copy – AlgorithmIdentifier functions"
---

<p>X509_ALGOR_dup, X509_ALGOR_set0, X509_ALGOR_get0, X509_ALGOR_set_md, X509_ALGOR_cmp, X509_ALGOR_copy – AlgorithmIdentifier functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 X509_ALGOR *X509_ALGOR_dup(X509_ALGOR *alg);
 int X509_ALGOR_set0(X509_ALGOR *alg, ASN1_OBJECT *aobj, int ptype, void *pval);
 void X509_ALGOR_get0(const ASN1_OBJECT **paobj, int *pptype,
                      const void **ppval, const X509_ALGOR *alg);
 int X509_ALGOR_set_md(X509_ALGOR *alg, const EVP_MD *md);
 int X509_ALGOR_cmp(const X509_ALGOR *a, const X509_ALGOR *b);
 int X509_ALGOR_copy(X509_ALGOR *dest, const X509_ALGOR *src);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_ALGOR_dup()</b> returns a copy of <i>alg</i>.</p>
<p><b>X509_ALGOR_set0()</b> sets the algorithm OID of <i>alg</i> to <i>aobj</i> and the associated parameter type to <i>ptype</i> with value <i>pval</i>. If <i>ptype</i> is <b>V_ASN1_UNDEF</b> the parameter is omitted, otherwise <i>ptype</i> and <i>pval</i> have the same meaning as the <i>type</i> and <i>value</i> parameters to <b>ASN1_TYPE_set()</b>. All the supplied parameters are used internally so must <b>NOT</b> be freed after this call succeeded; otherwise ownership remains with the caller and <i>alg</i> remains untouched.</p>
<p><b>X509_ALGOR_get0()</b> is the inverse of <b>X509_ALGOR_set0()</b>: it returns the algorithm OID in <i>*paobj</i> and the associated parameter in <i>*pptype</i> and <i>*ppval</i> from the <b>AlgorithmIdentifier</b> <i>alg</i>.</p>
<p><b>X509_ALGOR_set_md()</b> sets the <b>AlgorithmIdentifier</b> <i>alg</i> to appropriate values for the message digest <i>md</i>.</p>
<p><b>X509_ALGOR_cmp()</b> compares <i>a</i> and <i>b</i> and returns 0 if they have identical encodings and nonzero otherwise.</p>
<p><b>X509_ALGOR_copy()</b> copies the source values into the dest structs; making a duplicate of each (and free any thing pointed to from within *dest).</p> <h2>RETURN VALUES</h2>
<p><b>X509_ALGOR_dup()</b> returns a valid <b>X509_ALGOR</b> structure or NULL if an error occurred.</p>
<p><b>X509_ALGOR_set0()</b>, <b>X509_ALGOR_set_md()</b>, and <b>X509_ALGOR_copy()</b> return 1 on success or 0 on error.</p>
<p><b>X509_ALGOR_get0()</b> returns no values.</p>
<p><b>X509_ALGOR_cmp()</b> returns 0 if the two parameters have identical encodings and nonzero otherwise.</p> <h2>HISTORY</h2>
<p><b>X509_ALGOR_copy()</b> was added in OpenSSL 1.1.1e.</p>
<p><b>X509_ALGOR_set_md()</b> returns a value since OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

---
title: "BIO_method_type(3)"
name: "bio_method_type"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_method_type/"
description: "BIO_find_type, BIO_next, BIO_method_type – BIO chain traversal"
---

<p>BIO_find_type, BIO_next, BIO_method_type – BIO chain traversal</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 BIO *BIO_find_type(BIO *b, int bio_type);
 BIO *BIO_next(BIO *b);
 int BIO_method_type(const BIO *b);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>BIO_find_type()</b> searches for a <b>BIO</b> of a given type in a chain, starting at <b>BIO</b> <i>b</i>. If <i>type</i> is a specific type (such as <b>BIO_TYPE_MEM</b>) then a search is made for a <b>BIO</b> of that type. If <i>type</i> is a general type (such as <b>BIO_TYPE_SOURCE_SINK</b>) then the next matching <b>BIO</b> of the given general type is searched for. <b>BIO_find_type()</b> returns the next matching <b>BIO</b> or NULL if none is found. If <i>type</i> is <b>BIO_TYPE_NONE</b> it will not find a match.</p>
<p>The following general types are defined: <b>BIO_TYPE_DESCRIPTOR</b>, <b>BIO_TYPE_FILTER</b>, and <b>BIO_TYPE_SOURCE_SINK</b>.</p>
<p>For a list of the specific types, see the <i>&lt;openssl/bio.h&gt;</i> header file.</p>
<p><b>BIO_next()</b> returns the next BIO in a chain. It can be used to traverse all BIOs in a chain or used in conjunction with <b>BIO_find_type()</b> to find all BIOs of a certain type.</p>
<p><b>BIO_method_type()</b> returns the type of a BIO.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_find_type()</b> returns a matching BIO or NULL for no match.</p>
<p><b>BIO_next()</b> returns the next BIO in a chain.</p>
<p><b>BIO_method_type()</b> returns the type of the BIO <i>b</i>.</p> <h2>EXAMPLES</h2>
<p>Traverse a chain looking for digest BIOs:</p>

<pre> BIO *btmp;
 btmp = in_bio; /* in_bio is chain to search through */
 do {
     btmp = BIO_find_type(btmp, BIO_TYPE_MD);
     if (btmp == NULL)
         break; /* Not found */
     /* btmp is a digest BIO, do something with it ...*/
     ...
     btmp = BIO_next(btmp);
 } while (btmp);
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

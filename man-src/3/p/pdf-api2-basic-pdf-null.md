---
title: "PDF::API2::Basic::PDF::Null(3)"
name: "pdf-api2-basic-pdf-null"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-basic-pdf-null/"
description: "PDF::API2::Basic::PDF::Null – Low-level PDF null object"
---

<p>PDF::API2::Basic::PDF::Null – Low-level PDF null object</p> <h2>METHODS</h2> <h3>PDF::API2::Basic::PDF::Null-&gt;new</h3>
<p>Returns the null object. There is only one null object.</p> <h3>$s-&gt;realise</h3>
<p>Pretends to finish reading the object.</p> <h3>$s-&gt;outobjdeep</h3>
<p>Output the object in PDF format.</p> <h3>$s-&gt;is_obj</h3>
<p>Returns false because null is not a full object.</p> <h3>$s-&gt;copy</h3>
<p>Another no-op.</p> <h3>$s-&gt;val</h3>
<p>Return undef.</p>

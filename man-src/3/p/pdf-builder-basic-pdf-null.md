---
title: "PDF::Builder::Basic::PDF::Null(3)"
name: "pdf-builder-basic-pdf-null"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-basic-pdf-null/"
description: "PDF::Builder::Basic::PDF::Null – PDF Null type object"
---

<p>PDF::Builder::Basic::PDF::Null – PDF Null type object</p>
<p>This is a subclass of PDF::Builder::Basic::PDF::Objind and cannot be subclassed</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    PDF::Builder::Basic::PDF::Null-&gt;new()
</pre>

<p>Returns the null object. There is only one null object.</p> <h3>realise</h3>
<pre>    $s-&gt;realise()
</pre>

<p>Pretends to finish reading the object.</p> <h3>outobjdeep</h3>
<pre>    $s-&gt;outobjdeep()
</pre>

<p>Output the object in PDF format.</p> <h3>is_obj</h3>
<pre>    $s-&gt;is_obj()
</pre>

<p>Returns false because null is not a full object.</p> <h3>copy</h3>
<pre>    $s-&gt;copy()
</pre>

<p>Another no-op.</p> <h3>val</h3>
<pre>    $s-&gt;val()
</pre>

<p>Return undef.</p>

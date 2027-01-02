---
title: "Text::PDF::Null(3)"
name: "text-pdf-null"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-pdf-null/"
description: "Text::PDF::Null – PDF Null type object. This is a subclass of Text::PDF::Objind and cannot be subclassed."
---

<p>Text::PDF::Null – PDF Null type object. This is a subclass of Text::PDF::Objind and cannot be subclassed.</p> <h2>METHODS</h2> <h3>Text::PDF::Null-&gt;new</h3>
<p>Returns the null object. There is only one null object.</p> <h3>$s-&gt;realise</h3>
<p>Pretends to finish reading the object.</p> <h3>$s-&gt;outobjdeep</h3>
<p>Output the object in PDF format.</p> <h3>$s-&gt;is_obj</h3>
<p>Returns false because null is not a full object.</p> <h3>$s-&gt;copy</h3>
<p>Another no-op.</p> <h3>$s-&gt;val</h3>
<p>Return undef.</p>

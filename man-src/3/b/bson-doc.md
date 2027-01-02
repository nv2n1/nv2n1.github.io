---
title: "BSON::Doc(3)"
name: "bson-doc"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-doc/"
description: "BSON::Doc – BSON type wrapper for ordered documents"
---

<p>BSON::Doc – BSON type wrapper for ordered documents</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    my $ordered = bson_doc( first =&gt; 1, second =&gt; 2 );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON type wrapper representing a document preserves key-value order. It is currently read-only.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

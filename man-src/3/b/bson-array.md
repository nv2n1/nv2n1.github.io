---
title: "BSON::Array(3)"
name: "bson-array"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-array/"
description: "BSON::Array – BSON type wrapper for a list of elements"
---

<p>BSON::Array – BSON type wrapper for a list of elements</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    my $array = bson_array(...);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON type wrapper representing a list of elements. It is currently read-only.</p>
<p>Wrapping is usually not necessary as an ordinary array reference is usually sufficient. This class is helpful for cases where an array reference could be ambiguously interpreted as a top-level document container.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

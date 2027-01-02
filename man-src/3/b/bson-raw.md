---
title: "BSON::Raw(3)"
name: "bson-raw"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-raw/"
description: "BSON::Raw – BSON type wrapper for pre-encoded BSON documents"
---

<p>BSON::Raw – BSON type wrapper for pre-encoded BSON documents</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    my $ordered = bson_raw( $bson_bytes );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON document wrapper for already-encoded BSON bytes.</p>
<p>Generally, end-users should have no need for this; it is provided for optimization purposes for MongoDB or other client libraries.</p> <h2>ATTRIBUTES</h2> <h3>bson</h3>
<p>A string containing a BSON-encoded document. Default is &quot;undef&quot;.</p> <h3>metadata</h3>
<p>A hash reference containing arbitrary metadata about the BSON document. Default is &quot;undef&quot;.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

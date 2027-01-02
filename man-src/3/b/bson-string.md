---
title: "BSON::String(3)"
name: "bson-string"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-string/"
description: "BSON::String – BSON type wrapper for strings"
---

<p>BSON::String – BSON type wrapper for strings</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    bson_string( $string );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON type wrapper for a string value.</p>
<p>Since Perl does not distinguish between numbers and strings, this module provides an explicit string type for a scalar value.</p> <h2>ATTRIBUTES</h2> <h3>value</h3>
<p>A scalar value, which will be stringified during construction. The default is the empty string.</p> <h2>METHODS</h2> <h3>TO_JSON</h3>
<p>Returns value as a string.</p> <h2>OVERLOADING</h2>
<p>The stringification operator (&quot;&quot;) is overloaded to return the &quot;value&quot;, the full &quot;minimal set&quot; of overloaded operations is provided (per overload documentation) and fallback overloading is enabled.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

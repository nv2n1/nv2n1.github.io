---
title: "BSON::Int64(3)"
name: "bson-int64"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-int64/"
description: "BSON::Int64 – BSON type wrapper for Int64"
---

<p>BSON::Int64 – BSON type wrapper for Int64</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    bson_int64( $number );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON type wrapper for a numeric value that would be represented in BSON as a 64-bit integer.</p>
<p>If the value won't fit in a 64-bit integer, an error will be thrown.</p>
<p>On a Perl without 64-bit integer support, the value must be a Math::BigInt object.</p> <h2>ATTRIBUTES</h2> <h3>value</h3>
<p>A numeric scalar. It will be coerced to an integer. The default is 0.</p> <h2>METHODS</h2> <h3>TO_JSON</h3>
<p>On a 64-bit perl, returns the value as an integer. On a 32-bit Perl, it will be returned as a Math::BigInt object, which will fail to serialize unless a &quot;TO_JSON&quot; method is defined for that or in package &quot;universal&quot;.</p>
<p>If the &quot;BSON_EXTJSON&quot; environment variable is true and the &quot;BSON_EXTJSON_RELAXED&quot; environment variable is false, returns a hashref compatible with MongoDB's extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; format, which represents it as a document as follows:</p>

<pre>    {&quot;$numberLong&quot; : &quot;223372036854775807&quot;}
</pre> <h2>OVERLOADING</h2>
<p>The numification operator, &quot;0+&quot; is overloaded to return the &quot;value&quot;, the full &quot;minimal set&quot; of overloaded operations is provided (per overload documentation) and fallback overloading is enabled.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

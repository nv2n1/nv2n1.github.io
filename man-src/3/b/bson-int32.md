---
title: "BSON::Int32(3)"
name: "bson-int32"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-int32/"
description: "BSON::Int32 – BSON type wrapper for Int32"
---

<p>BSON::Int32 – BSON type wrapper for Int32</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    bson_int32( $number );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON type wrapper for a numeric value that would be represented in BSON as a 32-bit integer.</p>
<p>If the value won't fit in a 32-bit integer, an error will be thrown.</p> <h2>ATTRIBUTES</h2> <h3>value</h3>
<p>A numeric scalar. It will be coerced to an integer. The default is 0.</p> <h2>METHODS</h2> <h3>TO_JSON</h3>
<p>Returns the value as an integer.</p>
<p>If the &quot;BSON_EXTJSON&quot; environment variable is true and the &quot;BSON_EXTJSON_RELAXED&quot; environment variable is false, returns a hashref compatible with MongoDB's extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; format, which represents it as a document as follows:</p>

<pre>    {&quot;$numberInt&quot; : &quot;42&quot;}
</pre> <h2>OVERLOADING</h2>
<p>The numification operator, &quot;0+&quot; is overloaded to return the &quot;value&quot;, the full &quot;minimal set&quot; of overloaded operations is provided (per overload documentation) and fallback overloading is enabled.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

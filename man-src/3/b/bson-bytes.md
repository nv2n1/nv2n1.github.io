---
title: "BSON::Bytes(3)"
name: "bson-bytes"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-bytes/"
description: "BSON::Bytes – BSON type wrapper for binary byte strings"
---

<p>BSON::Bytes – BSON type wrapper for binary byte strings</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    $bytes = bson_bytes( $bytestring );
    $bytes = bson_bytes( $bytestring, $subtype );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON type wrapper for binary data represented as a string of bytes.</p> <h2>ATTRIBUTES</h2> <h3>data</h3>
<p>A scalar, interpreted as bytes. (I.e. &quot;character&quot; data should be encoded to bytes.) It defaults to the empty string.</p> <h3>subtype</h3>
<p>A numeric BSON subtype between 0 and 255. This defaults to 0 and generally should not be modified. Subtypes 128 to 255 are &quot;user-defined&quot;.</p> <h2>METHODS</h2> <h3>TO_JSON</h3>
<p>Returns Base64 encoded string equivalent to the data attribute.</p>
<p>If the &quot;BSON_EXTJSON&quot; option is true, it will instead be compatible with MongoDB's extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; format, which represents it as a document as follows:</p>

<pre>    {&quot;$binary&quot; : { &quot;base64&quot;: &quot;&lt;base64 data&gt;&quot;, &quot;subType&quot; : &quot;&lt;type&gt;&quot;} }
</pre> <h2>OVERLOADING</h2>
<p>The stringification operator (&quot;&quot;) is overloaded to return the binary data and fallback overloading is enabled.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

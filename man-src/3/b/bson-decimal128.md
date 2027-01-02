---
title: "BSON::Decimal128(3)"
name: "bson-decimal128"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-decimal128/"
description: "BSON::Decimal128 – BSON type wrapper for Decimal128"
---

<p>BSON::Decimal128 – BSON type wrapper for Decimal128</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    # string representation
    $decimal = bson_decimal128( "1.23456789E+1000" );
    # binary representation in BID format
    $decimal = BSON::Decimal128-&gt;new( bytes =&gt; $bid )</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON type wrapper for Decimal128 values.</p>
<p>It may be initialized with either a numeric value in string form, or with a binary Decimal128 representation (16 bytes), but not both.</p>
<p>Initialization from a string will throw an error if the string cannot be parsed as a Decimal128 or if the resulting number would not fit into 128 bits. If required, clamping or exact rounding will be applied to try to fit the value into 128 bits.</p> <h2>ATTRIBUTES</h2> <h3>value</h3>
<p>The Decimal128 value represented as string. If not provided, it will be generated from the &quot;bytes&quot; attribute on demand.</p> <h3>bytes</h3>
<p>The Decimal128 value represented in Binary Integer Decimal &lt;https://en.wikipedia.org/wiki/Binary_Integer_Decimal&gt; (BID) format. If not provided, it will be generated from the &quot;value&quot; attribute on demand.</p> <h2>METHODS</h2> <h3>TO_JSON</h3>
<p>Returns the value as a string.</p>
<p>If the &quot;BSON_EXTJSON&quot; option is true, it will instead be compatible with MongoDB's extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; format, which represents it as a document as follows:</p>

<pre>    {&quot;$numberDecimal&quot; : &quot;2.23372036854775807E+57&quot;}
</pre> <h2>OVERLOADING</h2>
<p>The stringification operator (&quot;&quot;) is overloaded to return a (normalized) string representation. Fallback overloading is enabled.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

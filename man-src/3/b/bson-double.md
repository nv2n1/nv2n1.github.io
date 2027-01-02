---
title: "BSON::Double(3)"
name: "bson-double"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-double/"
description: "BSON::Double – BSON type wrapper for Double"
---

<p>BSON::Double – BSON type wrapper for Double</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    my $bytes = bson_double( $number );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON type wrapper for a numeric value that would be represented in BSON as a double.</p> <h2>ATTRIBUTES</h2> <h3>value</h3>
<p>A numeric scalar (or the special strings &quot;Inf&quot;, &quot;-Inf&quot; or &quot;NaN&quot;). This will be coerced to Perl's numeric type. The default is 0.0.</p> <h2>METHODS</h2> <h3>TO_JSON</h3>
<p>Returns a double.</p>
<p>If the &quot;BSON_EXTJSON&quot; environment variable is true and the &quot;BSON_EXTJSON_RELAXED&quot; environment variable is false, returns a hashref compatible with MongoDB's extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; format, which represents it as a document as follows:</p>

<pre>    {&quot;$numberDouble&quot; : &quot;42.0&quot;}
</pre>
<p>If &quot;BSON_EXTJSON&quot; is false and the value is 'Inf', '-Inf' or 'NaN' (which are illegal in regular JSON), then an exception is thrown.</p> <h2>INFINITY AND NAN</h2>
<p>Some Perls may not support converting &quot;Inf&quot; or &quot;NaN&quot; strings to their double equivalent. They are available as functions from the POSIX module, but as a lighter alternative to POSIX, the following functions are available:</p>
<ul> <li><b>BSON::Double::pInf()</b> – positive infinity</li> <li><b>BSON::Double::nInf()</b> – negative infinity</li> <li><b>BSON::Double::NaN()</b> – not-a-number</li>
</ul> <h2>OVERLOADING</h2>
<p>The numification operator, &quot;0+&quot; is overloaded to return the &quot;value&quot;, the full &quot;minimal set&quot; of overloaded operations is provided (per overload documentation) and fallback overloading is enabled.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

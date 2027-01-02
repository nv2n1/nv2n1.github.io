---
title: "BSON::Timestamp(3)"
name: "bson-timestamp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-timestamp/"
description: "BSON::Timestamp – BSON type wrapper for timestamps"
---

<p>BSON::Timestamp – BSON type wrapper for timestamps</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    bson_timestamp( $seconds );
    bson_timestamp( $seconds, $increment );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON type wrapper for a BSON timestamp value.</p>
<p>Generally, it should not be used by end-users, but is provided for backwards compatibility.</p> <h2>ATTRIBUTES</h2> <h3>seconds</h3>
<p>A value representing seconds since the Unix epoch. The default is current value of time().</p> <h3>increment</h3>
<p>A numeric value to disambiguate timestamps in the same second. The default is 0.</p> <h2>METHODS</h2> <h3>TO_JSON</h3>
<p>If the &quot;BSON_EXTJSON&quot; option is true, returns a hashref compatible with MongoDB's extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; format, which represents it as a document as follows:</p>

<pre>    {&quot;$timestamp&quot; : { &quot;t&quot;:&lt;seconds&gt;, &quot;i&quot;:&lt;increment&gt; }}
</pre>
<p>If the &quot;BSON_EXTJSON&quot; option is false, an error is thrown, as this value can't otherwise be represented in JSON.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

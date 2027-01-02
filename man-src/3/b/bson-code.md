---
title: "BSON::Code(3)"
name: "bson-code"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-code/"
description: "BSON::Code – BSON type wrapper for Javascript code"
---

<p>BSON::Code – BSON type wrapper for Javascript code</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    $code = bson_code( $javascript );
    $code = bson_code( $javascript, $scope );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON type wrapper for the &quot;Javascript code&quot; type and the &quot;Javascript with Scope&quot; BSON types.</p> <h2>ATTRIBUTES</h2> <h3>code</h3>
<p>A string containing Javascript code. Defaults to the empty string.</p> <h3>scope</h3>
<p>An optional hash reference containing variables in the scope of &quot;code&quot;. Defaults to &quot;undef&quot;.</p> <h2>METHODS</h2> <h3>length</h3>
<p>Returns the length of the &quot;code&quot; attribute.</p> <h3>TO_JSON</h3>
<p>If the &quot;BSON_EXTJSON&quot; option is true, returns a hashref compatible with MongoDB's extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; format, which represents it as a document as follows:</p>

<pre>    {&quot;$code&quot; : &quot;&lt;code&gt;&quot;}
    {&quot;$code&quot; : &quot;&lt;code&gt;&quot;, &quot;$scope&quot; : { ... } }
</pre>
<p>If the &quot;BSON_EXTJSON&quot; option is false, an error is thrown, as this value can't otherwise be represented in JSON.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

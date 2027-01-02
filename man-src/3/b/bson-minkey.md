---
title: "BSON::MinKey(3)"
name: "bson-minkey"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-minkey/"
description: "BSON::MinKey – BSON type wrapper for MinKey"
---

<p>BSON::MinKey – BSON type wrapper for MinKey</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    bson_minkey();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON type wrapper for the special BSON &quot;MinKey&quot; type. The object returned is a singleton.</p> <h2>METHODS</h2> <h3>TO_JSON</h3>
<p>If the &quot;BSON_EXTJSON&quot; option is true, returns a hashref compatible with MongoDB's extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; format, which represents it as a document as follows:</p>

<pre>    {&quot;$minKey&quot; : 1}
</pre>
<p>If the &quot;BSON_EXTJSON&quot; option is false, an error is thrown, as this value can't otherwise be represented in JSON.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

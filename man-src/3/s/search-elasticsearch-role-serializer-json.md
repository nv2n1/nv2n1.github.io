---
title: "Search::Elasticsearch::Role::Serializer::JSON(3)"
name: "search-elasticsearch-role-serializer-json"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-role-serializer-json/"
description: "Search::Elasticsearch::Role::Serializer::JSON – A Serializer role for JSON modules"
---

<p>Search::Elasticsearch::Role::Serializer::JSON – A Serializer role for JSON modules</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>This role encodes Perl data structures into JSON strings, and decodes JSON strings into Perl data structures.</p> <h2>METHODS</h2> <h3>encode()</h3>
<pre>    $bytes = $serializer-&gt;encode($ref);
    $bytes = $serializer-&gt;encode($str);
</pre>
<p>The &quot;<b>encode()</b>&quot; method converts array and hash refs into their JSON equivalents. If a string is passed in, it is returned as the UTF8 encoded version of itself. The empty string and &quot;undef&quot; are returned as is.</p> <h3>encode_pretty()</h3>
<pre>    $bytes = $serializer-&gt;encode_pretty($ref);
    $bytes = $serializer-&gt;encode_pretty($str);
</pre>
<p>Works exactly as &quot;<b>encode()</b>&quot; but the JSON output is pretty-printed.</p> <h3>encode_bulk()</h3>
<pre>    $bytes = $serializer-&gt;encode_bulk([\%hash,\%hash,...]);
    $bytes = $serializer-&gt;encode_bulk([$str,$str,...]);
</pre>
<p>The &quot;<b>encode_bulk()</b>&quot; method expects an array ref of hashes or strings. Each hash or string is processed by &quot;<b>encode()</b>&quot; then joined together by newline characters, with a final newline character appended to the end. This is the special JSON format used for bulk requests.</p> <h3>decode()</h3>
<pre>    $var = $serializer-&gt;decode($json_bytes);
    $str = $serializer-&gt;decode($bytes);
</pre>
<p>If the passed in value looks like JSON (ie starts with a &quot;{&quot; or &quot;[&quot; character), then it is decoded from JSON, otherwise it is returned as the UTF8 decoded version of itself. The empty string and &quot;undef&quot; are returned as is.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

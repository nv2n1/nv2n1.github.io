---
title: "Search::Elasticsearch::Serializer::JSON::Cpanel(3)"
name: "search-elasticsearch-serializer-json-cpanel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-serializer-json-cpanel/"
description: "Search::Elasticsearch::Serializer::JSON::Cpanel – A JSON Serializer using Cpanel::JSON::XS"
---

<p>Search::Elasticsearch::Serializer::JSON::Cpanel – A JSON Serializer using Cpanel::JSON::XS</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    $e = Search::Elasticsearch(
        serializer =&gt; 'JSON::Cpanel'
    );</code></pre><h2>DESCRIPTION</h2>
<p>While the default serializer, Search::Elasticsearch::Serializer::JSON, tries to choose the appropriate JSON backend, this module allows you to choose the Cpanel::JSON::XS backend specifically.</p>
<p>This class does Search::Elasticsearch::Role::Serializer::JSON.</p> <h2>SEE ALSO</h2>
<ul> <li>Search::Elasticsearch::Serializer::JSON</li> <li>Search::Elasticsearch::Serializer::JSON::XS</li> <li>Search::Elasticsearch::Serializer::JSON::PP</li>
</ul> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

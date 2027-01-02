---
title: "Search::Elasticsearch::Serializer::JSON(3)"
name: "search-elasticsearch-serializer-json"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-serializer-json/"
description: "Search::Elasticsearch::Serializer::JSON – The default JSON Serializer, using JSON::MaybeXS"
---

<p>Search::Elasticsearch::Serializer::JSON – The default JSON Serializer, using JSON::MaybeXS</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    $e = Search::Elasticsearch(
        # serializer =&gt; 'JSON'
    );</code></pre><h2>DESCRIPTION</h2>
<p>This default Serializer class chooses between:</p>
<ul> <li>Cpanel::JSON::XS</li> <li>JSON::XS</li> <li>JSON::PP</li>
</ul>
<p>First it checks if either Cpanel::JSON::XS or JSON::XS is already loaded and, if so, uses the appropriate backend. Otherwise it tries to load Cpanel::JSON::XS, then JSON::XS and finally JSON::PP.</p>
<p>If you would prefer to specify a particular JSON backend, then you can do so by using one of these modules:</p>
<ul> <li>Search::Elasticsearch::Serializer::JSON::Cpanel</li> <li>Search::Elasticsearch::Serializer::JSON::XS</li> <li>Search::Elasticsearch::Serializer::JSON::PP</li>
</ul>
<p>See their documentation for details.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

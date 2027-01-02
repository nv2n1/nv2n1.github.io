---
title: "Search::Elasticsearch::Client::2_0(3)"
name: "search-elasticsearch-client-2_0"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-2_0/"
description: "Search::Elasticsearch::Client::2_0 – Thin client with full support for Elasticsearch 2.x APIs"
---

<p>Search::Elasticsearch::Client::2_0 – Thin client with full support for Elasticsearch 2.x APIs</p> <h2>VERSION</h2>
<p>version 6.81</p> <h2>DESCRIPTION</h2>
<p>The Search::Elasticsearch::Client::2_0 package provides a client compatible with Elasticsearch 2.x. It should be used in conjunction with Search::Elasticsearch as follows:</p>

<pre>    $e = Search::Elasticsearch-&gt;new(
        client =&gt; &quot;2_0::Direct&quot;
    );
</pre>
<p>See Search::Elasticsearch::Client::2_0::Direct for documentation about how to use the client itself.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

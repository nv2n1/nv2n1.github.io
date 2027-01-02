---
title: "Search::Elasticsearch::Client::8_0(3)"
name: "search-elasticsearch-client-8_0"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0/"
description: "Search::Elasticsearch::Client::8_0 – Thin client with full support for Elasticsearch 8.x APIs"
---

<p>Search::Elasticsearch::Client::8_0 – Thin client with full support for Elasticsearch 8.x APIs</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>The Search::Elasticsearch::Client::8_0 package provides a client compatible with Elasticsearch 8.x. It should be used in conjunction with Search::Elasticsearch as follows:</p>

<pre>    $e = Search::Elasticsearch-&gt;new(
        client =&gt; &quot;8_0::Direct&quot;
    );
</pre>
<p>See Search::Elasticsearch::Client::8_0::Direct for documentation about how to use the client itself.</p> <h2>PREVIOUS VERSIONS OF ELASTICSEARCH</h2>
<p>This version of the client supports the Elasticsearch 8.0 branch, which is not backwards compatible with earlier branches.</p>
<p>If you need to talk to a version of Elasticsearch before 8.0.0, please install one of the following packages:</p>
<ul> <li>Search::Elasticsearch::Client::7_0</li> <li>Search::Elasticsearch::Client::6_0</li> <li>Search::Elasticsearch::Client::5_0</li> <li>Search::Elasticsearch::Client::2_0</li> <li>Search::Elasticsearch::Client::1_0</li> <li>Search::Elasticsearch::Client::0_90</li>
</ul> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

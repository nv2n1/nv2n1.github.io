---
title: "Search::Elasticsearch::Client::8_0::Direct::Enrich(3)"
name: "search-elasticsearch-client-8_0-direct-enrich"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-enrich/"
description: "Search::Elasticsearch::Client::8_0::Direct::Enrich – Enrich feature of Search::Elasticsearch 8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Enrich – Enrich feature of Search::Elasticsearch 8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h3>DESCRIPTION</h3>
<p>The full documentation for Enrich feature is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/enrich-apis.html&gt;</p> <h2>FOLLOW METHODS</h2> <h3>follow()</h3>
<pre>    my $response = $es-&gt;enrich-&gt;get_policy(
        'name' =&gt; $name
    );
</pre> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

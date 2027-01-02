---
title: "Search::Elasticsearch::Client::8_0::Direct::Graph(3)"
name: "search-elasticsearch-client-8_0-direct-graph"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-graph/"
description: "Search::Elasticsearch::Client::8_0::Direct::Graph – Plugin providing Graph API for Search::Elasticsearch 8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Graph – Plugin providing Graph API for Search::Elasticsearch 8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = $es-&gt;graph-&gt;explore(...);</code></pre><h3>DESCRIPTION</h3><p>This class extends the Search::Elasticsearch client with a "graph" namespace, to support the API for the Graph &lt;https://www.elastic.co/guide/en/x-pack/current/xpack-graph.html&gt; plugin for Elasticsearch.</p><h2>METHODS</h2>
<p>The full documentation for the Graph plugin is available here: &lt;https://www.elastic.co/guide/en/graph/current/index.html&gt;</p> <h3>explore()</h3>
<pre>    $response = $es-&gt;graph-&gt;explore(
        index =&gt; $index | \@indices,        # optional
        type  =&gt; $type  | \@types,          # optional
        body  =&gt; {...}
    )
</pre>
<p>The explore() method allows you to discover vertices and connections which relate to your query.</p>
<p>See the explore docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/graph-explore-api.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;routing&quot;, <br/> &quot;timeout&quot;</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

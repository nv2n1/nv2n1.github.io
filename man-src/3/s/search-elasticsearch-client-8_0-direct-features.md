---
title: "Search::Elasticsearch::Client::8_0::Direct::Features(3)"
name: "search-elasticsearch-client-8_0-direct-features"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-features/"
description: "Search::Elasticsearch::Client::8_0::Direct::Features – Features API for Search::Elasticsearch 8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Features – Features API for Search::Elasticsearch 8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = $es-&gt;features-&gt;get_features(...);</code></pre><h3>DESCRIPTION</h3><p>This class extends the Search::Elasticsearch client with a "features" namespace, to support the API for the Features &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/features-apis.html&gt; plugin for Elasticsearch.</p><h2>METHODS</h2>
<p>The full documentation for the Features plugin is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/features-apis.html&gt;</p> <h3>explore()</h3>
<pre>    $response = $es-&gt;features-&gt;get_features();
</pre>
<p>The get_features() method Gets a list of features which can be included in snapshots using the feature_states field when creating a snapshot.</p>
<p>See the get_features &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/get-features-api.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

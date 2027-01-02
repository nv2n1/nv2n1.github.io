---
title: "Search::Elasticsearch::Client::8_0::Direct::Migration(3)"
name: "search-elasticsearch-client-8_0-direct-migration"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-migration/"
description: "Search::Elasticsearch::Client::8_0::Direct::Migration – Plugin providing Migration API for Search::Elasticsearch 8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Migration – Plugin providing Migration API for Search::Elasticsearch 8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = $es-&gt;migration-&gt;deprecations();</code></pre><h3>DESCRIPTION</h3><p>This class extends the Search::Elasticsearch client with a "migration" namespace, to support the API Migration APIs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/migration-api.html&gt;.</p><h2>METHODS</h2>
<p>The full documentation for the Migration APIs is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/migration-api.html&gt;</p> <h3>deprecations()</h3>
<pre>    $response = $es-&gt;migration-&gt;deprecations(
        index =&gt; $index      # optional
    )
</pre>
<p>The deprecations() API is to be used to retrieve information about different cluster, node, and index level settings that use deprecated features that will be removed or changed in the next major version.</p>
<p>See the deprecations docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/migration-api-deprecation.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>get_assistance()</h3>
<pre>    $response = $es-&gt;migration-&gt;get_assistance(
        index =&gt; $index | \@indices      # optional
    )
</pre>
<p>The get_assistance() API analyzes existing indices in the cluster and returns the information about indices that require some changes before the cluster can be upgraded to the next major version.</p>
<p>See the get_assistance docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/migration-api-assistance.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;</p> <h3>upgrade()</h3>
<pre>    $response = $es-&gt;migration-&gt;upgrade(
        index =&gt; $index       # required
    )
</pre>
<p>The upgrade() API performs the upgrade of internal indices to make them compatible with the next major version.</p>
<p>See the <b>upgrade()</b> docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/migration-api-upgrade.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;wait_for_completion&quot;</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

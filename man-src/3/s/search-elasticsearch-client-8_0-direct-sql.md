---
title: "Search::Elasticsearch::Client::8_0::Direct::SQL(3)"
name: "search-elasticsearch-client-8_0-direct-sql"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-sql/"
description: "Search::Elasticsearch::Client::8_0::Direct::SQL – Plugin providing SQL for Search::Elasticsearch 8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::SQL – Plugin providing SQL for Search::Elasticsearch 8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = $es-&gt;sql-&gt;query( body =&gt; {...} )</code></pre><h3>DESCRIPTION</h3><p>This class extends the Search::Elasticsearch client with an "sql" namespace, to support the SQL APIs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/sql-rest.html&gt;.</p><p>The full documentation for the SQL feature is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/xpack-sql.html&gt;</p><h2>GENERAL METHODS</h2> <h3>query()</h3>
<pre>    $response = $es-&gt;sql-&gt;query(
        body    =&gt; {...} # required
    )
</pre>
<p>The query() method executes an SQL query and returns the results.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;format&quot;, <br/> &quot;human&quot;</p>
<p>See the query docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/sql-rest.html&gt; for more information.</p> <h3>translate()</h3>
<pre>    $response = $es-&gt;sql-&gt;translate(
        body    =&gt; {...} # required
    )
</pre>
<p>The translate() method takes an SQL query and returns the query DSL which would be executed.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the translate docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/sql-translate.html&gt; for more information.</p> <h3>clear_cursor()</h3>
<pre>    $response = $es-&gt;sql-&gt;clear_cursor(
        body    =&gt; {...} # required
    )
</pre>
<p>The clear_cursor() method cleans up an ongoing scroll request.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the query docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/sql-rest.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

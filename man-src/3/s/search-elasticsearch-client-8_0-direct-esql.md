---
title: "Search::Elasticsearch::Client::8_0::Direct::Esql(3)"
name: "search-elasticsearch-client-8_0-direct-esql"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-esql/"
description: "Search::Elasticsearch::Client::8_0::Direct::Esql – The Elasticsearch Query Language (ES|QL) provides a"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Esql – The Elasticsearch Query Language (ES|QL) provides a</p> <h2>VERSION</h2>
<p>version 8.12</p> <h3>DESCRIPTION</h3>
<p>The full documentation for ES|QL feature is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/master/esql-apis.html&gt;</p> <h2>FOLLOW METHODS</h2> <h3>follow()</h3>
<pre>    my $response = $es-&gt;esql-&gt;query(
        'body'  =&gt; {
            'query' =&gt; 'FROM sample_data'
        }
    );
</pre>
<p>An introduction to Elasticsearch Query Language is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/esql.html&gt;</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

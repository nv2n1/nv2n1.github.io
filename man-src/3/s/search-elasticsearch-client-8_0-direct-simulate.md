---
title: "Search::Elasticsearch::Client::8_0::Direct::Simulate(3)"
name: "search-elasticsearch-client-8_0-direct-simulate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-simulate/"
description: "Search::Elasticsearch::Client::8_0::Direct::Simulate – Executes ingest pipelines against a set of provided"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Simulate – Executes ingest pipelines against a set of provided</p> <h2>VERSION</h2>
<p>version 8.12</p> <h3>DESCRIPTION</h3>
<p>The full documentation for Simulate ingest API is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/master/simulate-ingest-api.html&gt;</p> <h2>FOLLOW METHODS</h2> <h3>follow()</h3>
<pre>    my $response = $es-&gt;simulate-&gt;ingest(
        'index' =&gt; 'test',
        'body'  =&gt; {
            'docs' =&gt; [
                {
                    '_id' =&gt; '123',
                    '_source' =&gt; {
                        'foo': 'bar'
                    }
                },
                {
                    '_id' =&gt; '456',
                    '_source' =&gt; {
                        'foo': 'baz'
                    }
                },
            ]
        }
    );
</pre> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

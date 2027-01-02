---
title: "Search::Elasticsearch::Client::8_0::Direct::Synonyms(3)"
name: "search-elasticsearch-client-8_0-direct-synonyms"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-synonyms/"
description: "Search::Elasticsearch::Client::8_0::Direct::Synonyms – The synonyms management API provides a convenient way"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Synonyms – The synonyms management API provides a convenient way</p> <h2>VERSION</h2>
<p>version 8.12</p> <h3>DESCRIPTION</h3>
<p>The full documentation for Synonyms API is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/synonyms-apis.html&gt;</p> <h2>FOLLOW METHODS</h2> <h3>follow()</h3>
<pre>    my $response = $es-&gt;synonyms-&gt;put_synonym(
        'id' =&gt; 'my-synonyms-set',
        'body'  =&gt; {
            synonyms_set' =&gt; [
                {
                    'id' =&gt; 'test-1',
                    'synonyms' =&gt; 'hello, hi'
                },
                {
                    'synonyms' =&gt; 'bye, goodbye'
                },
                {
                    'id' =&gt; 'test-2',
                    'synonyms' =&gt; 'test =&gt; check'
                },
            ]
        }
    );
</pre>
<p>An introduction to synonyms in Elasticsearch is available here: &lt;https://www.elastic.co/blog/update-synonyms-elasticsearch-introducing-synonyms-api&gt;</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

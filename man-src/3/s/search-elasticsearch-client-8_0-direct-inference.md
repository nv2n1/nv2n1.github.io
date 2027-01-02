---
title: "Search::Elasticsearch::Client::8_0::Direct::Inference(3)"
name: "search-elasticsearch-client-8_0-direct-inference"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-inference/"
description: "Search::Elasticsearch::Client::8_0::Direct::Inference – The inference APIs enable you to use certain services,"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Inference – The inference APIs enable you to use certain services,</p> <h2>VERSION</h2>
<p>version 8.12</p> <h3>DESCRIPTION</h3>
<p>The full documentation for Inference is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/inference-apis.html&gt;</p> <h2>FOLLOW METHODS</h2> <h3>follow()</h3>
<pre>    my $response = $es-&gt;inference-&gt;put_model(
        'task_type' =&gt; 'sparse_embedding',
        'model_id' =&gt; 'my-elser-model',
        'body'  =&gt; {
            'service' =&gt; 'elser',
            'service_settings' =&gt; {
                'num_allocations' =&gt; 1,
                'num_threads' =&gt; 1
            },
            'task_settings' =&gt; {}
        }
    );
</pre> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

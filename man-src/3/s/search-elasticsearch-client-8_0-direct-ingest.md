---
title: "Search::Elasticsearch::Client::8_0::Direct::Ingest(3)"
name: "search-elasticsearch-client-8_0-direct-ingest"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-ingest/"
description: "Search::Elasticsearch::Client::8_0::Direct::Ingest – A client for accessing the Ingest API"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Ingest – A client for accessing the Ingest API</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>This module provides methods to access the Ingest API, such as creating, getting, deleting and simulating ingest pipelines.</p>
<p>It does Search::Elasticsearch::Role::Client::Direct.</p> <h2>METHODS</h2> <h3>put_pipeline()</h3>
<pre>    $response = $e-&gt;ingest-&gt;put_pipeline(
        id   =&gt; $id,                # required
        body =&gt; { pipeline defn }   # required
    );
</pre>
<p>The put_pipeline() method creates or updates a pipeline with the specified ID.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the put pipeline docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/put-pipeline-api.html&gt; for more information.</p> <h3>get_pipeline()</h3>
<pre>    $response = $e-&gt;ingest-&gt;get_pipeline(
        id   =&gt; \@id,               # optional
    );
</pre>
<p>The get_pipeline() method returns pipelines with the specified IDs (or all pipelines).</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the get pipeline docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/get-pipeline-api.html&gt; for more information.</p> <h3>delete_pipeline()</h3>
<pre>    $response = $e-&gt;ingest-&gt;delete_pipeline(
        id   =&gt; $id,                # required
    );
</pre>
<p>The delete_pipeline() method deletes the pipeline with the specified ID.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the delete pipeline docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/delete-pipeline-api.html&gt; for more information.</p> <h3>simulate()</h3>
<pre>    $response = $e-&gt;ingest-&gt;put_pipeline(
        id   =&gt; $id,                # optional
        body =&gt; { simulate args }   # required
    );
</pre>
<p>The simulate() method executes the pipeline specified by ID or inline in the body against the docs provided in the body and provides debugging output of the execution process.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;verbose&quot;</p>
<p>See the simulate pipeline docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/simulate-pipeline-api.html&gt; for more information.</p> <h3>simulate()</h3>
<pre>    $response = $e-&gt;ingest-&gt;put_pipeline(
        id   =&gt; $id,                # optional
        body =&gt; { simulate args }   # required
    );
</pre>
<p>The simulate() method executes the pipeline specified by ID or inline in the body against the docs provided in the body and provides debugging output of the execution process.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;verbose&quot;</p>
<p>See the simulate pipeline docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/simulate-pipeline-api.html&gt; for more information.</p> <h3>&quot;processor_grok&quot;</h3>
<pre>    $response = $e-&gt;inges-&gt;processor_grok()
</pre>
<p>Retrieves the configured patterns associated with the Grok processor.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the grok processor docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/grok-processor.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

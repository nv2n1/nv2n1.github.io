---
title: "Search::Elasticsearch::Client::8_0::Direct::Rollup(3)"
name: "search-elasticsearch-client-8_0-direct-rollup"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-rollup/"
description: "Search::Elasticsearch::Client::8_0::Direct::Rollup – Plugin providing Rollups for Search::Elasticsearch 8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Rollup – Plugin providing Rollups for Search::Elasticsearch 8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = $es-&gt;rollup-&gt;search( body =&gt; {...} )</code></pre><h3>DESCRIPTION</h3><p>This class extends the Search::Elasticsearch client with a "rollup" namespace, to support the Rollup APIs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/rollup-apis.html&gt;.</p><p>The full documentation for the Rollups feature is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/xpack-rollup.html&gt;</p><h2>GENERAL METHODS</h2> <h3>search()</h3>
<pre>    $response = $es-&gt;rollup-&gt;search(
        index   =&gt; $index | \@indices,      # optional
        body    =&gt; {...}                    # optional
    )
</pre>
<p>The search() method executes a normal search but can join the results from ordinary indices with those from rolled up indices.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;, <br/> &quot;typed_keys&quot;</p>
<p>See the rollup search docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/rollup-search.html&gt; for more information.</p> <h2>JOB METHODS</h2> <h3>put_job()</h3>
<pre>    $response = $es-&gt;rollup-&gt;put_job(
        id      =&gt; $id,                     # required
        body    =&gt; {...}                    # optional
    )
</pre>
<p>The put_job() method creates a rollup job which will rollup matching indices to a rolled up index in the background.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the rollup create job docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/rollup-put-job.html&gt; for more information.</p> <h3>delete_job()</h3>
<pre>    $response = $es-&gt;rollup-&gt;delete_job(
        id      =&gt; $id,                     # required
    )
</pre>
<p>The delete_job() method deletes a rollup job by ID.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the rollup delete job docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/rollup-delete-job.html&gt; for more information.</p> <h3>get_jobs()</h3>
<pre>    $response = $es-&gt;rollup-&gt;get_jobs(
        id      =&gt; $id,     # optional
    )
</pre>
<p>The get_job() method retrieves a rollup job by ID, or all jobs if not specified.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the rollup get jobs docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/rollup-get-job.html&gt; for more information.</p> <h3>start_job()</h3>
<pre>    $response = $es-&gt;rollup-&gt;start_job(
        id      =&gt; $id,     # required
    )
</pre>
<p>The start_job() method starts the specified rollup job.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the rollup start job docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/rollup-start-job.html&gt; for more information.</p> <h3>stop_job()</h3>
<pre>    $response = $es-&gt;rollup-&gt;stop_job(
        id      =&gt; $id,     # required
    )
</pre>
<p>The stop_job() method stops the specified rollup job.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the rollup stop job docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/rollup-stop-job.html&gt; for more information.</p> <h2>DATA METHODS</h2> <h3>get_rollup_caps()</h3>
<pre>    $response = $es-&gt;rollup-&gt;get_rollup_caps(
        id =&gt; $index    # optional
    )
</pre>
<p>The get_rollup_caps() method returns the capabilities of any rollup jobs that have been configured for a specific index or index pattern.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the get rollup caps docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/rollup-get-rollup-caps.html&gt; for more information.</p> <h3>get_rollup_index_caps()</h3>
<pre>    $response = $es-&gt;rollup-&gt;get_rollup_index_caps(
        id =&gt; $index    # optional
    )
</pre>
<p>The get_rollup_index_caps() method returns the rollup capabilities of all jobs inside of a rollup index.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the get rollup index caps docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/rollup-get-rollup-index-caps.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

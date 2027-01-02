---
title: "Search::Elasticsearch::Client::8_0::Direct::ILM(3)"
name: "search-elasticsearch-client-8_0-direct-ilm"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-ilm/"
description: "Search::Elasticsearch::Client::8_0::Direct::ILM – Plugin providing index lifecycle management APIs for Search::Elasticsearch 8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::ILM – Plugin providing index lifecycle management APIs for Search::Elasticsearch 8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h3>DESCRIPTION</h3>
<p>This module provides methods to use the index lifecycle management feature.</p>
<p>The full documentation for ILM is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/index-lifecycle-management.html&gt;</p> <h2>POLICY METHODS</h2> <h3>put_lifecycle()</h3>
<pre>    $response = $es-&gt;ilm-&gt;put_lifecycle(
        policy  =&gt; $policy  # required
        body    =&gt; {...}    # required
    )
</pre>
<p>The put_lifecycle() method creates or updates a lifecycle policy.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the ILM put_lifecycle docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ilm-put-lifecycle.html&gt; for more information.</p> <h3>put_lifecycle()</h3>
<pre>    $response = $es-&gt;ilm-&gt;put_lifecycle(
        policy  =&gt; $policy  # required
        body    =&gt; {...}    # required
    )
</pre>
<p>The put_lifecycle() method creates or updates a lifecycle policy.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the ILM put_lifecycle docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ilm-put-lifecycle.html&gt; for more information.</p> <h3>get_lifecycle()</h3>
<pre>    $response = $es-&gt;ilm-&gt;get_lifecycle(
        policy  =&gt; $policy  # required
    )
</pre>
<p>The get_lifecycle() method retrieves the specified policy</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the ILM get_lifecycle docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ilm-get-lifecycle.html&gt; for more information.</p> <h3>delete_lifecycle()</h3>
<pre>    $response = $es-&gt;ilm-&gt;delete_lifecycle(
        policy  =&gt; $policy  # required
    )
</pre>
<p>The delete_lifecycle() method deletes the specified policy</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the ILM delete_lifecycle docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ilm-remove-lifecycle.html&gt; for more information.</p> <h2>INDEX MANAGEMENT METHODS</h2> <h3>move_to_step()</h3>
<pre>    $response = $es-&gt;ilm-&gt;move_to_step(
        index  =&gt; $index,       # required
        body   =&gt; {...}         # required
    )
</pre>
<p>The move_to_step() method triggers execution of a specific step in the lifecycle policy.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the ILM move_to_step docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ilm-move-to-step.html&gt; for more information.</p> <h3>retry()</h3>
<pre>    $response = $es-&gt;ilm-&gt;retry(
        index  =&gt; $index,       # required
    )
</pre>
<p>The retry() method retries executing the policy for an index that is in the ERROR step.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the ILM retry docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ilm-retry.html&gt; for more information.</p> <h3>remove_lifecycle()</h3>
<pre>    $response = $es-&gt;ilm-&gt;remove_lifecycle(
        index  =&gt; $index  # required
    )
</pre>
<p>The remove_lifecycle() method removes a lifecycle from the specified index.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the ILM remove_lifecycle docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ilm-remove-lifecycle.html&gt; for more information.</p> <h3>explain_lifecycle()</h3>
<pre>    $response = $es-&gt;ilm-&gt;explain_lifecycle(
        index  =&gt; $index  # required
    )
</pre>
<p>The explain_lifecycle() method returns information about the index’s current lifecycle state.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the ILM explain_lifecycle docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ilm-explain-lifecycle.html&gt; for more information.</p> <h2>OPERATION MANAGEMENT APIS</h2> <h3>status()</h3>
<pre>    $response = $es-&gt;ilm-&gt;status;
</pre>
<p>The status() method returns the current operating mode for ILM.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the ILM status docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ilm-get-status.html&gt; for more information.</p> <h3>start()</h3>
<pre>    $response = $es-&gt;ilm-&gt;start;
</pre>
<p>The start() method starts the index lifecycle management process.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the ILM start docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ilm-start.html&gt; for more information.</p> <h3>stop()</h3>
<pre>    $response = $es-&gt;ilm-&gt;stop;
</pre>
<p>The stop() method stops the index lifecycle management process.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the ILM stop docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ilm-stop.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

---
title: "Search::Elasticsearch::Client::8_0::Direct::License(3)"
name: "search-elasticsearch-client-8_0-direct-license"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-license/"
description: "Search::Elasticsearch::Client::8_0::Direct::License – Plugin providing License API for Search::Elasticsearch 8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::License – Plugin providing License API for Search::Elasticsearch 8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = $es-&gt;license-&gt;get();</code></pre><h3>DESCRIPTION</h3><p>This class extends the Search::Elasticsearch client with a "license" namespace, to support the API for the License plugin for Elasticsearch.</p><h2>METHODS</h2>
<p>The full documentation for the License plugin is available here: &lt;https://www.elastic.co/guide/en/x-pack/current/license-management.html&gt;</p> <h3>get()</h3>
<pre>    $response = $es-&gt;license-&gt;get()
</pre>
<p>The get() method returns the currently installed license.</p>
<p>See the license.get docs &lt;https://www.elastic.co/guide/en/x-pack/current/listing-licenses.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;</p> <h3>post()</h3>
<pre>    $response = $es-&gt;license-&gt;post(
        body     =&gt; {...}          # required
    );
</pre>
<p>The post() method adds or updates the license for the cluster. The &quot;body&quot; can be passed as JSON or as a string.</p>
<p>See the license.put docs &lt;https://www.elastic.co/guide/en/x-pack/current/installing-license.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;acknowledge&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>get_basic_status()</h3>
<pre>    $response = $es-&gt;license-&gt;get_basic_status()
</pre>
<p>This API enables you to check the status of your basic license.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the get-basic-status docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/get-basic-status.html&gt; for more.</p> <h3>post_start_basic()</h3>
<pre>    $response = $es-&gt;license-&gt;post_start_basic()
</pre>
<p>This API enables you to initiate an indefinite basic license, which gives access to all the basic features.</p>
<p>Query string parameters: <br/> &quot;acknowledge&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the post-start-basic docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/start-basic.html&gt; for more.</p> <h3>get_trial_status()</h3>
<pre>    $response = $es-&gt;license-&gt;get_trial_status()
</pre>
<p>This API enables you to check the status of your trial license.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the get-trial-status docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/get-trial-status.html&gt; for more.</p> <h3>post_start_trial()</h3>
<pre>    $response = $es-&gt;license-&gt;post_start_trial()
</pre>
<p>This API enables you to upgrade from a basic license to a 30-day trial license, which gives access to the platinum features.</p>
<p>Query string parameters: <br/> &quot;acknowledge&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the post-start-trial docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/start-trial.html&gt; for more.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

---
title: "Search::Elasticsearch::Client::8_0::Direct::Cluster(3)"
name: "search-elasticsearch-client-8_0-direct-cluster"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-cluster/"
description: "Search::Elasticsearch::Client::8_0::Direct::Cluster – A client for running cluster-level requests"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Cluster – A client for running cluster-level requests</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>This module provides methods to make cluster-level requests, such as getting and setting cluster-level settings, manually rerouting shards, and retrieving for monitoring purposes.</p>
<p>It does Search::Elasticsearch::Role::Client::Direct.</p> <h2>METHODS</h2> <h3>health()</h3>
<pre>    $response = $e-&gt;cluster-&gt;health(
        index   =&gt; 'index' | \@indices  # optional
    );
</pre>
<p>The health() method is used to retrieve information about the cluster health, returning &quot;red&quot;, &quot;yellow&quot; or &quot;green&quot; to indicate the state of the cluster, indices or shards.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;level&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;wait_for_active_shards&quot;, <br/> &quot;wait_for_events&quot;, <br/> &quot;wait_for_no_initializing_shards&quot;, <br/> &quot;wait_for_no_relocating_shards&quot;, <br/> &quot;wait_for_nodes&quot;, <br/> &quot;wait_for_status&quot;</p>
<p>See the cluster health docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cluster-health.html&gt; for more information.</p> <h3>stats()</h3>
<pre>    $response = $e-&gt;cluster-&gt;stats(
        node_id =&gt; 'node' | \@nodes     # optional
    );
</pre>
<p>Returns high-level cluster stats, optionally limited to the listed nodes.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;human&quot;, <br/> &quot;timeout&quot;</p>
<p>See the cluster stats docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cluster-stats.html&gt; for more information.</p> <h3>get_settings()</h3>
<pre>    $response = $e-&gt;cluster-&gt;get_settings()
</pre>
<p>The get_settings() method is used to retrieve cluster-wide settings that have been set with the &quot;<b>put_settings()</b>&quot; method.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;human&quot;, <br/> &quot;include_defaults&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the cluster settings docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cluster-update-settings.html&gt; for more information.</p> <h3>put_settings()</h3>
<pre>    $response = $e-&gt;cluster-&gt;put_settings( %settings );
</pre>
<p>The put_settings() method is used to set cluster-wide settings, either transiently (which don't survive restarts) or permanently (which do survive restarts).</p>
<p>For instance:</p>

<pre>    $response = $e-&gt;cluster-&gt;put_settings(
        body =&gt; {
            transient =&gt; { &quot;discovery.zen.minimum_master_nodes&quot; =&gt; 6 }
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;human&quot;</p>
<p>See the cluster settings docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cluster-update-settings.html&gt; <br/> for more information.</p> <h3>state()</h3>
<pre>    $response = $e-&gt;cluster-&gt;state(
        metric =&gt; $metric | \@metrics   # optional
        index  =&gt; $index  | \@indices   # optional
    );
</pre>
<p>The state() method returns the current cluster state from the master node, or from the responding node if &quot;local&quot; is set to &quot;true&quot;.</p>
<p>It returns all metrics by default, but these can be limited to any of: <br/> &quot;_all&quot;, <br/> &quot;blocks&quot;, <br/> &quot;metadata&quot;, <br/> &quot;nodes&quot;, <br/> &quot;routing_table&quot;</p>
<p>Metrics for indices can be limited to particular indices with the &quot;index&quot; parameter.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;wait_for_metadata_version&quot;, <br/> &quot;wait_for_timeout&quot;</p>
<p>See the cluster state docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cluster-state.html&gt; for more information.</p> <h3>allocation_explain()</h3>
<pre>    $response = $e-&gt;cluster-&gt;allocation_explain(
        body =&gt; { ... shard selectors ...}  # optional
    );
</pre>
<p>Returns information about why a shard is allocated or unallocated or why.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;include_disk_info&quot;, <br/> &quot;include_yes_decisions&quot;</p>
<p>See the cluster allocation explain docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/cluster-allocation-explain.html&gt; for more information.</p> <h3>pending_tasks()</h3>
<pre>    $response = $e-&gt;cluster-&gt;pending_tasks();
</pre>
<p>Returns a list of cluster-level tasks still pending on the master node.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the pending tasks docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cluster-pending.html&gt; for more information.</p> <h3>reroute()</h3>
<pre>    $e-&gt;cluster-&gt;reroute(
        body =&gt; { commands }
    );
</pre>
<p>The reroute() method is used to manually reallocate shards from one node to another. The &quot;body&quot; should contain the &quot;commands&quot; indicating which changes should be made. For instance:</p>

<pre>    $e-&gt;cluster-&gt;reroute(
        body =&gt; {
            commands =&gt; [
                { move =&gt; {
                    index     =&gt; 'test',
                    shard     =&gt; 0,
                    from_node =&gt; 'node_1',
                    to_node   =&gt; 'node_2
                }},
                { allocate =&gt; {
                    index     =&gt; 'test',
                    shard     =&gt; 1,
                    node      =&gt; 'node_3'
                }}
            ]
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;dry_run&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;explain&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;metric&quot;, <br/> &quot;retry_failed&quot;, <br/> &quot;timeout&quot;</p>
<p>See the reroute docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cluster-reroute.html&gt; for more information.</p> <h3>remote_info()</h3>
<pre>    $response = $e-&gt;cluster-&gt;remote_info();
</pre>
<p>The remote_info() API retrieves all of the configured remote cluster information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the remote_info docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/cluster-remote-info.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

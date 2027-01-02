---
title: "Search::Elasticsearch::Client::1_0::Direct::Nodes(3)"
name: "search-elasticsearch-client-1_0-direct-nodes"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-1_0-direct-nodes/"
description: "Search::Elasticsearch::Client::1_0::Direct::Nodes – A client for running node-level requests"
---

<p>Search::Elasticsearch::Client::1_0::Direct::Nodes – A client for running node-level requests</p> <h2>VERSION</h2>
<p>version 6.81</p> <h2>DESCRIPTION</h2>
<p>This module provides methods to make node-level requests, such as retrieving node info and stats.</p>
<p>It does Search::Elasticsearch::Role::Client::Direct.</p> <h2>METHODS</h2> <h3>&quot;info()&quot;</h3>
<pre>    $response = $e-&gt;nodes-&gt;info(
        node_id =&gt; $node_id | \@node_ids       # optional
        metric  =&gt; $metric  | \@metrics        # optional
    );
</pre>
<p>The &quot;info()&quot; method returns static information about the nodes in the cluster, such as the configured maximum number of file handles, the maximum configured heap size or the threadpool settings.</p>
<p>Allowed metrics are: <br/> &quot;http&quot;, <br/> &quot;jvm&quot;, <br/> &quot;network&quot;, <br/> &quot;os&quot;, <br/> &quot;plugin&quot;, <br/> &quot;process&quot;, <br/> &quot;settings&quot;, <br/> &quot;thread_pool&quot;, <br/> &quot;transport&quot;</p>
<p>Query string parameters: <br/> &quot;flat_settings&quot;, <br/> &quot;human&quot;</p>
<p>See the node_info docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cluster-nodes-info.html&gt; for more information.</p> <h3>&quot;stats()&quot;</h3>
<pre>    $response = $e-&gt;nodes-&gt;stats(
        node_id      =&gt; $node_id    | \@node_ids       # optional
        metric       =&gt; $metric     | \@metrics        # optional
        index_metric =&gt; $ind_metric | \@ind_metrics    # optional
    );
</pre>
<p>The &quot;stats()&quot; method returns statistics about the nodes in the cluster, such as the number of currently open file handles, the current heap memory usage or the current number of threads in use.</p>
<p>Stats can be returned for all nodes, or limited to particular nodes with the &quot;node_id&quot; parameter. By default all metrics are returned, but these can be limited to those specified in the &quot;metric&quot; parameter.</p>
<p>Allowed metrics are: <br/> &quot;_all&quot;, <br/> &quot;breaker&quot;, <br/> &quot;fs&quot;, <br/> &quot;http&quot;, <br/> &quot;indices&quot;, <br/> &quot;jvm&quot;, <br/> &quot;network&quot;, <br/> &quot;os&quot;, <br/> &quot;process&quot;, <br/> &quot;thread_pool&quot;, <br/> &quot;transport&quot;</p>
<p>If the &quot;indices&quot; metric (or &quot;_all&quot;) is specified, then indices_stats information is returned on a per-node basis. Which indices stats are returned can be controlled with the &quot;index_metric&quot; parameter:</p>

<pre>    $response = $e-&gt;cluster-&gt;node_stats(
        node_id       =&gt; 'node_1',
        metric        =&gt; ['indices','fs']
        index_metric  =&gt; ['docs','fielddata']
    );
</pre>
<p>Allowed index metrics are: <br/> &quot;_all&quot;, <br/> &quot;completion&quot; <br/> &quot;docs&quot;, <br/> &quot;fielddata&quot;, <br/> &quot;filter_cache&quot;, <br/> &quot;flush&quot;, <br/> &quot;get&quot;, <br/> &quot;id_cache&quot;, <br/> &quot;indexing&quot;, <br/> &quot;merge&quot;, <br/> &quot;percolate&quot;, <br/> &quot;query_cache&quot;, <br/> &quot;refresh&quot;, <br/> &quot;search&quot;, <br/> &quot;segments&quot;, <br/> &quot;store&quot;, <br/> &quot;warmer&quot;</p>
<p>Query string parameters: <br/> &quot;completion_fields&quot;, <br/> &quot;fielddata_fields&quot;, <br/> &quot;fields&quot;, <br/> &quot;groups&quot;, <br/> &quot;human&quot;, <br/> &quot;level&quot;, <br/> &quot;types&quot;</p>
<p>See the node_stats docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cluster-nodes-stats.html&gt; for more information.</p> <h3>&quot;hot_threads()&quot;</h3>
<pre>    $response = $e-&gt;nodes-&gt;hot_threads(
        node_id =&gt; $node_id | \@node_ids       # optional
    )
</pre>
<p>The &quot;hot_threads()&quot; method is a useful tool for diagnosing busy nodes. It takes a snapshot of which threads are consuming the most CPU.</p>
<p>Query string parameters: <br/> &quot;ignore_idle_threads&quot;, <br/> &quot;interval&quot;, <br/> &quot;snapshots&quot;, <br/> &quot;threads&quot;, <br/> &quot;type&quot;</p>
<p>See the hot_threads docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cluster-nodes-hot-threads.html&gt; for more information.</p> <h3>&quot;shutdown()&quot;</h3>
<pre>    $e-&gt;nodes-&gt;shutdown(
        node_id =&gt; $node_id | \@node_ids    # optional
    );
</pre>
<p>The &quot;shutdown()&quot; method is used to shutdown one or more nodes, or the whole cluster.</p>
<p>Query string parameters: <br/> &quot;delay&quot;, <br/> &quot;exit&quot;</p>
<p>See the shutdown docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cluster-nodes-shutdown.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

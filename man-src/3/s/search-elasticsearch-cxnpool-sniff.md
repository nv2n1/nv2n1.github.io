---
title: "Search::Elasticsearch::CxnPool::Sniff(3)"
name: "search-elasticsearch-cxnpool-sniff"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-cxnpool-sniff/"
description: "Search::Elasticsearch::CxnPool::Sniff – A CxnPool for connecting to a local cluster with a dynamic node list"
---

<p>Search::Elasticsearch::CxnPool::Sniff – A CxnPool for connecting to a local cluster with a dynamic node list</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    $e = Search::Elasticsearch-&gt;new(
        cxn_pool =&gt; 'Sniff',
        nodes    =&gt; [
            'search1:9200',
            'search2:9200'
        ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>The Sniff connection pool should be used when you <b>do</b> have direct access to the Elasticsearch cluster, eg when your web servers and Elasticsearch servers are on the same network. The nodes that you specify are used to <i>discover</i> the cluster, which is then <i>sniffed</i> to find the current list of live nodes that the cluster knows about.</p>
<p>This sniff process is repeated regularly, or whenever a node fails, to update the list of healthy nodes. So if you add more nodes to your cluster, they will be auto-discovered during a sniff.</p>
<p>If all sniffed nodes fail, then it falls back to sniffing the original <i>seed</i> nodes that you specified in new().</p>
<p>For HTTP Cxn classes, this module will also dynamically detect the &quot;max_content_length&quot; which the nodes in the cluster will accept.</p>
<p>This class does Search::Elasticsearch::Role::CxnPool::Sniff and Search::Elasticsearch::Role::Is_Sync.</p> <h2>CONFIGURATION</h2> <h3>&quot;nodes&quot;</h3>
<p>The list of nodes to use to discover the cluster. Can accept a single node, multiple nodes, and defaults to &quot;localhost:9200&quot; if no &quot;nodes&quot; are specified. See &quot;node&quot; in Search::Elasticsearch::Role::Cxn for details of the node specification.</p> <h3>See also</h3>
<ul> <li>&quot;request_timeout&quot; in Search::Elasticsearch::Role::Cxn</li> <li>&quot;sniff_timeout&quot; in Search::Elasticsearch::Role::Cxn</li> <li>&quot;sniff_request_timeout&quot; in Search::Elasticsearch::Role::Cxn</li>
</ul> <h3>Inherited configuration</h3>
<p>From Search::Elasticsearch::Role::CxnPool::Sniff</p>
<ul> <li>sniff_interval</li> <li>sniff_max_content_length</li>
</ul>
<p>From Search::Elasticsearch::Role::CxnPool</p>
<dl> 
<dt>•</dt> 
<dd>randomize_cxns</dd>
</dl> <h2>METHODS</h2> <h3>next_cxn()</h3>
<pre>    $cxn = $cxn_pool-&gt;next_cxn
</pre>
<p>Returns the next available live node (in round robin fashion), or throws a &quot;NoNodes&quot; error if no nodes can be sniffed from the cluster.</p> <h3>schedule_check()</h3>
<pre>    $cxn_pool-&gt;schedule_check
</pre>
<p>Forces a sniff before the next Cxn is returned, to updated the list of healthy nodes in the cluster.</p> <h3>sniff()</h3>
<pre>    $bool = $cxn_pool-&gt;sniff
</pre>
<p>Sniffs the cluster and returns &quot;true&quot; if the sniff was successful.</p> <h3>Inherited methods</h3>
<p>From Search::Elasticsearch::Role::CxnPool::Sniff</p>
<ul> <li><b>schedule_check()</b></li> <li><b>parse_sniff()</b></li> <li><b>should_accept_node()</b></li>
</ul>
<p>From Search::Elasticsearch::Role::CxnPool</p>
<ul> <li><b>cxn_factory()</b></li> <li><b>logger()</b></li> <li><b>serializer()</b></li> <li><b>current_cxn_num()</b></li> <li><b>cxns()</b></li> <li><b>seed_nodes()</b></li> <li><b>next_cxn_num()</b></li> <li><b>set_cxns()</b></li> <li><b>request_ok()</b></li> <li><b>request_failed()</b></li> <li><b>should_retry()</b></li> <li><b>should_mark_dead()</b></li> <li><b>cxns_str()</b></li> <li><b>cxns_seeds_str()</b></li> <li><b>retries()</b></li> <li><b>reset_retries()</b></li>
</ul> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

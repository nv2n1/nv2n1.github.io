---
title: "Search::Elasticsearch::CxnPool::Static(3)"
name: "search-elasticsearch-cxnpool-static"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-cxnpool-static/"
description: "Search::Elasticsearch::CxnPool::Static – A CxnPool for connecting to a remote cluster with a static list of nodes."
---

<p>Search::Elasticsearch::CxnPool::Static – A CxnPool for connecting to a remote cluster with a static list of nodes.</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    $e = Search::Elasticsearch-&gt;new(
        cxn_pool =&gt; 'Static'     # default
        nodes    =&gt; [
            'search1:9200',
            'search2:9200'
        ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>The Static connection pool, which is the default, should be used when you don't have direct access to the Elasticsearch cluster, eg when you are accessing the cluster through a proxy. It round-robins through the nodes that you specified, and pings each node before it is used for the first time, to ensure that it is responding.</p>
<p>If any node fails, then all nodes are pinged before the next request to ensure that they are still alive and responding. Failed nodes will be pinged regularly to check if they have recovered.</p>
<p>This class does Search::Elasticsearch::Role::CxnPool::Static and Search::Elasticsearch::Role::Is_Sync.</p> <h2>CONFIGURATION</h2> <h3>&quot;nodes&quot;</h3>
<p>The list of nodes to use to serve requests. Can accept a single node, multiple nodes, and defaults to &quot;localhost:9200&quot; if no &quot;nodes&quot; are specified. See &quot;node&quot; in Search::Elasticsearch::Role::Cxn for details of the node specification.</p> <h3>See also</h3>
<ul> <li>&quot;request_timeout&quot; in Search::Elasticsearch::Role::Cxn</li> <li>&quot;ping_timeout&quot; in Search::Elasticsearch::Role::Cxn</li> <li>&quot;dead_timeout&quot; in Search::Elasticsearch::Role::Cxn</li> <li>&quot;max_dead_timeout&quot; in Search::Elasticsearch::Role::Cxn</li>
</ul> <h3>Inherited configuration</h3>
<p>From Search::Elasticsearch::Role::CxnPool</p>
<dl> 
<dt>•</dt> 
<dd>randomize_cxns</dd>
</dl> <h2>METHODS</h2> <h3>next_cxn()</h3>
<pre>    $cxn = $cxn_pool-&gt;next_cxn
</pre>
<p>Returns the next available live node (in round robin fashion), or throws a &quot;NoNodes&quot; error if no nodes respond to ping requests.</p> <h3>Inherited methods</h3>
<p>From Search::Elasticsearch::Role::CxnPool::Static</p>
<dl> 
<dt>•</dt> 
<dd><b>schedule_check()</b></dd>
</dl>
<p>From Search::Elasticsearch::Role::CxnPool</p>
<ul> <li><b>cxn_factory()</b></li> <li><b>logger()</b></li> <li><b>serializer()</b></li> <li><b>current_cxn_num()</b></li> <li><b>cxns()</b></li> <li><b>seed_nodes()</b></li> <li><b>next_cxn_num()</b></li> <li><b>set_cxns()</b></li> <li><b>request_ok()</b></li> <li><b>request_failed()</b></li> <li><b>should_retry()</b></li> <li><b>should_mark_dead()</b></li> <li><b>cxns_str()</b></li> <li><b>cxns_seeds_str()</b></li> <li><b>retries()</b></li> <li><b>reset_retries()</b></li>
</ul> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

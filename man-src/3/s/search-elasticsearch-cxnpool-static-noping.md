---
title: "Search::Elasticsearch::CxnPool::Static::NoPing(3)"
name: "search-elasticsearch-cxnpool-static-noping"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-cxnpool-static-noping/"
description: "Search::Elasticsearch::CxnPool::Static::NoPing – A CxnPool for connecting to a remote cluster without the ability to ping."
---

<p>Search::Elasticsearch::CxnPool::Static::NoPing – A CxnPool for connecting to a remote cluster without the ability to ping.</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    $e = Search::Elasticsearch-&gt;new(
        cxn_pool =&gt; 'Static::NoPing'
        nodes    =&gt; [
            'search1:9200',
            'search2:9200'
        ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>The Static::NoPing connection pool (like the Static pool) should be used when your access to the cluster is limited. However, the &quot;Static&quot; pool needs to be able to ping nodes in the cluster, with a &quot;HEAD /&quot; request. If you can't ping your nodes, then you should use the &quot;Static::NoPing&quot; connection pool instead.</p>
<p>Because the cluster cannot be pinged, this CxnPool cannot use a short ping request to determine whether nodes are live or not - it just has to send requests to the nodes to determine whether they are alive or not.</p>
<p>Most of the time, a dead node will cause the request to fail quickly. However, in situations where node failure takes time (eg malfunctioning routers or firewalls), a failure may not be reported until the request itself times out (see &quot;request_timeout&quot; in Search::Elasticsearch::Cxn).</p>
<p>Failed nodes will be retried regularly to check if they have recovered.</p>
<p>This class does Search::Elasticsearch::Role::CxnPool::Static::NoPing and Search::Elasticsearch::Role::Is_Sync.</p> <h2>CONFIGURATION</h2> <h3>&quot;nodes&quot;</h3>
<p>The list of nodes to use to serve requests. Can accept a single node, multiple nodes, and defaults to &quot;localhost:9200&quot; if no &quot;nodes&quot; are specified. See &quot;node&quot; in Search::Elasticsearch::Role::Cxn for details of the node specification.</p> <h3>See also</h3>
<ul> <li>&quot;request_timeout&quot; in Search::Elasticsearch::Role::Cxn</li> <li>&quot;dead_timeout&quot; in Search::Elasticsearch::Role::Cxn</li> <li>&quot;max_dead_timeout&quot; in Search::Elasticsearch::Role::Cxn</li>
</ul> <h3>Inherited configuration</h3>
<p>From Search::Elasticsearch::Role::CxnPool::Static::NoPing</p>
<dl> 
<dt>•</dt> 
<dd>max_retries</dd>
</dl>
<p>From Search::Elasticsearch::Role::CxnPool</p>
<dl> 
<dt>•</dt> 
<dd>randomize_cxns</dd>
</dl> <h2>METHODS</h2> <h3>next_cxn()</h3>
<pre>    $cxn = $cxn_pool-&gt;next_cxn
</pre>
<p>Returns the next available node in round robin fashion - either a live node which has previously responded successfully, or a previously failed node which should be retried. If all nodes are dead, it will throw a &quot;NoNodes&quot; error.</p> <h3>Inherited methods</h3>
<p>From Search::Elasticsearch::Role::CxnPool::Static::NoPing</p>
<ul> <li><b>should_mark_dead()</b></li> <li><b>schedule_check()</b></li>
</ul>
<p>From Search::Elasticsearch::Role::CxnPool</p>
<ul> <li><b>cxn_factory()</b></li> <li><b>logger()</b></li> <li><b>serializer()</b></li> <li><b>current_cxn_num()</b></li> <li><b>cxns()</b></li> <li><b>seed_nodes()</b></li> <li><b>next_cxn_num()</b></li> <li><b>set_cxns()</b></li> <li><b>request_ok()</b></li> <li><b>request_failed()</b></li> <li><b>should_retry()</b></li> <li><b>should_mark_dead()</b></li> <li><b>cxns_str()</b></li> <li><b>cxns_seeds_str()</b></li> <li><b>retries()</b></li> <li><b>reset_retries()</b></li>
</ul> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

---
title: "Search::Elasticsearch::Role::CxnPool(3)"
name: "search-elasticsearch-role-cxnpool"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-role-cxnpool/"
description: "Search::Elasticsearch::Role::CxnPool – Provides common functionality to the CxnPool implementations"
---

<p>Search::Elasticsearch::Role::CxnPool – Provides common functionality to the CxnPool implementations</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>See the CxnPool implementations:</p>
<ul> <li>Search::Elasticsearch::CxnPool::Static</li> <li>Search::Elasticsearch::CxnPool::Sniff</li> <li>Search::Elasticsearch::CxnPool::Static::NoPing</li>
</ul> <h2>CONFIGURATION</h2>
<p>These configuration options should not be set by the user but are documented here for completeness.</p> <h3>&quot;randomize_cxns&quot;</h3>
<p>By default, the order of cxns passed to &quot;<b>set_cxns()</b>&quot; is randomized before they are stored. Set &quot;randomize_cxns&quot; to a false value to disable.</p> <h2>METHODS</h2> <h3>cxn_factory()</h3>
<pre>    $factory = $cxn_pool-&gt;cxn_factory
</pre>
<p>Returns the Search::Elasticsearch::Cxn::Factory object for creating a new $cxn instance.</p> <h3>logger()</h3>
<pre>    $logger = $cxn_pool-&gt;logger
</pre>
<p>Returns the Search::Elasticsearch::Role::Logger-based object, which defaults to Search::Elasticsearch::Logger::LogAny.</p> <h3>serializer()</h3>
<pre>    $serializer = $cxn_pool-&gt;serializer
</pre>
<p>Returns the Search::Elasticsearch::Role::Serializer-based object, which defaults to Search::Elasticsearch::Serializer::JSON.</p> <h3>current_cxn_num()</h3>
<pre>    $num = $cxn_pool-&gt;current_cxn_num
</pre>
<p>Returns the current cxn number, which is an offset into the array of cxns set by &quot;<b>set_cxns()</b>&quot;.</p> <h3>cxns()</h3>
<pre>    \@cxns = $cxn_pool-&gt;cxns;
</pre>
<p>Returns the current list of Search::Elasticsearch::Role::Cxn-based cxn objects as set by &quot;<b>set_cxns()</b>&quot;.</p> <h3>seed_nodes()</h3>
<pre>    \@seed_nodes = $cxn_pool-&gt;seed_nodes
</pre>
<p>Returns the list of &quot;nodes&quot; originally specified when calling &quot;<b>new()</b>&quot; in Search::Elasticsearch.</p> <h3>next_cxn_num()</h3>
<pre>    $num = $cxn_pool-&gt;next_cxn_num;
</pre>
<p>Returns the number of the next connection, in round-robin fashion. Updates the &quot;<b>current_cxn_num()</b>&quot;.</p> <h3>set_cxns()</h3>
<pre>    $cxn_pool-&gt;set_cxns(@nodes);
</pre>
<p>Takes a list of nodes, converts them into Search::Elasticsearch::Role::Cxn-based objects and makes them accessible via &quot;<b>cxns()</b>&quot;.</p> <h3>request_ok()</h3>
<pre>    $cxn_pool-&gt;request_ok($cxn);
</pre>
<p>Called when a request by the specified $cxn object has completed successfully. Marks the $cxn as live.</p> <h3>request_failed()</h3>
<pre>    $should_retry = $cxn_pool-&gt;request_failed($cxn,$error);
</pre>
<p>Called when a request by the specified $cxn object has failed. Returns 1 if the request should be retried or 0 if it shouldn't.</p> <h3>should_retry()</h3>
<pre>    $bool = $cxn_pool-&gt;should_retry($error);
</pre>
<p>Examines the error to decide whether the request should be retried or not. By default, only &quot;Search::Elasticsearch::Error::Cxn&quot; in Search::Elasticsearch::Error errors are retried.</p> <h3>should_mark_dead()</h3>
<pre>    $bool = $cxn_pool-&gt;should_mark_dead($error);
</pre>
<p>Examines the error to decide whether the $cxn should be marked as dead or not. By default, only &quot;Search::Elasticsearch::Error::Cxn&quot; in Search::Elasticsearch::Error errors cause a $cxn to be marked as dead.</p> <h3>cxns_str()</h3>
<pre>    $str = $cxn_pool-&gt;cxns_str
</pre>
<p>Returns all &quot;<b>cxns()</b>&quot; as a string for logging purposes.</p> <h3>cxns_seeds_str()</h3>
<pre>    $str = $cxn_pool-&gt;cxns_seeeds_str
</pre>
<p>Returns all &quot;<b>cxns()</b>&quot; and &quot;<b>seed_nodes()</b>&quot; as a string for logging purposes.</p> <h3>retries()</h3>
<pre>    $retries = $cxn_pool-&gt;retries
</pre>
<p>The number of times the current request has been retried.</p> <h3>reset_retries()</h3>
<pre>    $cxn_pool-&gt;reset_retries;
</pre>
<p>Called at the start of a new request to reset the retries count.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

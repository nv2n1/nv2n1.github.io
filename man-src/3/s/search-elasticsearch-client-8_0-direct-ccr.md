---
title: "Search::Elasticsearch::Client::8_0::Direct::CCR(3)"
name: "search-elasticsearch-client-8_0-direct-ccr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-ccr/"
description: "Search::Elasticsearch::Client::8_0::Direct::CCR – Plugin providing cross-cluster replication APIs for Search::Elasticsearch 8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::CCR – Plugin providing cross-cluster replication APIs for Search::Elasticsearch 8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h3>DESCRIPTION</h3>
<p>This module provides methods to use the cross-cluster replication feature.</p>
<p>The full documentation for CCR is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ccr-apis.html&gt;</p> <h2>FOLLOW METHODS</h2> <h3>follow()</h3>
<pre>    $response = $es-&gt;ccr-&gt;follow(
        index   =&gt; $index,  # required
        body    =&gt; {...}    # required
    )
</pre>
<p>The follow() method creates a new follower index that is configured to follow the referenced leader index.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;, <br/> &quot;wait_for_active_shards&quot;</p>
<p>See the CCR follow docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ccr-put-follow.html&gt; for more information.</p> <h3>pause_follow()</h3>
<pre>    $response = $es-&gt;ccr-&gt;pause_follow(
        index   =&gt; $index,  # required
    )
</pre>
<p>The pause_follow() method pauses following of an index.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the CCR pause follow docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ccr-post-pause-follow.html&gt; for more information.</p> <h3>resume_follow()</h3>
<pre>    $response = $es-&gt;ccr-&gt;resume_follow(
        index   =&gt; $index,  # required
    )
</pre>
<p>The resume_follow() method resumes following of an index.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the CCR resume follow docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ccr-post-resume-follow.html&gt; for more information.</p> <h3>unfollow()</h3>
<pre>    $response = $es-&gt;ccr-&gt;unfollow(
        index   =&gt; $index,  # required
    )
</pre>
<p>The unfollow() method converts a follower index into a normal index.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the CCR unfollow docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ccr-post-unfollow.html&gt; for more information.</p> <h3>forget_follower()</h3>
<pre>    $response = $es-&gt;ccr-&gt;forget_follower(
        index   =&gt; $index,  # required
    )
</pre>
<p>The forget_follower() method removes the follower retention leases from the leader.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the CCR forget_follower docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ccr-post-forget-follower.html&gt; for more information.</p> <h2>STATS METHODS</h2> <h3>stats()</h3>
<pre>    $response = $es-&gt;ccr-&gt;stats()
</pre>
<p>The stats() method returns all stats related to cross-cluster replication.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the CCR stats docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ccr-get-stats.html&gt; for more information.</p> <h3>follow_stats()</h3>
<pre>    $response = $es-&gt;ccr-&gt;follow_stats(
        index   =&gt; $index | \@indices,  # optional
    )
</pre>
<p>The follow_stats() method returns shard-level stats about follower indices.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the CCR follow stats docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ccr-get-follow-stats.html&gt; for more information.</p> <h3>follow_info()</h3>
<pre>    $response = $es-&gt;ccr-&gt;follow_info(
        index   =&gt; $index | \@indices,  # optional
    )
</pre>
<p>The follow_info() method returns the parameters and the status for each follower index.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the CCR follow info docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ccr-get-follow-info.html&gt; for more information.</p> <h2>AUTO-FOLLOW METHODS</h2> <h3>put_auto_follow_pattern()</h3>
<pre>    $response = $es-&gt;ccr-&gt;put_auto_follow_pattern(
        name    =&gt; $name    # required
    )
</pre>
<p>The put_auto_follow_pattern() method creates a new named collection of auto-follow patterns against the remote cluster specified in the request body.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the CCR put auto follow pattern docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ccr-put-auto-follow-pattern.html&gt; for more information.</p> <h3>get_auto_follow_pattern()</h3>
<pre>    $response = $es-&gt;ccr-&gt;get_auto_follow_pattern(
        name    =&gt; $name    # optional
    )
</pre>
<p>The get_auto_follow_pattern() method retrieves a named collection of auto-follow patterns, or all patterns.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the CCR get auto follow pattern docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ccr-get-auto-follow-pattern.html&gt; for more information.</p> <h3>delete_auto_follow_pattern()</h3>
<pre>    $response = $es-&gt;ccr-&gt;delete_auto_follow_pattern(
        name    =&gt; $name    # required
    )
</pre>
<p>The delete_auto_follow_pattern() method deletes a named collection of auto-follow patterns.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the CCR delete auto follow pattern docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ccr-delete-auto-follow-pattern.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

---
title: "Search::Elasticsearch::Client::8_0::Direct::Cat(3)"
name: "search-elasticsearch-client-8_0-direct-cat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-cat/"
description: "Search::Elasticsearch::Client::8_0::Direct::Cat – A client for running cat debugging requests"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Cat – A client for running cat debugging requests</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>The &quot;cat&quot; API in Elasticsearch provides information about your cluster and indices in a simple, easy to read text format, intended for human consumption.</p>
<p>These APIs have a number of parameters in common:</p>
<ul> <li>&quot;help&quot; <p>Returns help about the API, eg:</p>  <pre>    say $e-&gt;cat-&gt;allocation(help =&gt; 1);
    </pre> </li> <li>&quot;v&quot; <p>Includes the column headers in the output:</p>  <pre>    say $e-&gt;cat-&gt;allocation(v =&gt; 1);
    </pre> </li> <li>&quot;h&quot; <p>Accepts a list of column names to be output, eg:</p>  <pre>    say $e-&gt;cat-&gt;indices(h =&gt; ['health','index']);
    </pre> </li> <li>&quot;bytes&quot; <p>Formats byte-based values as bytes (&quot;b&quot;), kilobytes (&quot;k&quot;), megabytes (&quot;m&quot;) or gigabytes (&quot;g&quot;)</p> </li>
</ul>
<p>It does Search::Elasticsearch::Role::Client::Direct.</p> <h2>METHODS</h2> <h3>help()</h3>
<pre>    say $e-&gt;cat-&gt;help;
</pre>
<p>Returns the list of supported &quot;cat&quot; APIs</p> <h3>aliases()</h3>
<pre>    say $e-&gt;cat-&gt;aliases(
        name =&gt; 'name' | \@names    # optional
    );
</pre>
<p>Returns information about index aliases, optionally limited to the specified index/alias names.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat aliases docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-aliases.html&gt; for more information.</p> <h3>allocation()</h3>
<pre>    say $e-&gt;cat-&gt;allocation(
        node_id =&gt; 'node' | \@nodes    # optional
    );
</pre>
<p>Provides a snapshot of how shards have located around the cluster and the state of disk usage.</p>
<p>Query string parameters: <br/> &quot;bytes&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat allocation docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-allocation.html&gt; for more information.</p> <h3>count()</h3>
<pre>    say $e-&gt;cat-&gt;count(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>Provides quick access to the document count of the entire cluster, or individual indices.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat count docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-count.html&gt; for more information.</p> <h3>fielddata()</h3>
<pre>    say $e-&gt;cat-&gt;fielddata(
        fields =&gt; 'field' | \@fields    # optional
    );
</pre>
<p>Shows the amount of memory used by each of the specified `fields` (or all fields) loaded into fielddata.</p>
<p>Query string parameters: <br/> &quot;bytes&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat fielddata docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-fielddata.html&gt; for more information.</p> <h3>health()</h3>
<pre>    say $e-&gt;cat-&gt;health();
</pre>
<p>Provides a snapshot of how shards have located around the cluster and the state of disk usage.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;ts&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat health docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-health.html&gt; for more information.</p> <h3>indices()</h3>
<pre>    say $e-&gt;cat-&gt;indices(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>Provides a summary of index size and health for the whole cluster or individual indices</p>
<p>Query string parameters: <br/> &quot;bytes&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;health&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;pri&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat indices docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-indices.html&gt; for more information.</p> <h3>master()</h3>
<pre>    say $e-&gt;cat-&gt;master();
</pre>
<p>Displays the master’s node ID, bound IP address, and node name.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat master docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-master.html&gt; for more information.</p> <h3>nodeattrs()</h3>
<pre>    say $e-&gt;cat-&gt;nodeattrs();
</pre>
<p>Returns the node attributes set per node.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat nodeattrs docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-nodeattrs.html&gt; for more information.</p> <h3>nodes()</h3>
<pre>    say $e-&gt;cat-&gt;nodes();
</pre>
<p>Provides a snapshot of all of the nodes in your cluster.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat nodes docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-nodes.html&gt; for more information.</p> <h3>pending_tasks()</h3>
<pre>    say $e-&gt;cat-&gt;pending_tasks();
</pre>
<p>Returns any cluster-level tasks which are queued on the master.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat pending-tasks docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-pending-tasks.html&gt; for more information.</p> <h3>plugins()</h3>
<pre>    say $e-&gt;cat-&gt;plugins();
</pre>
<p>Returns information about plugins installed on each node.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat plugins docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-plugins.html&gt; for more information.</p> <h3>recovery()</h3>
<pre>    say $e-&gt;cat-&gt;recovery(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>Provides a view of shard replication. It will show information anytime data from at least one shard is copying to a different node. It can also show up on cluster restarts. If your recovery process seems stuck, try it to see if there’s any movement using recovery().</p>
<p>Query string parameters: <br/> &quot;bytes&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat recovery docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-recovery.html&gt; for more information.</p> <h3>repositories()</h3>
<pre>    say $e-&gt;cat-&gt;repositories()
</pre>
<p>Provides a list of registered snapshot repositories.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat repositories docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-repositories.html&gt; for more information.</p> <h3>segments()</h3>
<pre>    say $e-&gt;cat-&gt;segments(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>Provides low level information about the segments in the shards of an index.</p>
<p>Query string parameters: <br/> &quot;bytes&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat shards docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-segments.html&gt; for more information.</p> <h3>shards()</h3>
<pre>    say $e-&gt;cat-&gt;shards(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>Provides a detailed view of what nodes contain which shards, the state and size of each shard.</p>
<p>Query string parameters: <br/> &quot;bytes&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat shards docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-shards.html&gt; for more information.</p> <h3>snapshots()</h3>
<pre>    say $e-&gt;cat-&gt;snapshots(
        repository =&gt; 'repository' | \@repositories # optional
    )
</pre>
<p>Provides a list of all snapshots that belong to the specified repositories.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat snapshots docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-snapshots.html&gt; for more information.</p> <h3>tasks()</h3>
<pre>    say $e-&gt;cat-&gt;tasks()
</pre>
<p>Provides a list of node-level tasks.</p>
<p>Query string parameters: <br/> &quot;actions&quot;, <br/> &quot;detailed&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;node_id&quot;, <br/> &quot;parent_node&quot;, <br/> &quot;parent_task&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat tasks docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/tasks.html&gt; for more information.</p> <h3>templates()</h3>
<pre>    say $e-&gt;cat-&gt;templates(
        name =&gt; $name # optional
    )
</pre>
<p>Provides a list of index templates.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat templates docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/templates.html&gt; for more information.</p> <h3>thread_pool()</h3>
<pre>    say $e-&gt;cat-&gt;thread_pool(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>Shows cluster wide thread pool statistics per node. By default the &quot;active&quot;, &quot;queue&quot; and &quot;rejected&quot; statistics are returned for the &quot;bulk&quot;, &quot;index&quot; and &quot;search&quot; thread pools.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;format&quot;, <br/> &quot;h&quot;, <br/> &quot;help&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;size&quot;, <br/> &quot;s&quot;, <br/> &quot;v&quot;</p>
<p>See the cat thread_pool docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/cat-thread-pool.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

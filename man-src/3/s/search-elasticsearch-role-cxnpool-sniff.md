---
title: "Search::Elasticsearch::Role::CxnPool::Sniff(3)"
name: "search-elasticsearch-role-cxnpool-sniff"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-role-cxnpool-sniff/"
description: "Search::Elasticsearch::Role::CxnPool::Sniff – A CxnPool role for connecting to a local cluster with a dynamic node list"
---

<p>Search::Elasticsearch::Role::CxnPool::Sniff – A CxnPool role for connecting to a local cluster with a dynamic node list</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>CONFIGURATION</h2> <h3>&quot;sniff_interval&quot;</h3>
<p>How often should we perform a sniff in order to detect whether new nodes have been added to the cluster. Defaults to `300` seconds.</p> <h3>&quot;sniff_max_content_length&quot;</h3>
<p>Whether we should set the max_content_length dynamically while sniffing. Defaults to true unless a fixed &quot;max_content_length&quot; was specified.</p> <h2>METHODS</h2> <h3>schedule_check()</h3>
<pre>    $cxn_pool-&gt;schedule_check
</pre>
<p>Schedules a sniff before the next request is processed.</p> <h3>parse_sniff()</h3>
<pre>    $bool = $cxn_pool-&gt;parse_sniff(\%nodes);
</pre>
<p>Parses the response from a sniff request and extracts the hostname/ip of all listed nodes, filtered through &quot;<b>should_accept_node()</b>&quot;. If any live nodes are found, they are passed to &quot;<b>set_cxns()</b>&quot; in Search::Elasticsearch::Role::CxnPool. The max_content_length is also detected if &quot;sniff_max_content_length&quot; is true.</p> <h3>should_accept_node()</h3>
<pre>    $host = $cxn_pool-&gt;should_accept_node($host,$node_id,\%node_data)
</pre>
<p>This method serves as a hook which can be overridden by the user. When a sniff is performed, this method is called with the &quot;host&quot; (eg &quot;192.168.5.100:9200&quot;), the &quot;node_id&quot; (the ID assigned to the node by Elasticsearch) and the &quot;node_data&quot; which contains the information about the node that Elasticsearch has returned, eg:</p>

<pre>    {
        &quot;transport_address&quot; =&gt; &quot;inet[192.168.5.100/192.168.5.100:9300]&quot;,
        &quot;http&quot; : {
           &quot;publish_address&quot;    =&gt; &quot;inet[/192.168.5.100:9200]&quot;,
           &quot;max_content_length&quot; =&gt; &quot;100mb&quot;,
           &quot;bound_address&quot;      =&gt; &quot;inet[/0:0:0:0:0:0:0:0:9200]&quot;,
           &quot;max_content_length_in_bytes&quot; : 104857600
        },
        &quot;version&quot;       =&gt; &quot;0.90.4&quot;,
        &quot;name&quot;          =&gt; &quot;Silver Sable&quot;,
        &quot;hostname&quot;      =&gt; &quot;search1.domain.com&quot;,
        &quot;http_address&quot;  =&gt; &quot;inet[/192.168.5.100:9200]&quot;
    }
</pre>
<p>If the node should be <i>accepted</i> (ie used to serve data), then it should return the &quot;host&quot; value to use. By default, nodes are always accepted.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

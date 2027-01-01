---
title: "calidns(1)"
name: "calidns"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calidns/"
description: "calidns – A DNS recursor testing tool"
---

<p>calidns – A DNS recursor testing tool</p> <h2>SYNOPSIS</h2>
<pre><code>calidns [OPTIONS] QUERY_FILE DESTINATION INITIAL_QPS HITRATE</code></pre><h2>DESCRIPTION</h2>
<p><b>calidns</b> reads queries from <i>QUERY_FILE</i> and sends them as a recursive query to <i>DESTINATION</i> (an IPv4 or IPv6 address, optionally with a port number), starting at INITIAL_QPS queries per second and aims to have a cache hitrate of <i>HITRATE</i> percent.</p>
<p>It will then try to determine the maximum amount of queries per second the recursor can handle with the aforementioned <i>HITRATE</i>.</p> <h2>QUERY_FILE FORMAT</h2>
<p>The format of the <i>QUERY_FILE</i> is very simple, it should contain &quot;QNAME QTYPE&quot; tuples, one per line. For example:</p> 
<pre>powerdns.com A
powerdns.com AAAA
google.com A
</pre>
<p>This is similar to Alexa top 1 million list.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--ecs</b><i> &lt;SUBNET&gt;</i></dt> 
<dd>Add EDNS Client Subnet option to outgoing queries using random addresses from the specified <i>SUBNET</i> range (IPv4 only).</dd> 
<dt><b>--ecs-from-file</b></dt> 
<dd>Read IP or subnet values from the query file and add them as EDNS Client Subnet option to outgoing queries.</dd> 
<dt><b>--increment</b><i> &lt;NUM&gt;</i></dt> 
<dd>On every subsequent run, multiply the number of queries per second by <i>NUM</i>. By default, this is 1.1.</dd> 
<dt><b>--maximum-qps</b><i> &lt;NUM&gt;</i></dt> 
<dd>Stop incrementing once this rate has been reached, to provide a stable load.</dd> 
<dt><b>--minimum-success-rate</b><i> &lt;NUM&gt;</i></dt> 
<dd>Stop the test as soon as the success rate drops below this value, in percent.</dd> 
<dt><b>--plot-file</b><i> &lt;FILE&gt;</i></dt> 
<dd>Write results to the specified file.</dd> 
<dt><b>--proxy-protocol</b></dt> 
<dd>Send a Proxy Protocol payload in front of outgoing queries using random addresses from the specified range (IPv4 only) as the initial source IP.</dd> 
<dt><b>--proxy-protocol-from-file</b></dt> 
<dd>Read IP or subnet values from the query file and use them as the source IP in Proxy Protocol payloads in front of outgoing queries.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Whether to run quietly, outputting only the maximum QPS reached. This option is mostly useful when used with <b>--minimum-success-rate</b>.</dd> 
<dt><b>--want-recursion</b></dt> 
<dd>Set this flag to send queries with the Recursion Desired flag set.</dd>
</dl><h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>

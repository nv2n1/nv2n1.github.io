---

title: "dnsscope(1)"
name: "dnsscope"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsscope/"
description: "dnsscope – A PowerDNS nameserver debugging tool"
---

<p>dnsscope – A PowerDNS nameserver debugging tool</p> <h2>SYNOPSIS</h2>
<pre><code>dnsscope [OPTION]... INFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>dnsscope</b> takes an <i>INFILE</i> in PCAP format. It generates some simple statistics outputs these to STDOUT.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>INFILE</b></dt> 
<dd>Path to a PCAP file.</dd>
</dl><dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Show the help.</dd> 
<dt><b>--rd</b></dt> 
<dd>Only process packets in <i>INFILE</i> with the RD (Recursion Desired) flag set. By default, we process all DNS packets in <i>INFILE</i>.</dd> 
<dt><b>--ipv4<b>=</b></b><i><b>&lt;state&gt;</b></i></dt> 
<dd>Process IPv4 packets. On by default, disable with <b>--ipv4 false</b>.</dd> 
<dt><b>--ipv6<b>=</b></b><i><b>&lt;state&gt;</b></i></dt> 
<dd>Process IPv6 packets. On by default, disable with <b>--ipv6 false</b>.</dd> 
<dt><b>-f<b>,</b><b></b></b><i><b>--filter-name</b><b>=</b></i><b><b>&lt;domain&gt;</b></b></dt> 
<dd>Only process packets within this domain</dd> 
<dt><b>--full-histogram</b><i> &lt;msec&gt;</i></dt> 
<dd>Write out histogram with specified bin-size to 'full-histogram'</dd> 
<dt><b>--log-histogram</b></dt> 
<dd>Write out a log-histogram of response times to 'log-histogram'</dd> 
<dt><b>--no-servfail-stats</b></dt> 
<dd>Remove servfail responses from latency statistics</dd> 
<dt><b>--port</b></dt> 
<dd>The source and destination port to consider. Default is looking at packets from and to ports 53 and 5300.</dd> 
<dt><b>--servfail-tree</b></dt> 
<dd>Figure out subtrees that generate servfails.</dd> 
<dt><b>--stats-dir</b><i> &lt;directory&gt;</i></dt> 
<dd>Drop statistics files in this directory. Defaults to ./</dd> 
<dt><b>-l<b>,</b><b> --load-stats</b></b></dt> 
<dd>Emit per-second load statistics (questions, answers, outstanding).</dd> 
<dt><b>-w</b><i> &lt;file&gt;,<b></b></i><b><b> --write-failures</b></b><i><b> &lt;file&gt;</b></i></dt> 
<dd>Write weird packets to a PCAP file at <i>FILENAME</i>.</dd> 
<dt><b>-v<i>,</i><b> --verbose</b></b></dt> 
<dd>Be more verbose.</dd>
</dl><h2>SEE ALSO</h2>
<p>pcap(3PCAP), <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>

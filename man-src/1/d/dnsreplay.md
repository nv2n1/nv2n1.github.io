---

title: "dnsreplay(1)"
name: "dnsreplay"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsreplay/"
description: "dnsreplay – A PowerDNS nameserver debugging tool"
---

<p>dnsreplay – A PowerDNS nameserver debugging tool</p> <h2>SYNOPSIS</h2>
<pre><code>dnsreplay [OPTION]... FILENAME ADDRESS [PORT]</code></pre><h2>DESCRIPTION</h2>
<p>This program takes recorded questions and answers and replays them to the specified nameserver and reporting afterwards which percentage of answers matched, were better or worse.</p>
<p><b>dnsreplay</b> compares the answers and some other metrics with the actual ones with those found in the dumpfile.</p>
<p>By default it will only replay queries with recursion-desired flag set.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>FILENAME</b></dt> 
<dd>is expected to be an PCAP file. The queries are send to the DNS server specified as <i>ADDRESS</i> and <i>PORT</i>.</dd> 
<dt><b>ADDRESS</b></dt> 
<dd>IPv4 or IPv6 address of the nameserver to replay <i>FILENAME</i> to.</dd> 
<dt><b>PORT</b></dt> 
<dd>if omitted, 53 will be used.</dd>
</dl><dl> 
<dt><b>--help<i>,</i><b> -h</b></b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--ecs-mask</b><i> &lt;VAL&gt;</i></dt> 
<dd>When EDNS forwarding an IP address, mask out first octet with this value</dd> 
<dt><b>--ecs-stamp</b><i> &lt;FLAG&gt;</i></dt> 
<dd>Add original IP address as EDNS Client Subnet Option when forwarding to reference server</dd> 
<dt><b>--packet-limit</b><i> &lt;NUM&gt;</i></dt> 
<dd>Stop after replaying <i>NUM</i> packets. Default for <i>NUM</i> is 0, which means no limit.</dd> 
<dt><b>--pcap-dns-port</b><i> &lt;VAL&gt;</i></dt> 
<dd>Look at packets from or to this port in the PCAP. Default is 53.</dd> 
<dt><b>--quiet</b><i> &lt;FLAG&gt;</i></dt> 
<dd>If <i>FLAG</i> is set to 1, <b>dnsreplay</b> will not be very noisy with its output. This is the default.</dd> 
<dt><b>--recursive</b><i> &lt;FLAG&gt;</i></dt> 
<dd>If <i>FLAG</i> is set to 1, <b>dnsreplay</b> will only replay queries with recursion desired flag set. This is the default.</dd> 
<dt><b>--source-from-pcap</b><i> &lt;FLAG&gt;</i></dt> 
<dd>If <i>FLAG</i> is set to 1, <b>dnsreplay</b> will send the replayed queries from the source IP address and port present in the PCAP file. This requires IP_TRANSPARENT support. Default is 0 which means replayed queries will be sent from a local address.</dd> 
<dt><b>--source-ip</b><i> &lt;VAL&gt;</i></dt> 
<dd>Send the replayed queries from the source IP specified in <i>VAL</i>. Default is to send them from a local address.</dd> 
<dt><b>--source-port</b><i> &lt;VAL&gt;</i></dt> 
<dd>Send the replayed queries from the source port specified in <i>VAL</i>. Default is to send from a random port selected by the kernel.</dd> 
<dt><b>--speedup</b><i> &lt;FACTOR&gt;</i></dt> 
<dd>Replay queries with this speedup <i>FACTOR</i>. Default is 1.</dd> 
<dt><b>--timeout-msec</b><i> &lt;MSEC&gt;</i></dt> 
<dd>Wait at least <i>MSEC</i> milliseconds for a reply. Default is 500.</dd>
</dl><h2>BUGS</h2>
<p>dnsreplay has no certain handling for timeouts. It handles around at most 65536 outstanding answers.</p> <h2>SEE ALSO</h2>
<p>pcap(3PCAP), <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8), <a href="/docs/linux/man/1-dnswasher/">dnswasher</a>(1)</p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>

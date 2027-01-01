---
title: "pcap-queryparse(1)"
name: "pcap-queryparse"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcap-queryparse/"
description: "queryparse – extract DNS queries from pcap capture files."
---

<p>queryparse – extract DNS queries from pcap capture files.</p> <h2>SYNOPSIS</h2>
<pre><code>queryparse [-i input file ] [-o output file ] [-r recursion only ] [-R parse responses ]</code></pre><h2>DESCRIPTION</h2>
<p><b>queryparse</b> is a tool designed to extract DNS queries from pcap-formatted packet capture files and save them in a form suitable for input to Nominum's dnsperf or resperf benchmarking tools. <b>queryparse</b> will only examine UDP packets, and currently supports Ethernet and Cisco HDLC frame types.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-i filename</dt> 
<dd>Attempt to extract DNS queries from <i>filename,</i> which should be a pcap-formatted packet capture session (e.g., a file created by tcpdump or ethereal).</dd> 
<dt>-o filename</dt> 
<dd>Write queries to <i>filename</i> in a format suitable for input to Nominum's dnsperf or resperf benchmarking tools.</dd> 
<dt>-r</dt> 
<dd>Keep queries that do not have the RD (recursion desired) flag set. This is useful when parsing packet captures from authoritative nameservers. When parsing captures from caching nameservers, do not use it unless you also want to parse the outgoing queries from the nameserver. Defaults to discarding queries with RD=0.</dd> 
<dt>-R</dt> 
<dd>Parse responses (QR=1) instead of queries (QR=0).</dd>
</dl> <h2>FILES</h2>
<p>None</p> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>DIAGNOSTICS</h2>
<p>None</p> <h2>BUGS</h2>
<p>None</p> <h2>AUTHOR</h2>
<p>Nominum, Inc.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dnsperf/">dnsperf</a></b>(1), <b><a href="/docs/linux/man/1-resperf/">resperf</a></b>(1), <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3), <b><a href="/docs/linux/man/8-tcpdump/">tcpdump</a></b>(8)</p>

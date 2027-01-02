---
title: "dnstraceroute(1)"
name: "dnstraceroute"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnstraceroute/"
description: "dnstraceroute – DNS traceroute utility"
---

<p>dnstraceroute – DNS traceroute utility</p> <h2>DESCRIPTION</h2>
<p>dnstraceroute is a traceroute utility to figure out the path that a DNS request is passing through to get to its destination. Comparing it to a network traceroute can help identify if DNS traffic is routed via any unwanted path.</p> <h2>USAGE</h2>
<p>usage: dnstraceroute [-h] [-q] [-a] [-s server] [-p port] [-c count] [-t type] [-w wait] hostname</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Show this help</dd> 
<dt><b>-q</b> <b>--quiet</b></dt> 
<dd>Quiet</dd> 
<dt><b>-e</b> <b>--expert</b></dt> 
<dd>Print expert hints if available</dd> 
<dt><b>-a</b> <b>--asn</b></dt> 
<dd>Turn on AS# lookups for each hop encountered</dd> 
<dt><b>-s</b> <b>--server</b></dt> 
<dd>DNS server to use (default: first system resolver)</dd> 
<dt><b>-p</b> <b>--port</b></dt> 
<dd>DNS server port number (default: 53)</dd> 
<dt><b>-c</b> <b>--count</b></dt> 
<dd>Maximum number of hops (default: 30)</dd> 
<dt><b>-w</b> <b>--wait</b></dt> 
<dd>Maximum wait time for a reply (default: 5)</dd> 
<dt><b>-t</b> <b>--type</b></dt> 
<dd>DNS request record type (default: A)</dd> 
<dt><b>-C</b> <b>--color</b></dt> 
<dd>Print colorful output</dd>
</dl> <h2>SEE ALSO</h2>
<p>Full Documentation available at https://dnsdiag.org/</p>

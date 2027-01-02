---
title: "dnsjit.filter.ipsplit(3)"
name: "dnsjit-filter-ipsplit"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-filter-ipsplit/"
description: "dnsjit.filter.ipsplit – Pass objects to receivers based on the source IP address"
---

<p>dnsjit.filter.ipsplit – Pass objects to receivers based on the source IP address</p> <h2>SYNOPSIS</h2>
<pre><code>local ipsplit = require("dnsjit.filter.ipsplit").new()
ipsplit.receiver(...)
ipsplit.receiver(...)
ipsplit.receiver(...)
input.receiver(ipsplit)</code></pre><h2>DESCRIPTION</h2>
<p>The filter passes objects to other receivers. Object chains without IPv4/IPv6 packet are discarded. Packets which have the same source IP address are considered to be sent from the same &quot;client&quot;. When the first packet from a client is processed, the client is assigned to a receiver. All objects from this client will be passed to the assigned receiver. The filter can also write a receiver-specific client ID (starting from 1) to the source or destination IP in the packet.</p> <h3>Functions</h3>
<dl> 
<dt><b>IpSplit.new</b>()</dt> 
<dd>Create a new IpSplit filter.</dd> 
<dt><b>IpSplit:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>IpSplit:receive</b>()</dt> 
<dd>Return the C functions and context for receiving objects.</dd> 
<dt><b>IpSplit:receiver</b>(o, weight)</dt> 
<dd>Set the receiver to pass objects to, this can be called multiple times to set additional receivers. The weight parameter can be used to adjust distribution of clients among receivers. Weight must be a positive integer (default is 1).</dd> 
<dt><b>IpSplit:discarded</b>()</dt> 
<dd>Number of input packets discarded due to various reasons. To investigate causes, run with increased logging level.</dd> 
<dt><b>IpSplit:sequential</b>()</dt> 
<dd>Set the client assignment mode to sequential. Assigns `weight` clients to a receiver before continuing with the next receiver (default mode).</dd> 
<dt><b>IpSplit:random</b>(seed)</dt> 
<dd>Set the client assignment mode to random. Each client is randomly assigned to a receiver (weight affects the probability). The client assignment is stable (and portable) for given seed.</dd> 
<dt><b>IpSplit:overwrite_none</b>()</dt> 
<dd>Don't overwrite source or destination IP (default).</dd> 
<dt><b>IpSplit:overwrite_src</b>()</dt> 
<dd>Write receiver-specific client ID to bytes 0-3 of source IP (host byte order).</dd> 
<dt><b>IpSplit:overwrite_dst</b>()</dt> 
<dd>Write receiver-specific client ID to bytes 0-3 of destination IP (host byte order).</dd>
</dl> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

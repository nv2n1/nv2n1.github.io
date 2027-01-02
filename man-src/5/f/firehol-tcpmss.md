---
title: "firehol-tcpmss(5)"
name: "firehol-tcpmss"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-tcpmss/"
description: "firehol-tcpmss – set the MSS of TCP SYN packets for routers"
---

<p>firehol-tcpmss – set the MSS of TCP SYN packets for routers</p> <h2>SYNOPSIS</h2>
<pre><code>tcpmss { mss | auto } [if-list]</code></pre><h2>DESCRIPTION</h2>
<p>The tcpmss helper command sets the MSS (Maximum Segment Size) of TCP SYN packets routed through the firewall. This can be used to overcome situations where Path MTU Discovery is not working and packet fragmentation is not possible.</p>
<p>A numeric <i>mss</i> will set MSS of TCP connections to the value given. Using the word auto will set the MSS to the MTU of the outgoing interface minus 40 (clamp-mss-to-pmtu).</p>
<p>If used within a router or interface definition the MSS will be applied to outgoing traffic on the outface(s) of the router or interface.</p>
<p>If used before any router or interface definitions it will be applied to all traffic passing through the firewall. If <i>if-list</i> is given, the MSS will be applied only to those interfaces.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>tcpmss auto
tcpmss 500
tcpmss 500 &quot;eth1 eth2 eth3&quot;
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-interface(5) - interface definition</dd> 
<dt>•</dt> 
<dd>firehol-router(5) - router definition</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd> 
<dt>•</dt> 
<dd>https://www.frozentux.net/iptables-tutorial/iptables-tutorial.html#TCPMSSTARGET TCPMSS target in the iptables tutorial</dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>

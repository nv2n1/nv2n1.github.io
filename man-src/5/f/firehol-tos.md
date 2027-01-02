---
title: "firehol-tos(5)"
name: "firehol-tos"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-tos/"
description: "firehol-tos – set the Type of Service (TOS) of packets"
---

<p>firehol-tos – set the Type of Service (TOS) of packets</p> <h2>SYNOPSIS</h2>
<pre><code>tos value chain [rule-params]</code></pre><h2>DESCRIPTION</h2>
<p>The tos helper command sets the Type of Service (TOS) field in packet headers.</p> <p><b>Note</b></p>
<p>There is also a tos parameter which allows matching TOS values within individual rules (see firehol-params(5)).</p> <p>The <i>value</i> can be an integer number (decimal or hexadecimal) or one of the descriptive values accepted by <a href="/docs/linux/man/8-iptables/">iptables</a>(8) (run iptables -j TOS --help for a list).</p>
<p>The <i>chain</i> will be used to find traffic to mark. It can be any of the <a href="/docs/linux/man/8-iptables/">iptables</a>(8) built in chains belonging to the mangle table. The chain names are: INPUT, FORWARD, OUTPUT, PREROUTING and POSTROUTING. These names are case-sensitive.</p>
<p>The <i>rule-params</i> define a set of rule parameters to match the traffic that is to be marked within the chosen chain. See firehol-params(5) for more details.</p>
<p>Any tos commands will affect all traffic matched. They must be declared before the first router or interface.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre> # set TOS to 16, packets sent by the local machine
 tos 16 OUTPUT
 # set TOS to 0x10 (16), packets routed by the local machine
 tos 0x10 FORWARD
 # set TOS to Maximize-Throughput (8), packets routed by the local
 #              machine, destined for port TCP/25 of 198.51.100.1
 tos Maximize-Throughput FORWARD proto tcp dport 25 dst 198.51.100.1
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-params(5) - optional rule parameters</dd> 
<dt>•</dt> 
<dd>firehol-tosfix(5) - tosfix config helper</dd> 
<dt>•</dt> 
<dd><a href="http://ipset.netfilter.org/iptables.man.html">iptables(8)</a> - administration tool for IPv4 firewalls</dd> 
<dt>•</dt> 
<dd><a href="http://ipset.netfilter.org/ip6tables.man.html">ip6tables(8)</a> - administration tool for IPv6 firewalls</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>

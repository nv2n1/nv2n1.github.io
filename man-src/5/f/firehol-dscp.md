---
title: "firehol-dscp(5)"
name: "firehol-dscp"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-dscp/"
description: "firehol-dscp – set the DSCP field in the packet header"
---

<p>firehol-dscp – set the DSCP field in the packet header</p> <h2>SYNOPSIS</h2>
<pre><code>dscp { value | class classid } chain rule-params</code></pre><h2>DESCRIPTION</h2>
<p>The dscp helper command sets the DSCP field in the header of packets traffic, to allow QoS shaping.</p> <p><b>Note</b></p>
<p>There is also a dscp parameter which allows matching DSCP values within individual rules (see firehol-params(5)).</p> <p>Set <i>value</i> to a decimal or hexadecimal (0xnn) number to set an explicit DSCP value or use class <i>classid</i> to use an <a href="/docs/linux/man/8-iptables/">iptables</a>(8) DiffServ class, such as EF, BE, CSxx or AFxx (see iptables -j DSCP --help for more information).</p>
<p>The <i>chain</i> will be used to find traffic to mark. It can be any of the <a href="/docs/linux/man/8-iptables/">iptables</a>(8) built in chains belonging to the mangle table. The chain names are: INPUT, FORWARD, OUTPUT, PREROUTING and POSTROUTING. The names are case-sensitive.</p>
<p>The <i>rule-params</i> define a set of rule parameters to match the traffic that is to be marked within the chosen chain. See firehol-params(5) for more details.</p>
<p>Any dscp commands will affect all traffic matched. They must be declared before the first router or interface.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre> # set DSCP field to 32, packets sent by the local machine
 dscp 32 OUTPUT
 # set DSCP field to 32 (hex 20), packets routed by the local machine
 dscp 0x20 FORWARD
 # set DSCP to DiffServ class EF, packets routed by the local machine
 #              and destined for port TCP/25 of 198.51.100.1
 dscp class EF FORWARD proto tcp dport 25 dst 198.51.100.1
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
<dd><a href="http://ipset.netfilter.org/iptables.man.html">iptables(8)</a> - administration tool for IPv4 firewalls</dd> 
<dt>•</dt> 
<dd><a href="http://ipset.netfilter.org/ip6tables.man.html">ip6tables(8)</a> - administration tool for IPv6 firewalls</dd> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/8-ip/">ip</a>(8) - show / manipulate routing, devices, policy routing and tunnels</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd> 
<dt>•</dt> 
<dd><a href="http://lartc.org/howto/">Linux Advanced Routing &amp; Traffic Control HOWTO</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>

---
title: "firehol-classify(5)"
name: "firehol-classify"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-classify/"
description: "firehol-classify – classify traffic for traffic shaping tools"
---

<p>firehol-classify – classify traffic for traffic shaping tools</p> <h2>SYNOPSIS</h2>
<p>{ classify | classify46 } class [rule-params]</p><p>classify4 class [rule-params]</p><p>classify6 class [rule-params]</p><h2>DESCRIPTION</h2>
<p>The classify helper command puts matching traffic into the specified traffic shaping class.</p>
<p>The <i>class</i> is a class as used by <a href="/docs/linux/man/8-iptables/">iptables</a>(8) and <a href="/docs/linux/man/8-tc/">tc</a>(8) (e.g. MAJOR:MINOR).</p>
<p>The <i>rule-params</i> define a set of rule parameters to match the traffic that is to be classified. See firehol-params(5) for more details.</p>
<p>Any classify commands will affect all traffic matched. They must be declared before the first router or interface.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre> # Put all smtp traffic leaving via eth1 in class 1:1
 classify 1:1 outface eth1 proto tcp dport 25
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>firehol-params(5) - optional rule parameters</dd> 
<dt>•</dt> 
<dd><a href="http://ipset.netfilter.org/iptables.man.html">iptables(8)</a> - administration tool for IPv4 firewalls</dd> 
<dt>•</dt> 
<dd><a href="http://ipset.netfilter.org/ip6tables.man.html">ip6tables(8)</a> - administration tool for IPv6 firewalls</dd> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/8-tc/">tc</a>(8) - show / manipulate traffic control settings</dd> 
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

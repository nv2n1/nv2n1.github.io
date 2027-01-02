---
title: "firehol-tosfix(5)"
name: "firehol-tosfix"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-tosfix/"
description: "firehol-tosfix – apply suggested TOS values to packets"
---

<p>firehol-tosfix – apply suggested TOS values to packets</p> <h2>SYNOPSIS</h2>
<pre><code>tosfix</code></pre><h2>DESCRIPTION</h2>
<p>The tosfix helper command sets the Type of Service (TOS) field in packet headers based on the suggestions given by Erik Hensema in <a href="http://www.docum.org/docum.org/faq/cache/49.html">iptables and tc shaping tricks</a>.</p>
<p>The following TOS values are set:</p>
<dl> 
<dt>•</dt> 
<dd>All TCP ACK packets with length less than 128 bytes are assigned Minimize-Delay, while bigger ones are assigned Maximize-Throughput</dd> 
<dt>•</dt> 
<dd>All packets with TOS Minimize-Delay, that are bigger than 512 bytes are set to Maximize-Throughput, except for short bursts of 2 packets per second</dd>
</dl>
<p>The tosfix command must be used before the first router or interface.</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>tosfix
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-tos(5) - tosfix config helper</dd> 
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

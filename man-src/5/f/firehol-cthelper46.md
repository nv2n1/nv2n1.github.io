---
title: "firehol-cthelper46(5)"
name: "firehol-cthelper46"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-cthelper46/"
description: "firehol-cthelper – control connection tracking helpers"
---

<p>firehol-cthelper – control connection tracking helpers</p> <h2>SYNOPSIS</h2>
<pre><code>{ cthelper | cthelper4 | cthelper6 } protocol helper where [rule-params]</code></pre><h2>DESCRIPTION</h2>
<p>The netfilter team has included in the Linux kernel protocol helpers that monitor traffic and allow them to work under the connection tracker.</p>
<p>The following protocol helpers have been provided:</p>
<dl> 
<dt>•</dt> 
<dd>amanda</dd> 
<dt>•</dt> 
<dd>ftp</dd> 
<dt>•</dt> 
<dd>tftp (cannot be configured)</dd> 
<dt>•</dt> 
<dd>h323 (cannot be configured)</dd> 
<dt>•</dt> 
<dd>irc (does not support IPv6)</dd> 
<dt>•</dt> 
<dd>netbios_ns (cannot be configured)</dd> 
<dt>•</dt> 
<dd>pptp (does not support IPv6)</dd> 
<dt>•</dt> 
<dd>gre (cannot be configured)</dd> 
<dt>•</dt> 
<dd>sane</dd> 
<dt>•</dt> 
<dd>sip</dd>
</dl>
<p>By default, the helpers will trust either side of the communication. This is considered a security issue and should be avoided.</p>
<p>Using cthelper the helpers that can be configured, can be instructed to trust a specific side of the communication.</p>
<p>Before doing so, the variable FIREHOL_CONNTRACK_HELPERS_ASSIGNMENT should be set to manual.</p>
<p>where defines where the trusted traffic is expected. It can be:</p>
<dl> 
<dt>•</dt> 
<dd>IN, INPUT, or PREROUTING to match incoming packets</dd> 
<dt>•</dt> 
<dd>OUT, OUTPUT to match outgoing packets</dd> 
<dt>•</dt> 
<dd>BOTH, BIDIRECTIONAL, or INOUT to match all packets</dd>
</dl>
<p>The <i>rule-params</i> define a set of rule parameters to further restrict the traffic that is matched. See firehol-params(5) for more details.</p>
<p>FIREHOL_CONNTRACK_HELPERS_ASSIGNMENT accepts the following values:</p>
<dl> 
<dt>•</dt> 
<dd>kernel which is the default, allows the kernel to determine by itself which side to trust.</dd> 
<dt>•</dt> 
<dd>firehol to have FireHOL automatically generate cthelper statements keeping src, dst, inface and outface from the statements that require each helper. Keep in mind this will only generate valid statements if you don’t use NAT at all. cthelper statements are executed by iptables before any NAT is applied, while packet filtering is configured after DNAT and before SNAT, resulting in wrong statements when NAT is applied.</dd> 
<dt>•</dt> 
<dd>manual to use the cthelper helper to configure the trusts in firehol.conf.</dd>
</dl>
<p>When set to kernel, FireHOL will set net.netfilter.nf_conntrack_helper=1. In all other cases, FireHOL will set net.netfilter.nf_conntrack_helper=0.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre> # enable manual protocol helpers mode
 FIREHOL_CONNTRACK_HELPERS_ASSIGNMENT=&quot;manual&quot;
 # trust SIP packets we send via interface dsl0
 cthelper sip out outface dsl0
 # trust SIP packets we receive from 10.0.0.1 via eth0
 cthelper sip in inface eth0 src 10.0.0.1
 # trust pptp packets we send via interface wan0 (IPv4 only)
 cthelper4 pptp out outface wan0
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>

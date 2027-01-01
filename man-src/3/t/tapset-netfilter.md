---
title: "tapset::netfilter(3)"
name: "tapset-netfilter"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-netfilter/"
description: "tapset::netfilter – systemtap netfilter tapset"
---

<p>tapset::netfilter – systemtap netfilter tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>netfilter.ip.pre_routing</b></dt> 
<dd>Called before an IP packet is routed</dd>
<dd>See <i>probe::netfilter.ip.pre_routing</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netfilter.ip.local_in</b></dt> 
<dd>Called on an incoming IP packet addressed to the local computer</dd>
<dd>See <i>probe::netfilter.ip.local_in</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netfilter.ip.forward</b></dt> 
<dd>Called on an incoming IP packet addressed to some other computer</dd>
<dd>See <i>probe::netfilter.ip.forward</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netfilter.ip.local_out</b></dt> 
<dd>Called on an outgoing IP packet</dd>
<dd>See <i>probe::netfilter.ip.local_out</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netfilter.ip.post_routing</b></dt> 
<dd>Called immediately before an outgoing IP packet leaves the computer</dd>
<dd>See <i>probe::netfilter.ip.post_routing</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netfilter.bridge.local_in</b></dt> 
<dd>Called on a bridging packet destined for the local computer</dd>
<dd>See <i>probe::netfilter.bridge.local_in</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netfilter.bridge.forward</b></dt> 
<dd>Called on an incoming bridging packet destined for some other computer</dd>
<dd>See <i>probe::netfilter.bridge.forward</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netfilter.bridge.local_out</b></dt> 
<dd>Called on a bridging packet coming from a local process</dd>
<dd>See <i>probe::netfilter.bridge.local_out</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::netfilter.ip.pre_routing</i>(3stap), <i>probe::netfilter.ip.local_in</i>(3stap), <i>probe::netfilter.ip.forward</i>(3stap), <i>probe::netfilter.ip.local_out</i>(3stap), <i>probe::netfilter.ip.post_routing</i>(3stap), <i>probe::netfilter.arp.in</i>(3stap), <i>probe::netfilter.arp.out</i>(3stap), <i>probe::netfilter.arp.forward</i>(3stap), <i>probe::netfilter.bridge.pre_routing</i>(3stap), <i>probe::netfilter.bridge.local_in</i>(3stap), <i>probe::netfilter.bridge.forward</i>(3stap), <i>probe::netfilter.bridge.local_out</i>(3stap), <i>probe::netfilter.bridge.post_routing</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>

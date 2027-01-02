---
title: "send_arp(8)"
name: "send_arp"
section: "8"
letter: "s"
url: "/docs/linux/man/8-send_arp/"
description: "send_arp – Send out one ARP packet with source/target IP and Ethernet hardware addresses suuplied by the user."
---

<p>send_arp – Send out one ARP packet with source/target IP and Ethernet hardware addresses suuplied by the user.</p> <h2>SYNOPSIS</h2>
<pre><code>send_arp sndr_ip_addr sndr_hw_addr targ_ip_addr targ_hw_addr [src_int [src_hw_addr [dest_hw_addr]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>send_arp</b> This program sends out one ARP packet with source/target IP and Ethernet hardware addresses suuplied by the user. It compiles and works on Linux and will probably work on any Unix that has SOCK_PACKET.</p>
<p>The idea behind this program is a proof of a concept, nothing more. It comes as is, no warranty. However, you're allowed to use it under one condition: you must use your brain simultaneously. If this condition is not met, you shall forget about this program and go RTFM immediately.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>sndr_ip_addr</b></dt> 
<dd>Sender IP address for ARP packet.</dd> 
<dt><b>sndr_hw_addr</b></dt> 
<dd>Sender Hardware address for ARP packet.</dd> 
<dt><b>targ_ip_addr</b></dt> 
<dd>Target IP address for ARP packet.</dd> 
<dt><b>targ_hw_addr</b></dt> 
<dd>Target Hardware address for ARP packet.</dd> 
<dt><b>src_int</b></dt> 
<dd>Source Interface for ARP packet.</dd> 
<dt><b>src_hw_addr</b></dt> 
<dd>Source layer2 Hardware address for ARP packet.</dd> 
<dt><b>dest_hw_addr</b></dt> 
<dd>Destination layer2 Hardware address for ARP packet.</dd>
</dl> <h2>AUTHORS</h2>
<pre>send_arp - Yuri Volobuev &lt;volobuev@t1.chem.umn.edu&gt;
man page - Horms &lt;horms@verge.net.au&gt;
layer2 patch - Patrick Koppen &lt;patrick@koppen.de&gt;</pre>

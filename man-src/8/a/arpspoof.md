---
title: "arpspoof(8)"
name: "arpspoof"
section: "8"
letter: "a"
url: "/docs/linux/man/8-arpspoof/"
description: "arpspoof – intercept packets on a switched LAN"
---

<p>arpspoof – intercept packets on a switched LAN</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>arpspoof [-i interface] [-c own|host|both] [-t target] [-r] host</p><h2>DESCRIPTION</h2><p><b>arpspoof</b> redirects packets from a target host (or all hosts) on the LAN intended for another host on the LAN by forging ARP replies. This is an extremely effective way of sniffing traffic on a switch.</p>
<p>Kernel IP forwarding (or a userland program which accomplishes the same, e.g. fragrouter(8)) must be turned on ahead of time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Specify the interface to use.</dd> 
<dt><b>-c </b><i>own|host|both</i></dt> 
<dd>Specify which hardware address t use when restoring the arp configuration; while cleaning up, packets can be send with the own address as well as with the address of the host. Sending packets with a fake hw address can disrupt connectivity with certain switch/ap/bridge configurations, however it works more reliably than using the own address, which is the default way arpspoof cleans up afterwards.</dd> 
<dt><b>-t </b><i>target</i></dt> 
<dd>Specify a particular host to ARP poison (if not specified, all hosts on the LAN). Repeat to specify multiple hosts.</dd> 
<dt><b>-r</b></dt> 
<dd>Poison both hosts (host and target) to capture traffic in both directions. (only valid in conjuntion with -t)</dd> 
<dt><i>host</i></dt> 
<dd>Specify the host you wish to intercept packets for (usually the local gateway).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dsniff/">dsniff</a>(8), fragrouter(8)</p> <h2>AUTHOR</h2>
<pre>Dug Song &lt;dugsong@monkey.org&gt;</pre>

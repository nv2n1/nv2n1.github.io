---
title: "macof(8)"
name: "macof"
section: "8"
letter: "m"
url: "/docs/linux/man/8-macof/"
description: "macof – flood a switched LAN with random MAC addresses"
---

<p>macof – flood a switched LAN with random MAC addresses</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>macof [-i interface] [-s src] [-d dst] [-e tha] [-x sport] [-y dport] [-n times]</p><h2>DESCRIPTION</h2><p><b>macof</b> floods the local network with random MAC addresses (causing some switches to fail open in repeating mode, facilitating sniffing). A straight C port of the original Perl Net::RawIP macof program by Ian Vitek &lt;ian.vitek@infosec.se&gt;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Specify the interface to send on.</dd> 
<dt><b>-s </b><i>src</i></dt> 
<dd>Specify source IP address.</dd> 
<dt><b>-d </b><i>dst</i></dt> 
<dd>Specify destination IP address.</dd> 
<dt><b>-e </b><i>tha</i></dt> 
<dd>Specify target hardware address.</dd> 
<dt><b>-x </b><i>sport</i></dt> 
<dd>Specify TCP source port.</dd> 
<dt><b>-y </b><i>dport</i></dt> 
<dd>Specify TCP destination port.</dd> 
<dt><b>-n </b><i>times</i></dt> 
<dd>Specify the number of packets to send.</dd>
</dl>
<p>Values for any options left unspecified will be generated randomly.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dsniff/">dsniff</a>(8)</p> <h2>AUTHOR</h2>
<pre>Dug Song &lt;dugsong@monkey.org&gt;</pre>

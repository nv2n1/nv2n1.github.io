---
title: "dnsjit.filter.layer(3)"
name: "dnsjit-filter-layer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-filter-layer/"
description: "dnsjit.filter.layer – Parse the ether/IP stack"
---

<p>dnsjit.filter.layer – Parse the ether/IP stack</p> <h2>SYNOPSIS</h2>
<pre><code>local filter = require("dnsjit.filter.layer").new()</code></pre><h2>DESCRIPTION</h2>
<p>Parse the ether/IP stack of the received objects and send the top most object to the receivers. Objects are chained which each layer in the stack with the top most first. Currently supports input <i>dnsjit.core.object.pcap</i>.</p> <h3>Functions</h3>
<dl> 
<dt><b>Layer.new</b>()</dt> 
<dd>Create a new Layer filter.</dd> 
<dt><b>Layer:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>Layer:receive</b>()</dt> 
<dd>Return the C functions and context for receiving objects.</dd> 
<dt><b>Layer:receiver</b>(o)</dt> 
<dd>Set the receiver to pass objects to.</dd> 
<dt><b>Layer:produce</b>()</dt> 
<dd>Return the C functions and context for producing objects.</dd> 
<dt><b>Layer:producer</b>(o)</dt> 
<dd>Set the producer to get objects from.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object.pcap</b>(3), <b>dnsjit.core.object.ether</b>(3), <b>dnsjit.core.object.null</b>(3), <b>dnsjit.core.object.loop</b>(3), <b>dnsjit.core.object.linuxsll</b>(3), <b>dnsjit.core.object.ieee802</b>(3), <b>dnsjit.core.object.gre</b>(3), <b>dnsjit.core.object.ip</b>(3), <b>dnsjit.core.object.ip6</b>(3), <b>dnsjit.core.object.icmp</b>(3), <b>dnsjit.core.object.icmp6</b>(3), <b>dnsjit.core.object.udp</b>(3), <b>dnsjit.core.object.tcp</b>(3), <b>dnsjit.core.object.payload</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

---
title: "dnsjit.input.pcap(3)"
name: "dnsjit-input-pcap"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-input-pcap/"
description: "dnsjit.input.pcap – Read input from an interface or PCAP file using libpcap"
---

<p>dnsjit.input.pcap – Read input from an interface or PCAP file using libpcap</p> <h2>SYNOPSIS</h2>
<pre><code>local input = require("dnsjit.input.pcap").new()
input:open_offline("file.pcap")
input:receiver(filter_or_output)
input:run()</code></pre><h2>DESCRIPTION</h2>
<p>Input module for reading packets from interfaces and PCAP files.</p> <h3>Functions</h3>
<dl> 
<dt><b>Pcap.new</b>()</dt> 
<dd>Create a new Pcap input.</dd> 
<dt><b>Pcap:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>Pcap:receiver</b>(o)</dt> 
<dd>Set the receiver to pass objects to.</dd> 
<dt><b>Pcap:produce</b>()</dt> 
<dd>Return the C functions and context for producing objects.</dd> 
<dt><b>Pcap:create</b>(source)</dt> 
<dd>Open a live packet capture on <i>source</i>, which is an interface name or &quot;any&quot; (Linux) / &quot;all&quot; (BSD). Must be activated before use.</dd> 
<dt><b>Pcap:activate</b>()</dt> 
<dd>Activate a live packet capture, see <b><a href="/docs/linux/man/3-pcap_activate/">pcap_activate</a></b>(3pcap) for more information and possible return values.</dd> 
<dt><b>Pcap:open_offline</b>(file)</dt> 
<dd>Open a PCAP file for processing, see <b><a href="/docs/linux/man/3-pcap_open_offline/">pcap_open_offline</a></b>(3pcap) for more information. Returns 0 on success.</dd> 
<dt><b>Pcap:loop</b>(cnt)</dt> 
<dd>Process packets from a live capture or savefile until <i>cnt</i> packets are processed, see <b><a href="/docs/linux/man/3-pcap_loop/">pcap_loop</a></b>(3pcap) for more information and possible return values.</dd> 
<dt><b>Pcap:dispatch</b>(cnt)</dt> 
<dd>Process packets from a live capture or savefile until <i>cnt</i> packets are processed, see <b><a href="/docs/linux/man/3-pcap_dispatch/">pcap_dispatch</a></b>(3pcap) for more information and possible return values.</dd> 
<dt><b>Pcap:packets</b>()</dt> 
<dd>Return the number of packets seen.</dd> 
<dt><b>Pcap:linktype</b>()</dt> 
<dd>Return the linktype of the opened PCAP.</dd> 
<dt><b>Pcap:snaplen</b>()</dt> 
<dd>Return the snaplen of the opened PCAP.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.output.pcap</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

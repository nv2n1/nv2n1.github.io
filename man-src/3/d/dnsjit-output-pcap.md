---
title: "dnsjit.output.pcap(3)"
name: "dnsjit-output-pcap"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-output-pcap/"
description: "dnsjit.output.pcap – Output to a PCAP using libpcap"
---

<p>dnsjit.output.pcap – Output to a PCAP using libpcap</p> <h2>SYNOPSIS</h2>
<pre><code>local output = require("dnsjit.output.pcap").new()
output:open("file.pcap")
...
output:close()</code></pre><h2>DESCRIPTION</h2>
<p>Output module for writing <i>dnsjit.core.object.pcap</i> objects to a PCAP,</p> <h3>Functions</h3>
<dl> 
<dt><b>Pcap.new</b>()</dt> 
<dd>Create a new Pcap output.</dd> 
<dt><b>Pcap:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>Pcap:open</b>(file, linktype, snaplen)</dt> 
<dd>Open the PCAP <i>file</i> to write to using the <i>linktype</i> and <i>snaplen</i>. Uses <b>pcap_dump_open()</b> so you can pass &quot;-&quot; to it to open stdout, see it's man-page for more information. Returns 0 on success.</dd> 
<dt><b>Pcap:close</b>()</dt> 
<dd>Close the PCAP.</dd> 
<dt><b>Pcap:have_errors</b>()</dt> 
<dd>Return true if the underlying <i>FILE*</i> indicates that there's been an error.</dd> 
<dt><b>Pcap:receive</b>()</dt> 
<dd>Return the C functions and context for receiving objects.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.input.pcap</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

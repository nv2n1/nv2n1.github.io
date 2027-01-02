---
title: "dnsjit.input.zpcap(3)"
name: "dnsjit-input-zpcap"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-input-zpcap/"
description: "dnsjit.input.zpcap – Read input from a PCAP file that is compressed"
---

<p>dnsjit.input.zpcap – Read input from a PCAP file that is compressed</p> <h2>SYNOPSIS</h2>
<pre><code>local input = require("dnsjit.input.zpcap").new()
input:zstd()
input:open("file.pcap.zst")
input:receiver(filter_or_output)
input:run()</code></pre><h2>DESCRIPTION</h2>
<p>Read input from a PCAP file that is compressed and parse the PCAP without libpcap. After opening a file and reading the PCAP header, the attributes are populated.</p> <h3>Attributes</h3>
<dl> 
<dt>is_swapped</dt> 
<dd>Indicate if the byte order in the PCAP is in reverse order of the host.</dd> 
<dt>is_nanosec</dt> 
<dd>Indicate if the time stamps are in nanoseconds or not.</dd> 
<dt>magic_number</dt> 
<dd>Magic number.</dd> 
<dt>version_major</dt> 
<dd>Major version number.</dd> 
<dt>version_minor</dt> 
<dd>Minor version number.</dd> 
<dt>thiszone</dt> 
<dd>GMT to local correction.</dd> 
<dt>sigfigs</dt> 
<dd>Accuracy of timestamps.</dd> 
<dt>snaplen</dt> 
<dd>Max length of captured packets, in octets.</dd> 
<dt>network</dt> 
<dd>The link type found in the PCAP header, see https://www.tcpdump.org/linktypes.html .</dd> 
<dt>linktype</dt> 
<dd>The data link type, mapped from <i>network</i>.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Zpcap.new</b>()</dt> 
<dd>Create a new Zpcap input.</dd> 
<dt><b>Zpcap:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>Zpcap:receiver</b>(o)</dt> 
<dd>Set the receiver to pass objects to.</dd> 
<dt><b>Zpcap:produce</b>()</dt> 
<dd>Return the C functions and context for producing objects.</dd> 
<dt><b>Zpcap:fadvise_sequential</b>()</dt> 
<dd>Use <b>posix_fadvise()</b> to indicate sequential reading (if supported), may increase performance. MUST be called before <b>open()</b>.</dd> 
<dt><b>Zpcap:lz4</b>()</dt> 
<dd>Use liblz4 to decompress the input file/data.</dd> 
<dt><b>Zpcap:zstd</b>()</dt> 
<dd>Use libzstd to decompress the input file/data.</dd> 
<dt><b>Zpcap:gzip</b>()</dt> 
<dd>Use zlib/gzip to decompress the input file/data.</dd> 
<dt><b>Zpcap:lzma</b>()</dt> 
<dd>Use liblzma/xz to decompress the input file/data.</dd> 
<dt><b>Zpcap:have_support</b>()</dt> 
<dd>Return true if support for selected compression library is built in.</dd> 
<dt><b>Zpcap:open</b>(file)</dt> 
<dd>Open a PCAP file for processing and read the PCAP header. Returns 0 on success.</dd> 
<dt><b>Zpcap:openfp</b>(fp)</dt> 
<dd>Open a PCAP file for processing and read the PCAP header using a file descriptor, for example <b>io.stdin</b> or with <b>io.open()</b>. Will not take ownership of the file descriptor. Returns 0 on success.</dd> 
<dt><b>Zpcap:run</b>()</dt> 
<dd>Start processing packets and send each packet read to the receiver. Returns 0 if all packets was read successfully.</dd> 
<dt><b>Zpcap:packets</b>()</dt> 
<dd>Return the number of packets seen.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.input.fpcap</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

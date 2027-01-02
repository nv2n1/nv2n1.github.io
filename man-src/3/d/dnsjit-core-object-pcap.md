---
title: "dnsjit.core.object.pcap(3)"
name: "dnsjit-core-object-pcap"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object-pcap/"
description: "dnsjit.core.object.pcap – Container of a packet found in a PCAP"
---

<p>dnsjit.core.object.pcap – Container of a packet found in a PCAP</p> <h2>DESCRIPTION</h2>
<p>Container of a PCAP packet which contains information both from the PCAP itself and the <i>pcap_pkthdr</i> object receied for each packet in the PCAP.</p> <h3>Attributes</h3>
<dl> 
<dt>snaplen</dt> 
<dd>Max length saved portion of each packet.</dd> 
<dt>linktype</dt> 
<dd>Data link type for the PCAP.</dd> 
<dt>ts</dt> 
<dd>Time stamp of this packet.</dd> 
<dt>caplen</dt> 
<dd>Length of portion present.</dd> 
<dt>len</dt> 
<dd>Length of this packet (off wire).</dd> 
<dt>bytes</dt> 
<dd>A pointer to the packet.</dd> 
<dt>is_swapped</dt> 
<dd>Indicate if the byte order of the PCAP is different then the host. This is used in, for example, the Layer filter to correctly parse null objects since they are stored in the capturers host byte order.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Pcap:type</b>()</dt> 
<dd>Return the textual type of the object.</dd> 
<dt><b>Pcap:prev</b>()</dt> 
<dd>Return the previous object.</dd> 
<dt><b>Pcap:cast</b>()</dt> 
<dd>Cast the object to the underlining object module and return it.</dd> 
<dt><b>Pcap:uncast</b>()</dt> 
<dd>Cast the object to the generic object module and return it.</dd> 
<dt><b>Pcap:copy</b>()</dt> 
<dd>Make a copy of the object and return it.</dd> 
<dt><b>Pcap:free</b>()</dt> 
<dd>Free the object, should only be used on copies or otherwise allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object</b>(3), <b>dnsjit.input.pcap</b>(3), <b>dnsjit.input.fpcap</b>(3), <b>dnsjit.input.mmpcap</b>(3), <b>dnsjit.filter.layer</b>(3), <b>dnsjit.output.pcap</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

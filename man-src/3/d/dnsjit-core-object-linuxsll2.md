---
title: "dnsjit.core.object.linuxsll2(3)"
name: "dnsjit-core-object-linuxsll2"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object-linuxsll2/"
description: "dnsjit.core.object.linuxsll2 – Linux cooked-mode v2 capture (SLL2) part of a packet"
---

<p>dnsjit.core.object.linuxsll2 – Linux cooked-mode v2 capture (SLL2) part of a packet</p> <h2>DESCRIPTION</h2>
<p>The SLL2 part of a packet that usually can be found in the object chain after parsing with, for example, Layer filter.</p> <h3>Attributes</h3>
<dl> 
<dt>protocol_type</dt> 
<dd>The protocol type.</dd> 
<dt>reserved</dt> 
<dd>Reserved (MBZ).</dd> 
<dt>interface_index</dt> 
<dd>The interface index, on the machine on which the capture is done, of the interface on which the packet was sent or received.</dd> 
<dt>arphrd_type</dt> 
<dd>The link-layer device type.</dd> 
<dt>packet_type</dt> 
<dd>The packet type.</dd> 
<dt>link_layer_address_length</dt> 
<dd>The length of the link-layer address.</dd> 
<dt>link_layer_address</dt> 
<dd>The link-layer address.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Linuxsll2:type</b>()</dt> 
<dd>Return the textual type of the object.</dd> 
<dt><b>Linuxsll2:prev</b>()</dt> 
<dd>Return the previous object.</dd> 
<dt><b>Linuxsll2:cast</b>()</dt> 
<dd>Cast the object to the underlining object module and return it.</dd> 
<dt><b>Linuxsll2:uncast</b>()</dt> 
<dd>Cast the object to the generic object module and return it.</dd> 
<dt><b>Linuxsll2:copy</b>()</dt> 
<dd>Make a copy of the object and return it.</dd> 
<dt><b>Linuxsll2:free</b>()</dt> 
<dd>Free the object, should only be used on copies or otherwise allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object</b>(3). <b>dnsjit.filter.layer</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

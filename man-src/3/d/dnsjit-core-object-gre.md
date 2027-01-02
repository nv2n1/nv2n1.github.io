---
title: "dnsjit.core.object.gre(3)"
name: "dnsjit-core-object-gre"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object-gre/"
description: "dnsjit.core.object.gre – Generic Routing Encapsulation (GRE) part of a packet"
---

<p>dnsjit.core.object.gre – Generic Routing Encapsulation (GRE) part of a packet</p> <h2>DESCRIPTION</h2>
<p>The GRE part of a packet that usually can be found in the object chain after parsing with, for example, Layer filter. See RFC 1701.</p> <h3>Attributes</h3>
<dl> 
<dt>gre_flags</dt> 
<dd>The GRE flags.</dd> 
<dt>ether_type</dt> 
<dd>The protocol type of the payload packet.</dd> 
<dt>checksum</dt> 
<dd>The checksum of the GRE header and the payload packet.</dd> 
<dt>key</dt> 
<dd>The Key field contains a four octet number which was inserted by the encapsulator.</dd> 
<dt>sequence</dt> 
<dd>The Sequence Number field contains an unsigned 32 bit integer which is inserted by the encapsulator.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Gre:type</b>()</dt> 
<dd>Return the textual type of the object.</dd> 
<dt><b>Gre:prev</b>()</dt> 
<dd>Return the previous object.</dd> 
<dt><b>Gre:cast</b>()</dt> 
<dd>Cast the object to the underlining object module and return it.</dd> 
<dt><b>Gre:uncast</b>()</dt> 
<dd>Cast the object to the generic object module and return it.</dd> 
<dt><b>Gre:copy</b>()</dt> 
<dd>Make a copy of the object and return it.</dd> 
<dt><b>Gre:free</b>()</dt> 
<dd>Free the object, should only be used on copies or otherwise allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object</b>(3), <b>dnsjit.filter.layer</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

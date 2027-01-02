---
title: "dnsjit.core.object.ether(3)"
name: "dnsjit-core-object-ether"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object-ether/"
description: "dnsjit.core.object.ether – Ether part of a packet"
---

<p>dnsjit.core.object.ether – Ether part of a packet</p> <h2>DESCRIPTION</h2>
<p>The ether part of a packet that usually can be found in the object chain after parsing with, for example, Layer filter.</p> <h3>Attributes</h3>
<dl> 
<dt>dhost</dt> 
<dd>The destination ether address.</dd> 
<dt>shost</dt> 
<dd>The source ether address.</dd> 
<dt>type</dt> 
<dd>The packet type ID field / EtherType field.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Ether:type</b>()</dt> 
<dd>Return the textual type of the object.</dd> 
<dt><b>Ether:prev</b>()</dt> 
<dd>Return the previous object.</dd> 
<dt><b>Ether:cast</b>()</dt> 
<dd>Cast the object to the underlining object module and return it.</dd> 
<dt><b>Ether:uncast</b>()</dt> 
<dd>Cast the object to the generic object module and return it.</dd> 
<dt><b>Ether:copy</b>()</dt> 
<dd>Make a copy of the object and return it.</dd> 
<dt><b>Ether:free</b>()</dt> 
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

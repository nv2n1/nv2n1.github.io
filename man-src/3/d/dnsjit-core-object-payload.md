---
title: "dnsjit.core.object.payload(3)"
name: "dnsjit-core-object-payload"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object-payload/"
description: "dnsjit.core.object.payload – Application data payload"
---

<p>dnsjit.core.object.payload – Application data payload</p> <h2>DESCRIPTION</h2>
<p>Payload object contains the data carried by the underlying transport protocol. Payload is usually at the top of the object chain after parsing with, for example, <i>dnsjit.filter.layer</i>.</p> <h3>Attributes</h3>
<dl> 
<dt>payload</dt> 
<dd>A pointer to the payload.</dd> 
<dt>len</dt> 
<dd>The length of the payload.</dd> 
<dt>padding</dt> 
<dd>The length of padding in the underlying packet.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Payload:type</b>()</dt> 
<dd>Return the textual type of the object.</dd> 
<dt><b>Payload:prev</b>()</dt> 
<dd>Return the previous object.</dd> 
<dt><b>Payload:cast</b>()</dt> 
<dd>Cast the object to the underlining object module and return it.</dd> 
<dt><b>Payload:uncast</b>()</dt> 
<dd>Cast the object to the generic object module and return it.</dd> 
<dt><b>Payload:copy</b>()</dt> 
<dd>Make a copy of the object and return it.</dd> 
<dt><b>Payload:free</b>()</dt> 
<dd>Free the object, should only be used on copies or otherwise allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object</b>(3), <b>dnsjit.core.object.udp</b>(3), <b>dnsjit.core.object.tcp</b>(3), <b>dnsjit.filter.layer</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

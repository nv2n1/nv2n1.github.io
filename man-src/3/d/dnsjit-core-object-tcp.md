---
title: "dnsjit.core.object.tcp(3)"
name: "dnsjit-core-object-tcp"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object-tcp/"
description: "dnsjit.core.object.tcp – A TCP segment header"
---

<p>dnsjit.core.object.tcp – A TCP segment header</p> <h2>DESCRIPTION</h2>
<p>A TCP segment header. The data itself is in the <i>dnsjit.core.object.payload</i> object, which is the next object in the chain after parsing with, for example, <i>dnsjit.filter.layer</i>.</p> <h3>Attributes</h3>
<dl> 
<dt>sport</dt> 
<dd>Source port.</dd> 
<dt>dport</dt> 
<dd>Destination port.</dd> 
<dt>seq</dt> 
<dd>Sequence number.</dd> 
<dt>ack</dt> 
<dd>Acknowledgement number.</dd> 
<dt>off</dt> 
<dd>Data offset.</dd> 
<dt>x2</dt> 
<dd>Unused.</dd> 
<dt>flags</dt> 
<dd>TCP flags.</dd> 
<dt>win</dt> 
<dd>Window.</dd> 
<dt>sum</dt> 
<dd>Checksum.</dd> 
<dt>urp</dt> 
<dd>Urgent pointer.</dd> 
<dt>opts</dt> 
<dd>Array of bytes with the TCP options found.</dd> 
<dt>opts_len</dt> 
<dd>Length of the TCP options.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Tcp:type</b>()</dt> 
<dd>Return the textual type of the object.</dd> 
<dt><b>Tcp:prev</b>()</dt> 
<dd>Return the previous object.</dd> 
<dt><b>Tcp:cast</b>()</dt> 
<dd>Cast the object to the underlining object module and return it.</dd> 
<dt><b>Tcp:uncast</b>()</dt> 
<dd>Cast the object to the generic object module and return it.</dd> 
<dt><b>Tcp:copy</b>()</dt> 
<dd>Make a copy of the object and return it.</dd> 
<dt><b>Tcp:free</b>()</dt> 
<dd>Free the object, should only be used on copies or otherwise allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object</b>(3), <b>dnsjit.core.object.payload</b>(3), <b>dnsjit.filter.layer</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

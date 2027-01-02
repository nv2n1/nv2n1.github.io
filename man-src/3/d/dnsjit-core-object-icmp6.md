---
title: "dnsjit.core.object.icmp6(3)"
name: "dnsjit-core-object-icmp6"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object-icmp6/"
description: "dnsjit.core.object.icmp6 – An ICMPv6 packet"
---

<p>dnsjit.core.object.icmp6 – An ICMPv6 packet</p> <h2>DESCRIPTION</h2>
<p>An ICMPv6 packet which is usually at the top of the object chain after parsing with, for example, Layer filter.</p> <h3>Attributes</h3>
<dl> 
<dt>type</dt> 
<dd>The type of ICMPv6 message.</dd> 
<dt>code</dt> 
<dd>The (response/error) code for the ICMPv6 type message.</dd> 
<dt>cksum</dt> 
<dd>The ICMPv6 checksum.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Icmp6:type</b>()</dt> 
<dd>Return the textual type of the object.</dd> 
<dt><b>Icmp6:prev</b>()</dt> 
<dd>Return the previous object.</dd> 
<dt><b>Icmp6:cast</b>()</dt> 
<dd>Cast the object to the underlining object module and return it.</dd> 
<dt><b>Icmp6:uncast</b>()</dt> 
<dd>Cast the object to the generic object module and return it.</dd> 
<dt><b>Icmp6:copy</b>()</dt> 
<dd>Make a copy of the object and return it.</dd> 
<dt><b>Icmp6:free</b>()</dt> 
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

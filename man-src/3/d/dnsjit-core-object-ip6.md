---
title: "dnsjit.core.object.ip6(3)"
name: "dnsjit-core-object-ip6"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object-ip6/"
description: "dnsjit.core.object.ip6 – An IPv6 packet"
---

<p>dnsjit.core.object.ip6 – An IPv6 packet</p> <h2>DESCRIPTION</h2>
<p>An IPv6 packet that usually can be found in the object chain after parsing with, for example, Layer filter.</p> <h3>Attributes</h3>
<dl> 
<dt>flow</dt> 
<dd>4 bits version, 8 bits TC and 20 bits flow-ID.</dd> 
<dt>plen</dt> 
<dd>Payload length (as in the IPv6 header).</dd> 
<dt>nxt</dt> 
<dd>Next header.</dd> 
<dt>hlim</dt> 
<dd>Hop limit.</dd> 
<dt>src</dt> 
<dd>Source address.</dd> 
<dt>dst</dt> 
<dd>Destination address.</dd> 
<dt>is_frag</dt> 
<dd>1 bit, set if packet is a fragment.</dd> 
<dt>have_rtdst</dt> 
<dd>1 bit, set if <i>rtdst</i> is set.</dd> 
<dt>frag_offlg</dt> 
<dd>Offset, reserved, and flag taken from the fragment header.</dd> 
<dt>frag_ident</dt> 
<dd>Identification taken from the fragment header.</dd> 
<dt>rtdst</dt> 
<dd>Destination address found in the routing extension header.</dd> 
<dt>hlen</dt> 
<dd>The length of extension headers, in bytes.</dd> 
<dt>payload</dt> 
<dd>A pointer to the payload.</dd> 
<dt>len</dt> 
<dd>The length of the payload.</dd> 
<dt>pad_len</dt> 
<dd>The length of padding found, if any.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Ip6:type</b>()</dt> 
<dd>Return the textual type of the object.</dd> 
<dt><b>Ip6:prev</b>()</dt> 
<dd>Return the previous object.</dd> 
<dt><b>Ip6:cast</b>()</dt> 
<dd>Cast the object to the underlining object module and return it.</dd> 
<dt><b>Ip6:uncast</b>()</dt> 
<dd>Cast the object to the generic object module and return it.</dd> 
<dt><b>Ip6:copy</b>()</dt> 
<dd>Make a copy of the object and return it.</dd> 
<dt><b>Ip6:free</b>()</dt> 
<dd>Free the object, should only be used on copies or otherwise allocated.</dd> 
<dt><b>Ip6:source</b>(pretty)</dt> 
<dd>Return the IPv6 source as a string. If <i>pretty</i> is true then return an easier to read IPv6 address.</dd> 
<dt><b>Ip6:destination</b>(pretty)</dt> 
<dd>Return the IPv6 destination as a string. If <i>pretty</i> is true then return an easier to read IPv6 address.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object</b>(3), <b>dnsjit.filter.layer</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

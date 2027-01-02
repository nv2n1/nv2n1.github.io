---
title: "dnsjit.core.object.ip(3)"
name: "dnsjit-core-object-ip"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object-ip/"
description: "dnsjit.core.object.ip – An IP packet"
---

<p>dnsjit.core.object.ip – An IP packet</p> <h2>DESCRIPTION</h2>
<p>An IP packet that usually can be found in the object chain after parsing with, for example, Layer filter.</p> <h3>Attributes</h3>
<dl> 
<dt>v</dt> 
<dd>Version.</dd> 
<dt>hl</dt> 
<dd>Header length.</dd> 
<dt>tos</dt> 
<dd>Type of service.</dd> 
<dt>len</dt> 
<dd>Total length.</dd> 
<dt>id</dt> 
<dd>Identification.</dd> 
<dt>off</dt> 
<dd>Fragment offset field.</dd> 
<dt>ttl</dt> 
<dd>Time to live.</dd> 
<dt>p</dt> 
<dd>Protocol.</dd> 
<dt>sum</dt> 
<dd>Checksum.</dd> 
<dt>src</dt> 
<dd>Source address.</dd> 
<dt>dst</dt> 
<dd>Destination address.</dd> 
<dt>payload</dt> 
<dd>A pointer to the payload.</dd> 
<dt>plen</dt> 
<dd>The length of the payload.</dd> 
<dt>pad_len</dt> 
<dd>The length of padding found, if any.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Ip:type</b>()</dt> 
<dd>Return the textual type of the object.</dd> 
<dt><b>Ip:prev</b>()</dt> 
<dd>Return the previous object.</dd> 
<dt><b>Ip:cast</b>()</dt> 
<dd>Cast the object to the underlining object module and return it.</dd> 
<dt><b>Ip:uncast</b>()</dt> 
<dd>Cast the object to the generic object module and return it.</dd> 
<dt><b>Ip:copy</b>()</dt> 
<dd>Make a copy of the object and return it.</dd> 
<dt><b>Ip:free</b>()</dt> 
<dd>Free the object, should only be used on copies or otherwise allocated.</dd> 
<dt><b>Ip:source</b>()</dt> 
<dd>Return the IP source as a string.</dd> 
<dt><b>Ip:destination</b>()</dt> 
<dd>Return the IP destination as a string.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object</b>(3), <b>dnsjit.filter.layer</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

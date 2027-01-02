---
title: "dnsjit.core.object(3)"
name: "dnsjit-core-object"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object/"
description: "dnsjit.core.object – Base object that is passed between receiver and receivee"
---

<p>dnsjit.core.object – Base object that is passed between receiver and receivee</p> <h2>SYNOPSIS</h2>
<pre><code>require("dnsjit.core.object")
print(object:type())
packet = object:cast()</code></pre><h2>DESCRIPTION</h2>
<p>This is the base object that can be casted to other objects that to describe a DNS message, how it was captured or generated. Objects can be chained together, for example a DNS message is created ontop of a packet.</p> <h3>Attributes</h3>
<dl> 
<dt>obj_type</dt> 
<dd>The enum of the object type.</dd> 
<dt>obj_prev</dt> 
<dd>The previous object in the object chain.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Object:type</b>()</dt> 
<dd>Return the textual type of the object.</dd> 
<dt><b>Object:prev</b>()</dt> 
<dd>Return the previous object.</dd> 
<dt><b>Object:cast</b>()</dt> 
<dd>Cast the object to the underlining object module and return it.</dd> 
<dt><b>Object:cast_to</b>(obj_type)</dt> 
<dd>Cast the object to the specified object module and return it. Returns nil if the object chain doesn't contained the specified object type.</dd> 
<dt><b>Object:uncast</b>()</dt> 
<dd>Cast the object to the generic object module and return it.</dd> 
<dt><b>Object:copy</b>()</dt> 
<dd>Make a copy of the object and return it.</dd> 
<dt><b>Object:free</b>()</dt> 
<dd>Free the object, should only be used on copies or otherwise allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object.pcap</b>(3), <b>dnsjit.core.object.ether</b>(3), <b>dnsjit.core.object.null</b>(3), <b>dnsjit.core.object.loop</b>(3), <b>dnsjit.core.object.linuxsll</b>(3), <b>dnsjit.core.object.linuxsll2</b>(3), <b>dnsjit.core.object.ieee802</b>(3), <b>dnsjit.core.object.gre</b>(3), <b>dnsjit.core.object.ip</b>(3), <b>dnsjit.core.object.ip6</b>(3), <b>dnsjit.core.object.icmp</b>(3), <b>dnsjit.core.object.icmp6</b>(3), <b>dnsjit.core.object.udp</b>(3), <b>dnsjit.core.object.tcp</b>(3), <b>dnsjit.core.object.payload</b>(3), <b>dnsjit.core.object.dns</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

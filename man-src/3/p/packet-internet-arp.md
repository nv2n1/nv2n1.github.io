---
title: "packet.internet.arp(3)"
name: "packet-internet-arp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-packet-internet-arp/"
description: "packet.internet.arp – ARP module"
---

<p>packet.internet.arp – ARP module</p> <h2>DESCRIPTION</h2>
<p>Decode ARP and RARP layers.</p>
<p>RFC 826 An Ethernet Address Resolution Protocol RFC 903 A Reverse Address Resolution Protocol</p> <h2>CLASSES</h2> <h3>class ARP(baseobj.BaseObj)</h3>
<pre>ARP object
Usage:
    from packet.internet.arp import ARP
    x = ARP(pktt)
Object definition:
ARP(
    htype = int,    # Hardware type
    ptype = int,    # Protocol type
    hlen  = int,    # Byte length for each hardware address
    plen  = int,    # Byte length for each protocol address
    oper  = int,    # Opcode
    sha   = string, # Hardware address of sender of this packet
    spa   = string, # Protocol address of sender of this packet
    tha   = string, # Hardware address of target of this packet
    tpa   = string, # Protocol address of target of this packet
)
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, pktt)</b>
Constructor
Initialize object's private data.
</pre> <dl> 
<dt><b>pktt:</b></dt> 
<dd> <pre>Packet trace object (packet.pktt.Pktt) so this layer has
access to the parent layers.</pre> </dd>
</dl>  <h3>class RARP(ARP)</h3>
<pre>ARP object
Usage:
    from packet.internet.arp import ARP
    x = ARP(pktt)
Object definition:
ARP(
    htype = int,    # Hardware type
    ptype = int,    # Protocol type
    hlen  = int,    # Byte length for each hardware address
    plen  = int,    # Byte length for each protocol address
    oper  = int,    # Opcode
    sha   = string, # Hardware address of sender of this packet
    spa   = string, # Protocol address of sender of this packet
    tha   = string, # Hardware address of target of this packet
    tpa   = string, # Protocol address of target of this packet
)
</pre> <h3>class arp_oper(packet.utils.Enum)</h3>
<pre>enum arp_oper
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b>packet.internet.arp_const(3),</b> <b><a href="/docs/linux/man/3-packet-internet-ipv6addr/">packet.internet.ipv6addr</a>(3),</b> <b><a href="/docs/linux/man/3-packet-link-macaddr/">packet.link.macaddr</a>(3),</b> <b><a href="/docs/linux/man/3-packet-utils/">packet.utils</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>

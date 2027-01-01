---
title: "packet.link.vlan(3)"
name: "packet-link-vlan"
section: "3"
letter: "p"
url: "/docs/linux/man/3-packet-link-vlan/"
description: "packet.link.vlan – VLAN module"
---

<p>packet.link.vlan – VLAN module</p> <h2>DESCRIPTION</h2>
<p>Decode Virtual LAN IEEE 802.1Q/802.1ad layer</p> <h2>CLASSES</h2> <h3>class VLAN(baseobj.BaseObj)</h3>
<pre>VLAN object
Usage:
    from packet.link.vlan import VLAN
    x = VLAN(pktt)
Object definition:
VLAN(
    pcp   = int,  # Priority Point Code
    dei   = int,  # Drop Eligible Indicator
    vid   = int,  # VLAN Identifier
    etype = int,  # Payload Type
    psize = int,  # Payload Data Size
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
</dl> <pre><b>__str__(self)</b>
String representation of object
The representation depends on the verbose level set by debug_repr().
If set to 0 the generic object representation is returned.
If set to 1 the representation of the object is condensed:
    '802.1Q VLAN pcp: 4, dei: 0, vid: 2704 '
If set to 2 the representation of the object also includes the type
of payload:
    '802.1Q Virtual LAN, pcp: 4, dei: 0, vid: 2704, etype: 0x0800(IPv4)'</pre> <h2>FUNCTIONS</h2>
<pre><b>vlan_layers(pktt)</b>
Get all nested (stacked VLANs or QinQ) VLAN layers
A Packet layer attribute is created for each VLAN layer:
vlan1, vlan2, ..., and vlan. The last packet attribute
is always vlan.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b>packet.link.ethernet_const(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>

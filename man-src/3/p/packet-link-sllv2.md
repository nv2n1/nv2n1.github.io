---
title: "packet.link.sllv2(3)"
name: "packet-link-sllv2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-packet-link-sllv2/"
description: "packet.link.sllv2 – ERF module"
---

<p>packet.link.sllv2 – ERF module</p> <h2>DESCRIPTION</h2>
<p>Decode Linux &quot;cooked&quot; v2 capture encapsulation layer</p> <h2>CLASSES</h2> <h3>class SLLv2(baseobj.BaseObj)</h3>
<pre>Extensible record format object
Usage:
    from packet.link.sllv2 import SLLv2
    x = SLLv2(pktt)
Object definition:
SLLv2(
    etype  = int,    # Protocol type
    index  = int,    # Interface index
    dtype  = int,    # Device type
    ptype  = int,    # Packet type
    alen   = int,    # Address length
    saddr  = int,    # Source Address
    psize  = int,    # Payload data size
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
    &quot;SLLv2  etype: 0x86dd, index: 3, dtype: 65534, ptype: 4, alen: 0, saddr: b'', psize: 116&quot;</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b><a href="/docs/linux/man/3-packet-internet-ipv4/">packet.internet.ipv4</a>(3),</b> <b><a href="/docs/linux/man/3-packet-internet-ipv6/">packet.internet.ipv6</a>(3),</b> <b><a href="/docs/linux/man/3-packet-link-macaddr/">packet.link.macaddr</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>

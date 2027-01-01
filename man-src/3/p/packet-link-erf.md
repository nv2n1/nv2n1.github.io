---
title: "packet.link.erf(3)"
name: "packet-link-erf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-packet-link-erf/"
description: "packet.link.erf – ERF module"
---

<p>packet.link.erf – ERF module</p> <h2>DESCRIPTION</h2>
<p>Decode Extensible Record Format layer Reference: ERF Types Reference Guide, EDM11-01 - Version 21</p> <h2>CLASSES</h2> <h3>class ERF(baseobj.BaseObj)</h3>
<pre>Extensible record format object
Usage:
    from packet.link.erf import ERF
    x = ERF(pktt)
Object definition:
ERF(
    timestamp = int64,  # The time of arrival, an ERF 64-bit timestamp
    rtype     = int,    # ERF type
    flags     = int,    # ERF flags
    rlen      = int,    # Record length
    lctr      = int,    # Loss counter/color field
    wlen      = int,    # Wire length
    psize     = int,    # Payload data size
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
    'rtype=21 rlen=312 wlen=290 '
If set to 2 the representation of the object also includes the type
of payload:
    'rtype: 21(InfiniBand), rlen: 312, wlen: 290 '</pre> <h3>class ERF_TS(builtins.int)</h3>
<pre>ERF Time Stamp
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__str__(self)</b>
Return str(self).</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b>packet.transport.ib(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>

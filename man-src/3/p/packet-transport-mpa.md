---
title: "packet.transport.mpa(3)"
name: "packet-transport-mpa"
section: "3"
letter: "p"
url: "/docs/linux/man/3-packet-transport-mpa/"
description: "packet.transport.mpa – MPA module"
---

<p>packet.transport.mpa – MPA module</p> <h2>DESCRIPTION</h2>
<p>Decode MPA layer.</p>
<p>RFC 5044 Marker PDU Aligned Framing for TCP Specification</p> <h2>CLASSES</h2> <h3>class FrameType(packet.utils.Enum)</h3>
<pre>enum OpCode
</pre> <h3>class MPA(baseobj.BaseObj)</h3>
<pre>MPA object
Usage:
    from packet.transport.mpa import MPA
    x = MPA(pktt)
Object definition:
MPA(
    [
        # MPA Full Operation Phase
        psize = int,  # Length of ULPDU
        pad   = int,  # Length of Padding bytes
        crc   = int,  # CRC 32 check value
    ] | [
        # Connection Setup
        ftype    = int,   # Frame type
        marker   = int,   # Marker usage required
        use_crc  = int,   # CRC usage
        reject   = int,   # Rejected connection
        revision = int,   # Revision of MPA
        psize    = int,   # Size of private data
        data     = bytes, # Private data
    ]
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
</dl>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b>packet.transport.ddp(3),</b> <b><a href="/docs/linux/man/3-packet-unpack/">packet.unpack</a>(3),</b> <b><a href="/docs/linux/man/3-packet-utils/">packet.utils</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>

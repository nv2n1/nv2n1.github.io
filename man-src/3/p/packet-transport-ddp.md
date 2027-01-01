---
title: "packet.transport.ddp(3)"
name: "packet-transport-ddp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-packet-transport-ddp/"
description: "packet.transport.ddp – DDP module"
---

<p>packet.transport.ddp – DDP module</p> <h2>DESCRIPTION</h2>
<p>Decode DDP layer.</p>
<p>RFC 5041 Direct Data Placement over Reliable Transports</p> <h2>CLASSES</h2> <h3>class DDP(baseobj.BaseObj)</h3>
<pre>DDP object
Usage:
    from packet.transport.ddp import DDP
    x = DDP(pktt)
Object definition:
DDP(
    tagged  = int,  # Tagged message
    lastfl  = int,  # Last flag
    version = int,  # DDP version
    psize   = int,  # Payload size
    [
        # For tagged message:
        stag    = int,  # Steering tag
        offset  = int,  # Tagged offset
    ] | [
        # For untagged message:
        queue   = int,  # Queue number
        msn     = int,  # Message sequence number
        offset  = int,  # Message offset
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
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b>packet.transport.rdmap(3),</b> <b><a href="/docs/linux/man/3-packet-utils/">packet.utils</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>

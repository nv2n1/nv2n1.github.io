---
title: "packet.transport.rdmap(3)"
name: "packet-transport-rdmap"
section: "3"
letter: "p"
url: "/docs/linux/man/3-packet-transport-rdmap/"
description: "packet.transport.rdmap – RDMAP module"
---

<p>packet.transport.rdmap – RDMAP module</p> <h2>DESCRIPTION</h2>
<p>Decode RDMAP layer.</p>
<p>RFC 5040 Remote Direct Memory Access Protocol Specification</p> <h2>CLASSES</h2> <h3>class OpCode(packet.utils.Enum)</h3>
<pre>OpCode(unpack)
enum OpCode
</pre> <h3>class RDMAP(baseobj.BaseObj)</h3>
<pre>RDMAP(pktt, pinfo)
RDMAP object
Usage:
    from packet.transport.rdmap import RDMAP
    x = RDMAP(pktt, pinfo)
Object definition:
RDMAP(
    version = int,  # RDMA Protocol version
    opcode  = int,  # RDMA OpCode
    psize   = int,  # Payload Size
    [ # Only valid for Send with Invalidate and Send with Solicited Event
      # and Invalidate Messages
        istag = int,  # Invalidate STag
    ]
    [ # RDMA Read Request Header
        sinkstag = int,  # Data Sink STag
        sinksto  = int,  # Data Sink Tagged Offset
        dma_len  = int,  # RDMA Read Message Size
        srcstag  = int,  # Data Source STag
        srcsto   = int,  # Data Source Tagged Offset
    ]
)
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, pktt, pinfo)</b>
    Constructor
    Initialize object's private data.
    pktt:
        Packet trace object (packet.pktt.Pktt) so this layer has
        access to the parent layers.
    pinfo:
        List of two integers: [RDMAP control, Invalidate STag].
Readonly properties defined here:
lastfl
offset
stag</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b><a href="/docs/linux/man/3-packet-application-rpc/">packet.application.rpc</a>(3),</b> <b>packet.application.rpcordma(3),</b> <b>packet.application.rpcordma_const(3),</b> <b><a href="/docs/linux/man/3-packet-unpack/">packet.unpack</a>(3),</b> <b><a href="/docs/linux/man/3-packet-utils/">packet.utils</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>

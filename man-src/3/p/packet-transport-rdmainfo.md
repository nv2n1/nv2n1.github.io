---
title: "packet.transport.rdmainfo(3)"
name: "packet-transport-rdmainfo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-packet-transport-rdmainfo/"
description: "packet.transport.rdmainfo – RDMA reassembly module"
---

<p>packet.transport.rdmainfo – RDMA reassembly module</p> <h2>DESCRIPTION</h2>
<p>Provides functionality to reassemble RDMA fragments.</p> <h2>CLASSES</h2> <h3>class RDMAinfo(packet.utils.RDMAbase)</h3>
<pre>RDMA info object used for reassembly
The reassembled message consists of one or multiple chunks and
each chunk in turn could be composed of multiple segments. Also,
each segment could be composed of multiple sub-segments and each
sub-segment could be composed of multiple fragments.
The protocol only defines segments but if the segment length is
large, it is split into multiple sub-segments in which each
sub-segment is specified by RDMA_WRITE_First or RDMA_READ_Request
packets. The handle is the same for each of these packets but with
a shorter DMA length.
Thus in order to reassemble all fragments for a single message,
a list of segments is created where each segment is identified
by its handle or RKey and the message is reassembled according
to the chuck lists specified by the RPC-over-RDMA layer.
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__del__ = reset(self)</b></pre>
<pre><b>__init__(self)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre>
<pre><b>__len__ = size(self)</b></pre>
<pre><b>add_iwarp_data(self, rdmap, unpack, isread=False)</b>
Add iWarp fragment data</pre>
<pre><b>add_iwarp_request(self, rdmap)</b>
Add iWarp read request information</pre>
<pre><b>add_rdma_data(self, psn, unpack, reth=None, only=False, read=False)</b>
Add Infiniband fragment data</pre>
<pre><b>add_rdma_segment(self, rdma_seg, rpcrdma=None)</b>
Add RDMA segment information and if the information already
exists just update the length and return the segment</pre>
<pre><b>del_rdma_segment(self, rsegment)</b>
Delete RDMA segment information</pre>
<pre><b>get_rdma_segment(self, handle)</b>
Return RDMA segment identified by the given handle</pre>
<pre><b>process_rdma_segments(self, rpcrdma)</b>
Process the RPC-over-RDMA chunks
When this method is called on an RPC call, it adds the
information of all the segments to the list of segments.
When this method is called on an RPC reply, the segments
should already exist so just update the segment's DMA length
as returned by the reply.
RPCoRDMA reads attribute is a list of read segments
Read segment is a plain segment plus an XDR position
A read chunk is the collection of all read segments
with the same XDR position
RPCoRDMA writes attribute is a list of write chunks
A write chunk is a list of plain segments
RPCoRDMA reply is just a single write chunk if it exists.
Return the reply chunk data</pre>
<pre><b>reassemble_rdma_reads(self, unpack, psn=None, only=False, rdmap=None)</b>
Reassemble RDMA read chunks
The RDMA read chunks are reassembled in the read last operation</pre>
<pre><b>reset(self)</b>
Clear RDMA segments</pre>
<pre><b>size(self)</b>
Return the number RDMA segments</pre> <h3>class RDMArequest(builtins.object)</h3>
<pre>RDMA iWarp Request object
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__contains__(self, offset)</b>
Membership test operator.
Return true if offset belongs to this request</pre>
<pre><b>__init__(self, rdmap, rsegment)</b>
Initialize self.  See help(type(self)) for accurate signature.</pre>
<pre><b>get_offset(self, offset)</b>
Return offset translated from sink to src</pre> <h3>class RDMAseg(builtins.object)</h3>
<pre>RDMA sub-segment object
The sub-segment is created for each RDMA_WRITE_First, RDMA_WRITE_Only
or RDMA_READ_Request and each sub-segment belongs to a list in the
RDMAsegment object so there is no segment identifier or handle.
Reassembly for each sub-segment is done using the PSN or packet
sequence number in each of the data fragments. Therefore, a range
of PSN numbers define this object which is given by the spsn and
epsn attributes (first and last PSN respectively).
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__del__(self)</b>
Destructor</pre>
<pre><b>__init__(self, spsn, epsn, dmalen)</b>
Initialize self.  See help(type(self)) for accurate signature.</pre>
<pre><b>get_data(self, padding=True)</b>
Return sub-segment data</pre>
<pre><b>get_size(self)</b>
Return sub-segment data size</pre>
<pre><b>insert_data(self, psn, data)</b>
Insert data at correct position given by the psn</pre> <h3>class RDMAsegment(builtins.object)</h3>
<pre>RDMA segment object
Each segment is identified by its handle. The segment information
comes from the RPC-over-RDMA protocol layer so the length attribute
gives the total DMA length of the segment.
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__del__(self)</b>
Destructor</pre>
<pre><b>__init__(self, rdma_seg, rpcrdma)</b>
Initialize self.  See help(type(self)) for accurate signature.</pre>
<pre><b>add_data(self, psn, data)</b>
Add Infiniband fragment data</pre>
<pre><b>add_fragment(self, offset, data)</b>
Add iWarp fragment to segment</pre>
<pre><b>add_sub_segment(self, psn, dmalen, only=False, iosize=0)</b>
Add RDMA sub-segment PSN information</pre>
<pre><b>get_data(self, padding=True)</b>
Return segment data</pre>
<pre><b>get_size(self)</b>
Return segment data</pre>
<pre><b>valid_psn(self, psn)</b>
True if given psn is valid for this segment</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b><a href="/docs/linux/man/3-packet-utils/">packet.utils</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>

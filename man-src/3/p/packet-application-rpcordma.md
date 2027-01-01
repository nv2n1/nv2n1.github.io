---
title: "packet.application.rpcordma(3)"
name: "packet-application-rpcordma"
section: "3"
letter: "p"
url: "/docs/linux/man/3-packet-application-rpcordma/"
description: "packet.application.rpcordma – RPCORDMA decoding module"
---

<p>packet.application.rpcordma – RPCORDMA decoding module</p> <h2>CLASSES</h2> <h3>class RPCoRDMA(baseobj.BaseObj)</h3>
<pre>struct RPCoRDMA {
    uint32    xid;     /* Mirrors the RPC header xid */
    uint32    vers;    /* Version of this protocol */
    uint32    credit;  /* Buffers requested/granted */
    rdma_body body;
};
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, unpack)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class rdma_body(baseobj.BaseObj)</h3>
<pre>union switch rdma_body (rdma_proc proc) {
    case const.RDMA_MSG:
        rpc_rdma_header rdma_msg;
    case const.RDMA_NOMSG:
        rpc_rdma_header_nomsg rdma_nomsg;
    case const.RDMA_MSGP:                 /* Not to be used */
        rpc_rdma_header_padded rdma_msgp;
    case const.RDMA_DONE:                 /* Not to be used */
        void;
    case const.RDMA_ERROR:
        rpc_rdma_error rdma_error;
};
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, unpack)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class rdma_proc(packet.utils.Enum)</h3>
<pre>enum rdma_proc
</pre> <h3>class rpc_rdma_errcode(packet.utils.Enum)</h3>
<pre>enum rpc_rdma_errcode
</pre> <h3>class rpc_rdma_error(baseobj.BaseObj)</h3>
<pre>union switch rpc_rdma_error (rpc_rdma_errcode err) {
    case const.ERR_VERS:
        rpc_rdma_errvers range;
    case const.ERR_CHUNK:
        void;
};
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, unpack)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class rpc_rdma_errvers(baseobj.BaseObj)</h3>
<pre>struct rpc_rdma_errvers {
    uint32 low;
    uint32 high;
};
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, unpack)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class rpc_rdma_header(baseobj.BaseObj)</h3>
<pre>struct rpc_rdma_header {
    xdr_read_list   *reads;
    xdr_write_list  *writes;
    xdr_write_chunk *reply;
};
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, unpack)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class rpc_rdma_header_nomsg(baseobj.BaseObj)</h3>
<pre>struct rpc_rdma_header_nomsg {
    xdr_read_list   *reads;
    xdr_write_list  *writes;
    xdr_write_chunk *reply;
};
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, unpack)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class rpc_rdma_header_padded(baseobj.BaseObj)</h3>
<pre>struct rpc_rdma_header_padded {
    uint32          align;    /* Padding alignment */
    uint32          thresh;   /* Padding threshold */
    xdr_read_list   *reads;
    xdr_write_list  *writes;
    xdr_write_chunk *reply;
};
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, unpack)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class xdr_rdma_segment(baseobj.BaseObj)</h3>
<pre>struct xdr_rdma_segment {
    uint32 handle;  /* Registered memory handle */
    uint32 length;  /* Length of the chunk in bytes */
    uint64 offset;  /* Chunk virtual address or offset */
};
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, unpack)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class xdr_read_chunk(baseobj.BaseObj)</h3>
<pre>struct xdr_read_chunk {
    uint32           position;  /* Position in XDR stream */
    xdr_rdma_segment target;
};
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, unpack)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class xdr_read_list(baseobj.BaseObj)</h3>
<pre>struct xdr_read_list {
    xdr_read_chunk entry;
    xdr_read_list  *next;
};
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, unpack)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class xdr_write_chunk(baseobj.BaseObj)</h3>
<pre>struct xdr_write_chunk {
    xdr_rdma_segment target&lt;&gt;;
};
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, unpack)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class xdr_write_list(baseobj.BaseObj)</h3>
<pre>struct xdr_write_list {
    xdr_write_chunk entry;
    xdr_write_list  *next;
};
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, unpack)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b>packet.application.rpcordma_const(3),</b> <b><a href="/docs/linux/man/3-packet-unpack/">packet.unpack</a>(3),</b> <b><a href="/docs/linux/man/3-packet-utils/">packet.utils</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>

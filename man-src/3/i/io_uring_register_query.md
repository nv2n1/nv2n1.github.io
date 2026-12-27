---
title: "io_uring_register_query(3)"
name: "io_uring_register_query"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_query/"
description: "io_uring_register_query – query io_uring capabilities and feature support"
---

<p>io_uring_register_query – query io_uring capabilities and feature support</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_query(struct io_uring_query_hdr *query);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_query</b>(3) function queries io_uring capabilities and feature support. It provides information about supported opcodes, flags, and subsystem-specific capabilities.</p>
<p>The <i>query</i> argument must point to a <i>struct io_uring_query_hdr</i> structure that describes the query to perform:</p>

<pre>struct io_uring_query_hdr {
    __u64 next_entry;
    __u64 query_data;
    __u32 query_op;
    __u32 size;
    __s32 result;
    __u32 __resv[3];
};
</pre><p>The <i>next_entry</i> field can be used to chain multiple queries together. It should point to the next <i>struct io_uring_query_hdr</i> structure, or be set to 0 for the last entry in the chain.</p>
<p>The <i>query_data</i> field must point to a data structure appropriate for the query type specified in <i>query_op</i>.</p>
<p>The <i>query_op</i> field specifies the type of query to perform and can be one of:</p>

<dl> 
<dt><b>IO_URING_QUERY_OPCODES</b></dt> 
<dd>Returns information about supported opcodes and flags. The <i>query_data</i> field must point to a <i>struct io_uring_query_opcode</i> structure, which will be filled with information about supported request opcodes, register opcodes, feature flags, setup flags, enter flags, and SQE flags.  </dd> 
<dt><b>IO_URING_QUERY_ZCRX</b></dt> 
<dd>Returns information about zero-copy receive support. The <i>query_data</i> field must point to a <i>struct io_uring_query_zcrx</i> structure, which will be filled with information about supported zero-copy receive flags, features, and configuration details.  </dd> 
<dt><b>IO_URING_QUERY_SCQ</b></dt> 
<dd>Returns information about the SQ/CQ ring layout. The <i>query_data</i> field must point to a <i>struct io_uring_query_scq</i> structure, which will be filled with information about ring header size and alignment requirements.  </dd>
</dl>
<p>The <i>size</i> field should be set to the size of the data structure pointed to by <i>query_data</i>.</p>
<p>Upon return, the <i>result</i> field will contain 0 on success, or a negative error code on failure.</p>
<p>The reserved <i>__resv</i> fields must be cleared to zero.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success. On error, a negative errno value is returned.</p>
 <h2>NOTES</h2>
<p>This function is available since Linux kernel 6.15.</p>
<p>Multiple queries can be efficiently performed in a single system call by chaining them together using the <i>next_entry</i> field.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2)</p>

---

title: "ibv_wr_set_inline_data_list(3)"
name: "ibv_wr_set_inline_data_list"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_wr_set_inline_data_list/"
description: "ibv_wr_abort, ibv_wr_complete, ibv_wr_start – Manage regions allowed to post work"
---

<p>ibv_wr_abort, ibv_wr_complete, ibv_wr_start – Manage regions allowed to post work</p>
<p>ibv_wr_atomic_cmp_swp, ibv_wr_atomic_fetch_add - Post remote atomic operation work requests</p>
<p>ibv_wr_bind_mw, ibv_wr_local_inv - Post work requests for memory windows</p>
<p>ibv_wr_rdma_read, ibv_wr_rdma_write, ibv_wr_rdma_write_imm, ibv_wr_flush - Post RDMA work requests</p>
<p>ibv_wr_send, ibv_wr_send_imm, ibv_wr_send_inv - Post send work requests</p>
<p>ibv_wr_send_tso - Post segmentation offload work requests</p>
<p>ibv_wr_set_inline_data, ibv_wr_set_inline_data_list - Attach inline data to the last work request</p>
<p>ibv_wr_set_sge, ibv_wr_set_sge_list - Attach data to the last work request</p>
<p>ibv_wr_set_ud_addr - Attach UD addressing info to the last work request</p>
<p>ibv_wr_set_xrc_srqn - Attach an XRC SRQN to the last work request</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
void ibv_wr_abort(<b>struct</b> ibv_qp_ex *qp);
int ibv_wr_complete(<b>struct</b> ibv_qp_ex *qp);
void ibv_wr_start(<b>struct</b> ibv_qp_ex *qp);
void ibv_wr_atomic_cmp_swp(<b>struct</b> ibv_qp_ex *qp, uint32_t rkey,
                           uint64_t remote_addr, uint64_t compare,
                           uint64_t swap);
void ibv_wr_atomic_fetch_add(<b>struct</b> ibv_qp_ex *qp, uint32_t rkey,
                             uint64_t remote_addr, uint64_t add);
void ibv_wr_bind_mw(<b>struct</b> ibv_qp_ex *qp, <b>struct</b> ibv_mw *mw, uint32_t rkey,
                    const <b>struct</b> ibv_mw_bind_info *bind_info);
void ibv_wr_local_inv(<b>struct</b> ibv_qp_ex *qp, uint32_t invalidate_rkey);
void ibv_wr_rdma_read(<b>struct</b> ibv_qp_ex *qp, uint32_t rkey,
                      uint64_t remote_addr);
void ibv_wr_rdma_write(<b>struct</b> ibv_qp_ex *qp, uint32_t rkey,
                       uint64_t remote_addr);
void ibv_wr_rdma_write_imm(<b>struct</b> ibv_qp_ex *qp, uint32_t rkey,
                           uint64_t remote_addr, __be32 imm_data);
void ibv_wr_send(<b>struct</b> ibv_qp_ex *qp);
void ibv_wr_send_imm(<b>struct</b> ibv_qp_ex *qp, __be32 imm_data);
void ibv_wr_send_inv(<b>struct</b> ibv_qp_ex *qp, uint32_t invalidate_rkey);
void ibv_wr_send_tso(<b>struct</b> ibv_qp_ex *qp, void *hdr, uint16_t hdr_sz,
                     uint16_t mss);
void ibv_wr_set_inline_data(<b>struct</b> ibv_qp_ex *qp, void *addr, size_t length);
void ibv_wr_set_inline_data_list(<b>struct</b> ibv_qp_ex *qp, size_t num_buf,
                                 const <b>struct</b> ibv_data_buf *buf_list);
void ibv_wr_set_sge(<b>struct</b> ibv_qp_ex *qp, uint32_t lkey, uint64_t addr,
                    uint32_t length);
void ibv_wr_set_sge_list(<b>struct</b> ibv_qp_ex *qp, size_t num_sge,
                         const <b>struct</b> ibv_sge *sg_list);
void ibv_wr_set_ud_addr(<b>struct</b> ibv_qp_ex *qp, <b>struct</b> ibv_ah *ah,
                        uint32_t remote_qpn, uint32_t remote_qkey);
void ibv_wr_set_xrc_srqn(<b>struct</b> ibv_qp_ex *qp, uint32_t remote_srqn);
void ibv_wr_flush(<b>struct</b> ibv_qp_ex *qp, uint32_t rkey, uint64_t remote_addr,
                  size_t len, uint8_t type, uint8_t level);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The verbs work request API (ibv_wr_*) allows efficient posting of work to a send queue using function calls instead of the struct based <i>ibv_post_send()</i> scheme. This approach is designed to minimize CPU branching and locking during the posting process.</p>
<p>This API is intended to be used to access additional functionality beyond what is provided by <i>ibv_post_send()</i>.</p>
<p>WRs batches of <i>ibv_post_send()</i> and this API WRs batches can interleave together just if they are not posted within the critical region of each other. (A critical region in this API formed by <i>ibv_wr_start()</i> and <i>ibv_wr_complete()</i>/<i>ibv_wr_abort()</i>)</p> <h2>USAGE</h2>
<p>To use these APIs the QP must be created using ibv_create_qp_ex() which allows setting the <b>IBV_QP_INIT_ATTR_SEND_OPS_FLAGS</b> in <i>comp_mask</i>. The <i>send_ops_flags</i> should be set to the OR of the work request types that will be posted to the QP.</p>
<p>If the QP does not support all the requested work request types then QP creation will fail.</p>
<p>Posting work requests to the QP is done within the critical region formed by <i>ibv_wr_start()</i> and <i>ibv_wr_complete()</i>/<i>ibv_wr_abort()</i> (see CONCURRENCY below).</p>
<p>Each work request is created by calling a WR builder function (see the table column WR builder below) to start creating the work request, followed by allowed/required setter functions described below.</p>
<p>The WR builder and setter combination can be called multiple times to efficiently post multiple work requests within a single critical region.</p>
<p>Each WR builder will use the <i>wr_id</i> member of <i>struct</i> <i>ibv_qp_ex</i> to set the value to be returned in the completion. Some operations will also use the <i>wr_flags</i> member to influence operation (see Flags below). These values should be set before invoking the WR builder function.</p>
<p>For example a simple send could be formed as follows:</p>
<dl> 
 
<dd> <pre>qpx-&gt;wr_id = 1;
ibv_wr_send(qpx);
ibv_wr_set_sge(qpx, lkey, &amp;data, <b>sizeof</b>(data));
    </pre> </dd>
</dl>
<p>The section WORK REQUESTS describes the various WR builders and setters in details.</p>
<p>Posting work is completed by calling <i>ibv_wr_complete()</i> or <i>ibv_wr_abort()</i>. No work is executed to the queue until <i>ibv_wr_complete()</i> returns success. <i>ibv_wr_abort()</i> will discard all work prepared since <i>ibv_wr_start()</i>.</p> <h2>WORK REQUESTS</h2>
<p>Many of the operations match the opcodes available for <i>ibv_post_send()</i>. Each operation has a WR builder function, a list of allowed setters, and a flag bit to request the operation with <i>send_ops_flags</i> in <i>struct ibv_qp_init_attr_ex</i> (see the EXAMPLE below).</p>

<table> <tr style="border-bottom-style: solid;"> <td>Operation</td> <td>WR builder</td> <td>QP Type Supported</td> <td>setters</td> </tr> <tr> <td>ATOMIC_CMP_AND_SWP</td> <td>ibv_wr_atomic_cmp_swp()</td> <td>RC, XRC_SEND</td> <td>DATA, QP</td> </tr> <tr> <td>ATOMIC_FETCH_AND_ADD</td> <td>ibv_wr_atomic_fetch_add()</td> <td>RC, XRC_SEND</td> <td>DATA, QP</td> </tr> <tr> <td>BIND_MW</td> <td>ibv_wr_bind_mw()</td> <td>UC, RC, XRC_SEND</td> <td>NONE</td> </tr> <tr> <td>LOCAL_INV</td> <td>ibv_wr_local_inv()</td> <td>UC, RC, XRC_SEND</td> <td>NONE</td> </tr> <tr> <td>RDMA_READ</td> <td>ibv_wr_rdma_read()</td> <td>RC, XRC_SEND</td> <td>DATA, QP</td> </tr> <tr> <td>RDMA_WRITE</td> <td>ibv_wr_rdma_write()</td> <td>UC, RC, XRC_SEND</td> <td>DATA, QP</td> </tr> <tr> <td>FLUSH</td> <td>ibv_wr_flush()</td> <td>RC, RD, XRC_SEND</td> <td>DATA, QP</td> </tr> <tr> <td>RDMA_WRITE_WITH_IMM</td> <td>ibv_wr_rdma_write_imm()</td> <td>UC, RC, XRC_SEND</td> <td>DATA, QP</td> </tr> <tr> <td>SEND</td> <td>ibv_wr_send()</td> <td>UD, UC, RC, XRC_SEND, RAW_PACKET</td> <td>DATA, QP</td> </tr> <tr> <td>SEND_WITH_IMM</td> <td>ibv_wr_send_imm()</td> <td>UD, UC, RC, SRC SEND</td> <td>DATA, QP</td> </tr> <tr> <td>SEND_WITH_INV</td> <td>ibv_wr_send_inv()</td> <td>UC, RC, XRC_SEND</td> <td>DATA, QP</td> </tr> <tr> <td>TSO</td> <td>ibv_wr_send_tso()</td> <td>UD, RAW_PACKET</td> <td>DATA, QP</td> </tr>
</table> <h3>Atomic operations</h3>
<p>Atomic operations are only atomic so long as all writes to memory go only through the same RDMA hardware. It is not atomic with writes performed by the CPU, or by other RDMA hardware in the system.</p>
<dl> 
<dt><i>ibv_wr_atomic_cmp_swp()</i></dt> 
<dd>If the remote 64 bit memory location specified by <i>rkey</i> and <i>remote_addr</i> equals <i>compare</i> then set it to <i>swap</i>.</dd> 
<dt><i>ibv_wr_atomic_fetch_add()</i></dt> 
<dd>Add <i>add</i> to the 64 bit memory location specified <i>rkey</i> and <i>remote_addr</i>.</dd>
</dl> <h3>Memory Windows</h3>
<p>Memory window type 2 operations (See man page for ibv_alloc_mw).</p>
<dl> 
<dt><i>ibv_wr_bind_mw()</i></dt> 
<dd>Bind a MW type 2 specified by <b>mw</b>, set a new <b>rkey</b> and set its properties by <b>bind_info</b>.</dd> 
<dt><i>ibv_wr_local_inv()</i></dt> 
<dd>Invalidate a MW type 2 which is associated with <b>rkey</b>.</dd>
</dl> <h3>RDMA</h3>
<dl> 
<dt><i>ibv_wr_rdma_read()</i></dt> 
<dd>Read from the remote memory location specified <i>rkey</i> and <i>remote_addr</i>. The number of bytes to read, and the local location to store the data, is determined by the DATA buffers set after this call.</dd> 
<dt><i>ibv_wr_rdma_write()</i>, <i>ibv_wr_rdma_write_imm()</i></dt> 
<dd>Write to the remote memory location specified <i>rkey</i> and <i>remote_addr</i>. The number of bytes to read, and the local location to get the data, is determined by the DATA buffers set after this call.</dd>
</dl>
<p>The _imm version causes the remote side to get a IBV_WC_RECV_RDMA_WITH_IMM containing the 32 bits of immediate data.</p> <h3>Message Send</h3>
<dl> 
<dt><i>ibv_wr_send()</i>, <i>ibv_wr_send_imm()</i></dt> 
<dd>Send a message. The number of bytes to send, and the local location to get the data, is determined by the DATA buffers set after this call.</dd>
</dl>
<p>The _imm version causes the remote side to get a IBV_WC_RECV_RDMA_WITH_IMM containing the 32 bits of immediate data.</p>
<dl> 
<dt><i>ibv_wr_send_inv()</i></dt> 
<dd>The data transfer is the same as for <i>ibv_wr_send()</i>, however the remote side will invalidate the MR specified by <i>invalidate_rkey</i> before delivering a completion.</dd> 
<dt><i>ibv_wr_send_tso()</i></dt> 
<dd>Produce multiple SEND messages using TCP Segmentation Offload. The SGE points to a TCP Stream buffer which will be segmented into MSS size SENDs. The hdr includes the entire network headers up to and including the TCP header and is prefixed before each segment.</dd>
</dl> <h3>QP Specific setters</h3>
<p>Certain QP types require each post to be accompanied by additional setters, these setters are mandatory for any operation listing a QP setter in the above table.</p>
<dl> 
<dt><i>UD</i> QPs</dt> 
<dd><i>ibv_wr_set_ud_addr()</i> must be called to set the destination address of the work.</dd> 
<dt><i>XRC_SEND</i> QPs</dt> 
<dd><i>ibv_wr_set_xrc_srqn()</i> must be called to set the destination SRQN field.</dd>
</dl> <h3>DATA transfer setters</h3>
<p>For work that requires to transfer data one of the following setters should be called once after the WR builder:</p>
<dl> 
<dt><i>ibv_wr_set_sge()</i></dt> 
<dd>Transfer data to/from a single buffer given by the lkey, addr and length. This is equivalent to <i>ibv_wr_set_sge_list()</i> with a single element.</dd> 
<dt><i>ibv_wr_set_sge_list()</i></dt> 
<dd>Transfer data to/from a list of buffers, logically concatenated together. Each buffer is specified by an element in an array of <i>struct</i> <i>ibv_sge</i>.</dd>
</dl>
<p>Inline setters will copy the send data during the setter and allows the caller to immediately re-use the buffer. This behavior is identical to the IBV_SEND_INLINE flag. Generally this copy is done in a way that optimizes SEND latency and is suitable for small messages. The provider will limit the amount of data it can support in a single operation. This limit is requested in the <i>max_inline_data</i> member of <i>struct ibv_qp_init_attr</i>. Valid only for SEND and RDMA_WRITE.</p>
<dl> 
<dt><i>ibv_wr_set_inline_data()</i></dt> 
<dd>Copy send data from a single buffer given by the addr and length. This is equivalent to <i>ibv_wr_set_inline_data_list()</i> with a single element.</dd> 
<dt><i>ibv_wr_set_inline_data_list()</i></dt> 
<dd>Copy send data from a list of buffers, logically concatenated together. Each buffer is specified by an element in an array of <i>struct</i> <i>ibv_inl_data</i>.</dd>
</dl> <h3>Flags</h3>
<p>A bit mask of flags may be specified in <i>wr_flags</i> to control the behavior of the work request.</p>
<dl> 
<dt><b>IBV_SEND_FENCE</b></dt> 
<dd>Do not start this work request until prior work has completed.</dd> 
<dt><b>IBV_SEND_IP_CSUM</b></dt> 
<dd>Offload the IPv4 and TCP/UDP checksum calculation</dd> 
<dt><b>IBV_SEND_SIGNALED</b></dt> 
<dd>A completion will be generated in the completion queue for the operation.</dd> 
<dt><b>IBV_SEND_SOLICITED</b></dt> 
<dd>Set the solicited bit in the RDMA packet. This informs the other side to generate a completion event upon receiving the RDMA operation.</dd>
</dl> <h2>CONCURRENCY</h2>
<p>The provider will provide locking to ensure that <i>ibv_wr_start()</i> and <i>ibv_wr_complete()/abort()</i> form a per-QP critical section where no other threads can enter.</p>
<p>If an <i>ibv_td</i> is provided during QP creation then no locking will be performed and it is up to the caller to ensure that only one thread can be within the critical region at a time.</p> <h2>RETURN VALUE</h2>
<p>Applications should use this API in a way that does not create failures. The individual APIs do not return a failure indication to avoid branching.</p>
<p>If a failure is detected during operation, for instance due to an invalid argument, then <i>ibv_wr_complete()</i> will return failure and the entire posting will be aborted.</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre><i>/* create RC QP type and specify the required send opcodes */</i>
qp_init_attr_ex.qp_type = IBV_QPT_RC;
qp_init_attr_ex.comp_mask |= IBV_QP_INIT_ATTR_SEND_OPS_FLAGS;
qp_init_attr_ex.send_ops_flags |= IBV_QP_EX_WITH_RDMA_WRITE;
qp_init_attr_ex.send_ops_flags |= IBV_QP_EX_WITH_RDMA_WRITE_WITH_IMM;
ibv_qp *qp = ibv_create_qp_ex(ctx, qp_init_attr_ex);
ibv_qp_ex *qpx = ibv_qp_to_qp_ex(qp);
ibv_wr_start(qpx);
<i>/* create 1st WRITE WR entry */</i>
qpx-&gt;wr_id = my_wr_id_1;
ibv_wr_rdma_write(qpx, rkey, remote_addr_1);
ibv_wr_set_sge(qpx, lkey, local_addr_1, length_1);
<i>/* create 2nd WRITE_WITH_IMM WR entry */</i>
qpx-&gt;wr_id = my_wr_id_2;
qpx-&gt;wr_flags = IBV_SEND_SIGNALED;
ibv_wr_rdma_write_imm(qpx, rkey, remote_addr_2, htonl(0x1234));
ibv_set_wr_sge(qpx, lkey, local_addr_2, length_2);
<i>/* Begin processing WRs */</i>
ret = ibv_wr_complete(qpx);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_post_send/">ibv_post_send</a></b>(3), <b><a href="/docs/linux/man/3-ibv_create_qp_ex/">ibv_create_qp_ex</a>(3)</b>.</p> <h2>AUTHOR</h2>
<p>Jason Gunthorpe <a href="mailto:jgg@mellanox.com">jgg@mellanox.com</a> Guy Levi <a href="mailto:guyle@mellanox.com">guyle@mellanox.com</a></p>

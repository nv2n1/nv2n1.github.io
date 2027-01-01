---
title: "rdma_join_multicast_ex(3)"
name: "rdma_join_multicast_ex"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_join_multicast_ex/"
description: "rdma_join_multicast_ex – Joins a multicast group with extended options."
---

<p>rdma_join_multicast_ex – Joins a multicast group with extended options.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
int rdma_join_multicast_ex (struct rdma_cm_id *id, struct rdma_cm_join_mc_attr_ex *mc_join_attr, void *context);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>Communication identifier associated with the request.</dd> 
<dt>mc_join_attr</dt> 
<dd>Is an rdma_cm_join_mc_attr_ex struct, as defined in &lt;rdma/rdma_cma.h&gt;.</dd> 
<dt>context</dt> 
<dd>User-defined context associated with the join request.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Joins a multicast group (MCG) with extended options. Currently supporting MC join with a specified join flag.</p>

<pre>struct rdma_cm_join_mc_attr_ex {
uint32_t                comp_mask;      /* Bitwise OR between &quot;rdma_cm_join_mc_attr_mask&quot; enum */
uint32_t                join_flags;     /* Use a single flag from &quot;rdma_cm_mc_join_flags&quot; enum */
struct sockaddr         *addr;          /* Multicast address identifying the group to join */
};</pre>
<p>The supported join flags are:</p>
<p><b>RDMA_MC_JOIN_FLAG_FULLMEMBER</b> - Create multicast group, Send multicast messages to MCG, Receive multicast messages from MCG.</p>
<p><b>RDMA_MC_JOIN_FLAG_SENDONLY_FULLMEMBER</b> - Create multicast group, Send multicast messages to MCG, Don't receive multicast messages from MCG (send-only).</p>
<p>Initiating a MC join as &quot;Send Only Full Member&quot; on InfiniBand requires SM support, otherwise joining will fail.</p>
<p>Initiating a MC join as &quot;Send Only Full Member&quot; on RoCEv2/ETH will not send any IGMP messages unlike a Full Member MC join. When &quot;Send Only Full Member&quot; is used the QP will not be attached to the MCG.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>Before joining a multicast group, the rdma_cm_id must be bound to an RDMA device by calling rdma_bind_addr or rdma_resolve_addr. Use of rdma_resolve_addr requires the local routing tables to resolve the multicast address to an RDMA device, unless a specific source address is provided. The user must call rdma_leave_multicast to leave the multicast group and release any multicast resources. After the join operation completes, if a QP is associated with the rdma_cm_id, it is automatically attached to the multicast group when the multicast event is retrieved by the user. Otherwise, the user is responsible for calling ibv_attach_mcast to bind the QP to the multicast group. The join context is returned to the user through the private_data field in the rdma_cm_event.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_join_multicast/">rdma_join_multicast</a>(3), <a href="/docs/linux/man/3-rdma_leave_multicast/">rdma_leave_multicast</a>(3), <a href="/docs/linux/man/3-rdma_bind_addr/">rdma_bind_addr</a>(3), <a href="/docs/linux/man/3-rdma_resolve_addr/">rdma_resolve_addr</a>(3), <a href="/docs/linux/man/3-rdma_create_qp/">rdma_create_qp</a>(3), <a href="/docs/linux/man/3-rdma_get_cm_event/">rdma_get_cm_event</a>(3)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Alex Vesker &lt;valex@mellanox.com&gt;</dt> 

</dl>

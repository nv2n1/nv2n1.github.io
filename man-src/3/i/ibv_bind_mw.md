---

title: "ibv_bind_mw(3)"
name: "ibv_bind_mw"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_bind_mw/"
description: "ibv_bind_mw – post a request to bind a type 1 memory window to a memory region"
---

<p>ibv_bind_mw – post a request to bind a type 1 memory window to a memory region</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/verbs.h&gt;
int ibv_bind_mw(struct ibv_qp *qp, struct ibv_mw *mw,
                struct ibv_mw_bind *mw_bind);</code></pre><h2>DESCRIPTION</h2>
<p><b>ibv_bind_mw()</b> posts to the queue pair <i>qp</i> a request to bind the memory window <i>mw</i> according to the details in <i>mw_bind.</i></p>
<p>The argument <i>mw_bind</i> is an ibv_mw_bind struct, as defined in &lt;infiniband/verbs.h&gt;.</p>

<pre>struct ibv_mw_bind {
uint64_t                     wr_id;           /* User defined WR ID */
unsigned int                 send_flags;      /* Use ibv_send_flags */
struct ibv_mw_bind_info      bind_info;       /* MW bind information */
}</pre>

<pre>struct ibv_mw_bind_info {
struct ibv_mr                *mr;             /* The MR to bind the MW to */
uint64_t                     addr;            /* The address the MW should start at */
uint64_t                     length;          /* The length (in bytes) the MW should span */
unsigned int                 mw_access_flags; /* Access flags to the MW. Use ibv_access_flags */
};</pre>
<p>The QP Transport Service Type must be either UC, RC or XRC_SEND for bind operations.</p>
<p>The attribute send_flags describes the properties of the WR. It is either 0 or the bitwise OR of one or more of the following flags:</p>
<dl> 
<dt><b>IBV_SEND_FENCE Set the fence indicator.</b></dt> 
 
<dt><b>IBV_SEND_SIGNALED Set the completion notification indicator. Relevant only if QP was created with sq_sig_all=0</b></dt> 

</dl>
<p>The mw_access_flags define the allowed access to the MW after the bind completes successfully. It is either 0 or the bitwise OR of one or more of the following flags:</p>
<dl> 
<dt><b>IBV_ACCESS_REMOTE_WRITE Enable Remote Write Access. Requires local write access to the MR.</b></dt> 
 
<dt><b>IBV_ACCESS_REMOTE_READ Enable Remote Read Access</b></dt> 
 
<dt><b>IBV_ACCESS_REMOTE_ATOMIC Enable Remote Atomic Operation Access (if supported). Requires local write access to the MR.</b></dt> 
 
<dt><b>IBV_ACCESS_ZERO_BASED If set, the address set on the 'remote_addr' field on the WR will be an offset from the MW's start address.</b></dt> 

</dl> <h2>RETURN VALUE</h2>
<p><b>ibv_bind_mw()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason). In case of a success, the R_key of the memory window after the bind is returned in the mw_bind-&gt;mw-&gt;rkey field.</p> <h2>NOTES</h2>
<p>The bind does not complete when the function return - it is merely posted to the QP. The user should keep a copy of the old R_key, and fix the mw structure if the subsequent CQE for the bind operation indicates a failure. The user may safely send the R_key using a send request on the same QP, (based on QP ordering rules: a send after a bind request on the same QP are always ordered), but must not transfer it to the remote in any other manner before reading a successful CQE.</p>
<p>Note that for type 2 MW, one should directly post bind WR to the QP, using ibv_post_send.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_alloc_mw/">ibv_alloc_mw</a></b>(3), <b><a href="/docs/linux/man/3-ibv_post_send/">ibv_post_send</a></b>(3), <b><a href="/docs/linux/man/3-ibv_poll_cq/">ibv_poll_cq</a></b>(3) <b><a href="/docs/linux/man/3-ibv_reg_mr/">ibv_reg_mr</a></b>(3),</p> <h2>AUTHORS</h2>
<dl> 
<dt>Majd Dibbiny &lt;majd@mellanox.com&gt;</dt> 
 
<dt>Yishai Hadas &lt;yishaih@mellanox.com&gt;</dt> 

</dl>

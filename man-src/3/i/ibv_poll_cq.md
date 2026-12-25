---

title: "ibv_poll_cq(3)"
name: "ibv_poll_cq"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_poll_cq/"
description: "ibv_poll_cq – poll a completion queue (CQ)"
---

<p>ibv_poll_cq – poll a completion queue (CQ)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/verbs.h&gt;
int ibv_poll_cq(struct ibv_cq *cq, int num_entries,
                struct ibv_wc *wc);</code></pre><h2>DESCRIPTION</h2>
<p><b>ibv_poll_cq()</b> polls the CQ <i>cq</i> for work completions and returns the first <i>num_entries</i> (or all available completions if the CQ contains fewer than this number) in the array <i>wc.</i> The argument <i>wc</i> is a pointer to an array of ibv_wc structs, as defined in &lt;infiniband/verbs.h&gt;.</p>

<pre>struct ibv_wc {
uint64_t                wr_id;          /* ID of the completed Work Request (WR) */
enum ibv_wc_status      status;         /* Status of the operation */
enum ibv_wc_opcode      opcode;         /* Operation type specified in the completed WR */
uint32_t                vendor_err;     /* Vendor error syndrome */
uint32_t                byte_len;       /* Number of bytes transferred */
union {
__be32                  imm_data;         /* Immediate data (in network byte order) */
uint32_t                invalidated_rkey; /* Local RKey that was invalidated */
};
uint32_t                qp_num;         /* Local QP number of completed WR */
uint32_t                src_qp;         /* Source QP number (remote QP number) of completed WR (valid only for UD QPs) */
unsigned int            wc_flags;       /* Flags of the completed WR */
uint16_t                pkey_index;     /* P_Key index (valid only for GSI QPs) */
uint16_t                slid;           /* Source LID */
uint8_t                 sl;             /* Service Level */
uint8_t                 dlid_path_bits; /* DLID path bits (not applicable for multicast messages) */
};

</pre>
<p>The attribute wc_flags describes the properties of the work completion. It is either 0 or the bitwise OR of one or more of the following flags:</p>
<dl> 
<dt><b>IBV_WC_GRH GRH is present (valid only for UD QPs)</b></dt> 
 
<dt><b>IBV_WC_WITH_IMM Immediate data value is valid</b></dt> 
 
<dt><b>IBV_WC_WITH_INV Invalidated RKey data value is valid (cannot be combined with IBV_WC_WITH_IMM)</b></dt> 
 
<dt><b>IBV_WC_IP_CSUM_OK TCP/UDP checksum over IPv4 and IPv4 header checksum are</b></dt> 
<dd>verified. Valid only when <b>device_cap_flags</b> in device_attr indicates current QP is supported by checksum offload.</dd>
</dl>
<p>Not all <i>wc</i> attributes are always valid. If the completion status is other than <b>IBV_WC_SUCCESS,</b> only the following attributes are valid: wr_id, status, qp_num, and vendor_err.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>ibv_poll_cq()</b> returns a non-negative value equal to the number of completions found. On failure, a negative value is returned.</p> <h2>NOTES</h2>
<p>Each polled completion is removed from the CQ and cannot be returned to it.</p>
<p>The user should consume work completions at a rate that prevents CQ overrun from occurrence. In case of a CQ overrun, the async event <b>IBV_EVENT_CQ_ERR</b> will be triggered, and the CQ cannot be used.</p>
<p>IBV_WC_DRIVER1 will be reported as a response to IBV_WR_DRIVER1 opcode; IBV_WC_DRIVER2/IBV_WC_DRIVER3 will be reported on specific driver operations.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_post_send/">ibv_post_send</a></b>(3), <b><a href="/docs/linux/man/3-ibv_post_recv/">ibv_post_recv</a></b>(3)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Dotan Barak &lt;dotanba@gmail.com&gt;</dt> 

</dl>

---

title: "ibv_modify_qp(3)"
name: "ibv_modify_qp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_modify_qp/"
description: "ibv_modify_qp – modify the attributes of a queue pair (QP)"
---

<p>ibv_modify_qp – modify the attributes of a queue pair (QP)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/verbs.h&gt;
int ibv_modify_qp(struct ibv_qp *qp, struct ibv_qp_attr *attr,
                  int attr_mask);</code></pre><h2>DESCRIPTION</h2>
<p><b>ibv_modify_qp()</b> modifies the attributes of QP <i>qp</i> with the attributes in <i>attr</i> according to the mask <i>attr_mask.</i> The argument <i>attr</i> is an ibv_qp_attr struct, as defined in &lt;infiniband/verbs.h&gt;.</p>

<pre>struct ibv_qp_attr {
enum ibv_qp_state       qp_state;               /* Move the QP to this state */
enum ibv_qp_state       cur_qp_state;           /* Assume this is the current QP state */
enum ibv_mtu            path_mtu;               /* Path MTU (valid only for RC/UC QPs) */
enum ibv_mig_state      path_mig_state;         /* Path migration state (valid if HCA supports APM) */
uint32_t                qkey;                   /* Q_Key for the QP (valid only for UD QPs) */
uint32_t                rq_psn;                 /* PSN for receive queue (valid only for RC/UC QPs) */
uint32_t                sq_psn;                 /* PSN for send queue */
uint32_t                dest_qp_num;            /* Destination QP number (valid only for RC/UC QPs) */
unsigned int            qp_access_flags;        /* Mask of enabled remote access operations (valid only for RC/UC QPs) */
struct ibv_qp_cap       cap;                    /* QP capabilities (valid if HCA supports QP resizing) */
struct ibv_ah_attr      ah_attr;                /* Primary path address vector (valid only for RC/UC QPs) */
struct ibv_ah_attr      alt_ah_attr;            /* Alternate path address vector (valid only for RC/UC QPs) */
uint16_t                pkey_index;             /* Primary P_Key index */
uint16_t                alt_pkey_index;         /* Alternate P_Key index */
uint8_t                 en_sqd_async_notify;    /* Enable SQD.drained async notification (Valid only if qp_state is SQD) */
uint8_t                 sq_draining;            /* Is the QP draining? Irrelevant for ibv_modify_qp() */
uint8_t                 max_rd_atomic;          /* Number of outstanding RDMA reads &amp; atomic operations on the destination QP (valid only for RC QPs) */
uint8_t                 max_dest_rd_atomic;     /* Number of responder resources for handling incoming RDMA reads &amp; atomic operations (valid only for RC QPs) */
uint8_t                 min_rnr_timer;          /* Minimum RNR NAK timer (valid only for RC QPs) */
uint8_t                 port_num;               /* Primary port number */
uint8_t                 timeout;                /* Local ack timeout for primary path (valid only for RC QPs) */
uint8_t                 retry_cnt;              /* Retry count (valid only for RC QPs) */
uint8_t                 rnr_retry;              /* RNR retry (valid only for RC QPs) */
uint8_t                 alt_port_num;           /* Alternate port number */
uint8_t                 alt_timeout;            /* Local ack timeout for alternate path (valid only for RC QPs) */
uint32_t                rate_limit;             /* Rate limit in kbps for packet pacing */
};</pre>
<p>For details on struct ibv_qp_cap see the description of <b>ibv_create_qp().</b> For details on struct ibv_ah_attr see the description of <b>ibv_create_ah().</b></p>
<p>The argument <i>attr_mask</i> specifies the QP attributes to be modified. The argument is either 0 or the bitwise OR of one or more of the following flags:</p>
<dl> 
<dt><b>IBV_QP_STATE Modify qp_state</b></dt> 
 
<dt><b>IBV_QP_CUR_STATE Set cur_qp_state</b></dt> 
 
<dt><b>IBV_QP_EN_SQD_ASYNC_NOTIFY Set en_sqd_async_notify</b></dt> 
 
<dt><b>IBV_QP_ACCESS_FLAGS Set qp_access_flags</b></dt> 
 
<dt><b>IBV_QP_PKEY_INDEX Set pkey_index</b></dt> 
 
<dt><b>IBV_QP_PORT Set port_num</b></dt> 
 
<dt><b>IBV_QP_QKEY Set qkey</b></dt> 
 
<dt><b>IBV_QP_AV Set ah_attr</b></dt> 
 
<dt><b>IBV_QP_PATH_MTU Set path_mtu</b></dt> 
 
<dt><b>IBV_QP_TIMEOUT Set timeout</b></dt> 
 
<dt><b>IBV_QP_RETRY_CNT Set retry_cnt</b></dt> 
 
<dt><b>IBV_QP_RNR_RETRY Set rnr_retry</b></dt> 
 
<dt><b>IBV_QP_RQ_PSN Set rq_psn</b></dt> 
 
<dt><b>IBV_QP_MAX_QP_RD_ATOMIC Set max_rd_atomic</b></dt> 
 
<dt><b>IBV_QP_ALT_PATH Set the alternative path via: alt_ah_attr, alt_pkey_index, alt_port_num, alt_timeout</b></dt> 
 
<dt><b>IBV_QP_MIN_RNR_TIMER Set min_rnr_timer</b></dt> 
 
<dt><b>IBV_QP_SQ_PSN Set sq_psn</b></dt> 
 
<dt><b>IBV_QP_MAX_DEST_RD_ATOMIC Set max_dest_rd_atomic</b></dt> 
 
<dt><b>IBV_QP_PATH_MIG_STATE Set path_mig_state</b></dt> 
 
<dt><b>IBV_QP_CAP Set cap</b></dt> 
 
<dt><b>IBV_QP_DEST_QPN Set dest_qp_num</b></dt> 
 
<dt><b>IBV_QP_RATE_LIMIT Set rate_limit</b></dt> 

</dl> <h2>RETURN VALUE</h2>
<p><b>ibv_modify_qp()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>NOTES</h2>
<p>If any of the modify attributes or the modify mask are invalid, none of the attributes will be modified (including the QP state).</p>
<p>Not all devices support resizing QPs. To check if a device supports it, check if the <b>IBV_DEVICE_RESIZE_MAX_WR</b> bit is set in the device capabilities flags.</p>
<p>Not all devices support alternate paths. To check if a device supports it, check if the <b>IBV_DEVICE_AUTO_PATH_MIG</b> bit is set in the device capabilities flags.</p>
<p>The following tables indicate for each QP Transport Service Type, the minimum list of attributes that must be changed upon transitioning QP state from: Reset --&gt; Init --&gt; RTR --&gt; RTS.</p>

<pre>For QP Transport Service Type <b> IBV_QPT_UD</b>:

Next state     Required attributes
----------     ----------------------------------------
Init <b>          IBV_QP_STATE, IBV_QP_PKEY_INDEX, IBV_QP_PORT, </b>
     <b>          IBV_QP_QKEY </b>
RTR  <b>          IBV_QP_STATE </b>
RTS  <b>          IBV_QP_STATE, IBV_QP_SQ_PSN </b></pre>

<pre>For QP Transport Service Type <b> IBV_QPT_UC</b>:

Next state     Required attributes
----------     ----------------------------------------
Init <b>          IBV_QP_STATE, IBV_QP_PKEY_INDEX, IBV_QP_PORT, </b>
     <b>          IBV_QP_ACCESS_FLAGS </b>
RTR  <b>          IBV_QP_STATE, IBV_QP_AV, IBV_QP_PATH_MTU, </b>
     <b>          IBV_QP_DEST_QPN, IBV_QP_RQ_PSN </b>
RTS  <b>          IBV_QP_STATE, IBV_QP_SQ_PSN </b></pre>

<pre>For QP Transport Service Type <b> IBV_QPT_RC</b>:

Next state     Required attributes
----------     ----------------------------------------
Init <b>          IBV_QP_STATE, IBV_QP_PKEY_INDEX, IBV_QP_PORT, </b>
     <b>          IBV_QP_ACCESS_FLAGS </b>
RTR  <b>          IBV_QP_STATE, IBV_QP_AV, IBV_QP_PATH_MTU, </b>
     <b>          IBV_QP_DEST_QPN, IBV_QP_RQ_PSN, </b>
     <b>          IBV_QP_MAX_DEST_RD_ATOMIC, IBV_QP_MIN_RNR_TIMER </b>
RTS  <b>          IBV_QP_STATE, IBV_QP_SQ_PSN, IBV_QP_MAX_QP_RD_ATOMIC, </b>
     <b>          IBV_QP_RETRY_CNT, IBV_QP_RNR_RETRY, IBV_QP_TIMEOUT </b></pre>

<pre>For QP Transport Service Type <b> IBV_QPT_RAW_PACKET</b>:

Next state     Required attributes
----------     ----------------------------------------
Init <b>          IBV_QP_STATE, IBV_QP_PORT</b>
RTR  <b>          IBV_QP_STATE</b>
RTS  <b>          IBV_QP_STATE</b></pre>
<p>If port flag IBV_QPF_GRH_REQUIRED is set then ah_attr and alt_ah_attr must be passed with definition of 'struct ibv_ah_attr { .is_global = 1; .grh = {...}; }'.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_create_qp/">ibv_create_qp</a></b>(3), <b><a href="/docs/linux/man/3-ibv_destroy_qp/">ibv_destroy_qp</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_qp/">ibv_query_qp</a></b>(3), <b><a href="/docs/linux/man/3-ibv_create_ah/">ibv_create_ah</a></b>(3)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Dotan Barak &lt;dotanba@gmail.com&gt;</dt> 

</dl>

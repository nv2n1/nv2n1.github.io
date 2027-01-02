---
title: "rte_pdcp_t_reordering_expiry_handle(3)"
name: "rte_pdcp_t_reordering_expiry_handle"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pdcp_t_reordering_expiry_handle/"
description: "rte_pdcp.h"
---

<p>rte_pdcp.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compat.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_mempool.h&gt;
#include &lt;rte_pdcp_hdr.h&gt;
#include &lt;rte_security.h&gt;
#include &lt;rte_pdcp_group.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pdcp_entity struct rte_pdcp_t_reordering struct rte_pdcp_entity_conf</p><h3>Typedefs</h3><pre><code>typedef void(* rte_pdcp_t_reordering_start_cb_t) (void *timer, void *args)
typedef void(* rte_pdcp_t_reordering_stop_cb_t) (void *timer, void *args)</code></pre><h3>Functions</h3><pre><code>__rte_experimental struct rte_pdcp_entity * rte_pdcp_entity_establish (const struct rte_pdcp_entity_conf *conf)
__rte_experimental int rte_pdcp_entity_release (struct rte_pdcp_entity *pdcp_entity, struct rte_mbuf *out_mb[])
__rte_experimental int rte_pdcp_entity_suspend (struct rte_pdcp_entity *pdcp_entity, struct rte_mbuf *out_mb[])
__rte_experimental struct rte_mbuf * rte_pdcp_control_pdu_create (struct rte_pdcp_entity *pdcp_entity, enum rte_pdcp_ctrl_pdu_type type)
static __rte_experimental uint16_t rte_pdcp_pkt_pre_process (const struct rte_pdcp_entity *entity, struct rte_mbuf *mb[], struct rte_crypto_op *cop[], uint16_t num, uint16_t *nb_err)
static __rte_experimental uint16_t rte_pdcp_pkt_post_process (const struct rte_pdcp_entity *entity, struct rte_mbuf *in_mb[], struct rte_mbuf *out_mb[], uint16_t num, uint16_t *nb_err)
__rte_experimental uint16_t rte_pdcp_t_reordering_expiry_handle (const struct rte_pdcp_entity *entity, struct rte_mbuf *out_mb[])</code></pre><h2>Detailed Description</h2>
<p>RTE PDCP support.</p>

<p>A framework for PDCP protocol processing.</p>
<p>Definition in file <b>rte_pdcp.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* rte_pdcp_t_reordering_start_cb_t) (void *timer, void *args)</h3>
<p>Callback function type for t-Reordering timer start, set during PDCP entity establish. This callback is invoked by PDCP library, during t-Reordering timer start event. Only one t-Reordering per receiving PDCP entity would be running at a given time.</p>

<p><b>See also</b></p>
<p>struct rte_pdcp_timer</p>
<p><b>rte_pdcp_entity_establish()</b></p> <p><b>Parameters</b></p>
<p><i>timer</i> Pointer to timer.
<br/>
<i>args</i> Pointer to timer arguments.</p>
<p>Definition at line <b>80</b> of file <b>rte_pdcp.h</b>.</p> <h3><b>typedef</b> void(* rte_pdcp_t_reordering_stop_cb_t) (void *timer, void *args)</h3>
<p>Callback function type for t-Reordering timer stop, set during PDCP entity establish. This callback will be invoked by PDCP library, during t-Reordering timer stop event.</p>

<p><b>See also</b></p>
<p>struct rte_pdcp_timer</p>
<p><b>rte_pdcp_entity_establish()</b></p> <p><b>Parameters</b></p>
<p><i>timer</i> Pointer to timer.
<br/>
<i>args</i> Pointer to timer arguments.</p>
<p>Definition at line <b>94</b> of file <b>rte_pdcp.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental struct <b>rte_pdcp_entity</b> * rte_pdcp_entity_establish (const struct <b>rte_pdcp_entity_conf</b> * conf)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>5.1.1 PDCP entity establishment</p>

<p>Establish PDCP entity based on provided input configuration.</p>

<p><b>Parameters</b></p>
<p><i>conf</i> Parameters to be used for initializing PDCP entity object.</p>
<p><b>Returns</b></p> <ul> <li>Valid handle if success</li> <li>NULL in case of failure. rte_errno will be set to error code.</li>
</ul> <h3>__rte_experimental int rte_pdcp_entity_release (struct <b>rte_pdcp_entity</b> * pdcp_entity, struct <b>rte_mbuf</b> * out_mb[])</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>5.1.3 PDCP entity release</p>

<p>Release PDCP entity.</p>

<p>For UL/transmitting PDCP entity, all stored PDCP SDUs would be dropped. For DL/receiving PDCP entity, the stored PDCP SDUs would be returned in <i>out_mb</i> buffer. The buffer should be large enough to hold all cached packets in the entity.</p>

<p>Entity release would result in freeing all memory associated with the PDCP entity as well as any crypto/security sessions created.</p>

<p><b>Parameters</b></p>
<p><i>pdcp_entity</i> Pointer to the PDCP entity to be released.
<br/>
<i>out_mb</i> The address of an array that can hold up to <i></i><b>rte_pdcp_entity.max_pkt_cache</b><i></i><b> pointers to </b><i></i><b>rte_mbuf</b><i></i><b> structures.</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success and no cached packets to return</li> <li>&gt;0: Success and the number of packets returned in out_mb</li> <li>&lt;0: Error code in case of failures</li>
</ul> <h3>__rte_experimental int rte_pdcp_entity_suspend (struct <b>rte_pdcp_entity</b> * pdcp_entity, struct <b>rte_mbuf</b> * out_mb[])</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>5.1.4 PDCP entity suspend</p>

<p>Suspend PDCP entity.</p>

<p>For DL/receiving PDCP entity, the stored PDCP SDUs would be returned in <i>out_mb</i> buffer. The buffer should be large enough to hold all cached packets in the entity.</p>

<p>For UL/transmitting PDCP entity, <i>out_mb</i> buffer would be unused.</p>

<p><b>Parameters</b></p>
<p><i>pdcp_entity</i> Pointer to the PDCP entity to be suspended.
<br/>
<i>out_mb</i> The address of an array that can hold up to <i></i><b>rte_pdcp_entity.max_pkt_cache</b><i></i><b> pointers to </b><i></i><b>rte_mbuf</b><i></i><b> structures.</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success and no cached packets to return.</li> <li>&gt;0: Success and the number of packets returned in out_mb.</li> <li>&lt;0: Error code in case of failures.</li>
</ul> <h3>__rte_experimental struct <b>rte_mbuf</b> * rte_pdcp_control_pdu_create (struct <b>rte_pdcp_entity</b> * pdcp_entity, enum <b>rte_pdcp_ctrl_pdu_type</b> type)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Create control PDU packet of the type specified. The control PDU packet would be allocated from <i></i><b>rte_pdcp_entity_conf.ctrl_pdu_pool</b><i></i><b> by lib PDCP.</b></p>

<p><b>Parameters</b></p>
<p><i>pdcp_entity</i> Pointer to the PDCP entity for which the control PDU need to be generated.
<br/>
<i>type</i> Type of control PDU to be generated.</p>
<p><b>Returns</b></p> <ul> <li>Control PDU generated, in case of success.</li> <li>NULL in case of failure. rte_errno will be set to error code.</li>
</ul> <h3>__rte_experimental uint16_t rte_pdcp_pkt_pre_process (const struct <b>rte_pdcp_entity</b> * entity, struct <b>rte_mbuf</b> * mb[], struct <b>rte_crypto_op</b> * cop[], uint16_t num, uint16_t * nb_err) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>For input mbufs and given PDCP entity pre-process the mbufs and prepare crypto ops that can be enqueued to the cryptodev associated with given session. Only error packets would be moved returned in the input buffer, <i>mb</i>, and it is the responsibility of the application to free the same.</p>

<p><b>Parameters</b></p>
<p><i>entity</i> Pointer to the <i></i><b>rte_pdcp_entity</b><i></i><b> object the packets belong to.</b>
<br/>
<i>mb</i> The address of an array of <i>num</i> pointers to <i></i><b>rte_mbuf</b><i></i><b> structures which contain the input packets. Any error packets would be returned in the same buffer.</b>
<br/>
<i>cop</i> The address of an array that can hold up to <i>num</i> pointers to <i></i><b>rte_crypto_op</b><i></i><b> structures. Crypto ops would be allocated by </b><b>rte_pdcp_pkt_pre_process</b><b> API.</b>
<br/>
<i>num</i> The maximum number of packets to process.
<br/>
<i>nb_err</i> Pointer to return the number of error packets returned in <i>mb</i>.</p>
<p><b>Returns</b></p>
<p>Count of crypto_ops prepared.</p>
<p>Definition at line <b>289</b> of file <b>rte_pdcp.h</b>.</p> <h3>__rte_experimental uint16_t rte_pdcp_pkt_post_process (const struct <b>rte_pdcp_entity</b> * entity, struct <b>rte_mbuf</b> * in_mb[], struct <b>rte_mbuf</b> * out_mb[], uint16_t num, uint16_t * nb_err) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>For input mbufs and given PDCP entity, perform PDCP post-processing of the mbufs.</p>

<p>Input mbufs are the ones retrieved from rte_crypto_ops dequeued from cryptodev and grouped by <i></i><b>rte_pdcp_pkt_crypto_group()</b><i></i><b>.</b></p>

<p>The post-processed packets would be returned in the <i>out_mb</i> buffer. The resultant mbufs would be grouped into success packets and error packets. Error packets would be grouped in the end of the array and it is the responsibility of the application to handle the same.</p>

<p>When in-order delivery is enabled, PDCP entity may buffer packets and would deliver packets only when all prior packets have been post-processed. That would result in returning more/less packets than enqueued.</p>

<p><b>Parameters</b></p>
<p><i>entity</i> Pointer to the <i></i><b>rte_pdcp_entity</b><i></i><b> object the packets belong to.</b>
<br/>
<i>in_mb</i> The address of an array of <i>num</i> pointers to <i></i><b>rte_mbuf</b><i></i><b> structures.</b>
<br/>
<i>out_mb</i> The address of an array that can hold up to <i></i><b>rte_pdcp_entity.max_pkt_cache</b><i></i><b> pointers to </b><i></i><b>rte_mbuf</b><i></i><b> structures to output packets after PDCP post-processing.</b>
<br/>
<i>num</i> The maximum number of packets to process.
<br/>
<i>nb_err</i> The number of error packets returned in <i>out_mb</i> buffer.</p>
<p><b>Returns</b></p>
<p>Count of packets returned in <i>out_mb</i> buffer.</p>
<p>Definition at line <b>330</b> of file <b>rte_pdcp.h</b>.</p> <h3>__rte_experimental uint16_t rte_pdcp_t_reordering_expiry_handle (const struct <b>rte_pdcp_entity</b> * entity, struct <b>rte_mbuf</b> * out_mb[])</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>5.2.2.2 Actions when a t-Reordering expires</p>

<p>When t-Reordering timer expires, PDCP is required to slide the reception window by updating state variables such as RX_REORD &amp; RX_DELIV. PDCP would need to deliver some of the buffered packets based on the state variables and conditions described.</p>

<p>The expiry handle need to be invoked by the application when t-Reordering timer expires. In addition to returning buffered packets, it may also restart timer based on the state variables.</p>

<p><b>Parameters</b></p>
<p><i>entity</i> Pointer to the <i></i><b>rte_pdcp_entity</b><i></i><b> for which the timer expired.</b>
<br/>
<i>out_mb</i> The address of an array that can hold up to <i></i><b>rte_pdcp_entity.max_pkt_cache</b><i></i><b> pointers to </b><i></i><b>rte_mbuf</b><i></i><b> structures. Used to return buffered packets that are expired.</b></p>
<p><b>Returns</b></p>
<p>Number of packets returned in <i>out_mb</i> buffer.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_ipsec_pkt_crypto_prepare_stateless(3)"
name: "rte_ipsec_pkt_crypto_prepare_stateless"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ipsec_pkt_crypto_prepare_stateless/"
description: "rte_ipsec.h"
---

<p>rte_ipsec.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ipsec_sa.h&gt;
#include &lt;rte_mbuf.h&gt;
#include &lt;rte_ipsec_group.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_ipsec_state struct rte_ipsec_sa_pkt_func struct rte_ipsec_session</p><h3>Functions</h3><pre><code>int rte_ipsec_session_prepare (struct rte_ipsec_session *ss)
static uint16_t rte_ipsec_pkt_crypto_prepare (const struct rte_ipsec_session *ss, struct rte_mbuf *mb[], struct rte_crypto_op *cop[], uint16_t num)
static __rte_experimental uint16_t rte_ipsec_pkt_crypto_prepare_stateless (const struct rte_ipsec_session *ss, struct rte_mbuf *mb[], struct rte_crypto_op *cop[], uint16_t num, struct rte_ipsec_state *state)
static __rte_experimental uint16_t rte_ipsec_pkt_cpu_prepare_stateless (const struct rte_ipsec_session *ss, struct rte_mbuf *mb[], uint16_t num, struct rte_ipsec_state *state)
static uint16_t rte_ipsec_pkt_process (const struct rte_ipsec_session *ss, struct rte_mbuf *mb[], uint16_t num)
int rte_ipsec_telemetry_sa_add (const struct rte_ipsec_sa *sa)
void rte_ipsec_telemetry_sa_del (const struct rte_ipsec_sa *sa)</code></pre><h2>Detailed Description</h2>
<p>RTE IPsec support.</p>

<p>librte_ipsec provides a framework for data-path IPsec protocol processing (ESP/AH).</p>
<p>Definition in file <b>rte_ipsec.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_ipsec_session_prepare (struct <b>rte_ipsec_session</b> * ss)</h3>
<p>Checks that inside given <b>rte_ipsec_session</b> crypto/security fields are filled correctly and setups function pointers based on these values. Expects that all fields except IPsec processing function pointers (<i>pkt_func</i>) will be filled correctly by caller.</p>
<p><b>Parameters</b></p>
<p><i>ss</i> Pointer to the <i></i><b>rte_ipsec_session</b><i></i><b> object</b></p>
<p><b>Returns</b></p> <ul> <li>Zero if operation completed successfully.</li> <li>-EINVAL if the parameters are invalid.</li>
</ul> <h3>uint16_t rte_ipsec_pkt_crypto_prepare (const struct <b>rte_ipsec_session</b> * ss, struct <b>rte_mbuf</b> * mb[], struct <b>rte_crypto_op</b> * cop[], uint16_t num) [inline], [static]</h3>
<p>For input mbufs and given IPsec session prepare crypto ops that can be enqueued into the cryptodev associated with given session. expects that for each input packet:</p>
<dl> 
<dt>•</dt> 
<dd>l2_len, l3_len are setup correctly Note that erroneous mbufs are not freed by the function, but are placed beyond last valid mbuf in the <i>mb</i> array. It is a user responsibility to handle them further.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>ss</i> Pointer to the <i></i><b>rte_ipsec_session</b><i></i><b> object the packets belong to.</b>
<br/>
<i>mb</i> The address of an array of <i>num</i> pointers to <i></i><b>rte_mbuf</b><i></i><b> structures which contain the input packets.</b>
<br/>
<i>cop</i> The address of an array of <i>num</i> pointers to the output <i></i><b>rte_crypto_op</b><i></i><b> structures.</b>
<br/>
<i>num</i> The maximum number of packets to process.</p>
<p><b>Returns</b></p>
<p>Number of successfully processed packets, with error code set in rte_errno.</p>
<p>Definition at line <b>138</b> of file <b>rte_ipsec.h</b>.</p> <h3>__rte_experimental uint16_t rte_ipsec_pkt_crypto_prepare_stateless (const struct <b>rte_ipsec_session</b> * ss, struct <b>rte_mbuf</b> * mb[], struct <b>rte_crypto_op</b> * cop[], uint16_t num, struct <b>rte_ipsec_state</b> * state) [inline], [static]</h3>
<p>Same as <i>rte_ipsec_pkt_crypto_prepare</i>, but processing is done based on IPsec state provided by the 'state' parameter. Internal IPsec state won't be updated when this API is called.</p>

<p>For input mbufs and given IPsec session prepare crypto ops that can be enqueued into the cryptodev associated with given session. expects that for each input packet:</p>
<dl> 
<dt>•</dt> 
<dd>l2_len, l3_len are setup correctly Note that erroneous mbufs are not freed by the function, but are placed beyond last valid mbuf in the <i>mb</i> array. It is a user responsibility to handle them further.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>ss</i> Pointer to the <i></i><b>rte_ipsec_session</b><i></i><b> object the packets belong to.</b>
<br/>
<i>mb</i> The address of an array of <i>num</i> pointers to <i></i><b>rte_mbuf</b><i></i><b> structures which contain the input packets.</b>
<br/>
<i>cop</i> The address of an array of <i>num</i> pointers to the output <i></i><b>rte_crypto_op</b><i></i><b> structures.</b>
<br/>
<i>num</i> The maximum number of packets to process.
<br/>
<i>state</i> The IPsec state to be used for processing current batch of packets.</p>
<p><b>Returns</b></p>
<p>Number of successfully processed packets, with error code set in rte_errno.</p>
<p>Definition at line <b>180</b> of file <b>rte_ipsec.h</b>.</p> <h3>__rte_experimental uint16_t rte_ipsec_pkt_cpu_prepare_stateless (const struct <b>rte_ipsec_session</b> * ss, struct <b>rte_mbuf</b> * mb[], uint16_t num, struct <b>rte_ipsec_state</b> * state) [inline], [static]</h3>
<p>Same as <i>rte_ipsec_pkt_crypto_prepare_stateless</i>, but processing is done in synchronous mode.</p>

<p><b>Parameters</b></p>
<p><i>ss</i> Pointer to the <i></i><b>rte_ipsec_session</b><i></i><b> object the packets belong to.</b>
<br/>
<i>mb</i> The address of an array of <i>num</i> pointers to <i></i><b>rte_mbuf</b><i></i><b> structures which contain the input packets.</b>
<br/>
<i>num</i> The maximum number of packets to process.
<br/>
<i>state</i> The IPsec state to be used for processing current batch of packets.</p>
<p><b>Returns</b></p>
<p>Number of successfully processed packets, with error code set in rte_errno.</p>
<p>Definition at line <b>205</b> of file <b>rte_ipsec.h</b>.</p> <h3>uint16_t rte_ipsec_pkt_process (const struct <b>rte_ipsec_session</b> * ss, struct <b>rte_mbuf</b> * mb[], uint16_t num) [inline], [static]</h3>
<p>Finalise processing of packets after crypto-dev finished with them or process packets that are subjects to inline IPsec offload. Expects that for each input packet:</p>
<dl> 
<dt>•</dt> 
<dd>l2_len, l3_len are setup correctly Output mbufs will be: inbound - decrypted &amp; authenticated, ESP(AH) related headers removed, <i>l2_len</i> and <i>l3_len</i> fields are updated. outbound - appropriate mbuf fields (ol_flags, tx_offloads, etc.) properly setup, if necessary - IP headers updated, ESP(AH) fields added, Note that erroneous mbufs are not freed by the function, but are placed beyond last valid mbuf in the <i>mb</i> array. It is a user responsibility to handle them further.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>ss</i> Pointer to the <i></i><b>rte_ipsec_session</b><i></i><b> object the packets belong to.</b>
<br/>
<i>mb</i> The address of an array of <i>num</i> pointers to <i></i><b>rte_mbuf</b><i></i><b> structures which contain the input packets.</b>
<br/>
<i>num</i> The maximum number of packets to process.</p>
<p><b>Returns</b></p>
<p>Number of successfully processed packets, with error code set in rte_errno.</p>
<p>Definition at line <b>235</b> of file <b>rte_ipsec.h</b>.</p> <h3>int rte_ipsec_telemetry_sa_add (const struct rte_ipsec_sa * sa)</h3>
<p>Enable per SA telemetry for a specific SA. Note that this function is not thread safe</p>
<p><b>Parameters</b></p>
<p><i>sa</i> Pointer to the <i>rte_ipsec_sa</i> object that will have telemetry enabled.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise.</p> <h3>void rte_ipsec_telemetry_sa_del (const struct rte_ipsec_sa * sa)</h3>
<p>Disable per SA telemetry for a specific SA. Note that this function is not thread safe</p>
<p><b>Parameters</b></p>
<p><i>sa</i> Pointer to the <i>rte_ipsec_sa</i> object that will have telemetry disabled.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

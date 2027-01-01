---
title: "RTE_IPSEC_SAFLAG_SQN_ATOM(3)"
name: "rte_ipsec_saflag_sqn_atom"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ipsec_saflag_sqn_atom/"
description: "rte_ipsec_sa.h"
---

<p>rte_ipsec_sa.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_cryptodev.h&gt;
#include &lt;rte_security.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_ipsec_sa_prm</p><h3>Macros</h3><pre><code>#define RTE_IPSEC_SAFLAG_SQN_ATOM (1ULL &lt;&lt; 0)</code></pre><h3>Enumerations</h3><p>enum</p><h3>Functions</h3><pre><code>uint64_t rte_ipsec_sa_type (const struct rte_ipsec_sa *sa)
int rte_ipsec_sa_size (const struct rte_ipsec_sa_prm *prm)
int rte_ipsec_sa_init (struct rte_ipsec_sa *sa, const struct rte_ipsec_sa_prm *prm, uint32_t size)
void rte_ipsec_sa_fini (struct rte_ipsec_sa *sa)</code></pre><h2>Detailed Description</h2>
<p>Defines API to manage IPsec Security Association (SA) objects.</p>
<p>Definition in file <b>rte_ipsec_sa.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_IPSEC_SAFLAG_SQN_ATOM (1ULL &lt;&lt; 0)</h3>
<p>Indicates that SA will(/will not) need an 'atomic' access to sequence number and replay window. 'atomic' here means: functions:</p>
<ul> <li>rte_ipsec_pkt_crypto_prepare</li> <li>rte_ipsec_pkt_process can be safely used in MT environment, as long as the user can guarantee that they obey multiple readers/single writer model for SQN+replay_window operations. To be more specific: for outbound SA there are no restrictions. for inbound SA the caller has to guarantee that at any given moment only one thread is executing <b>rte_ipsec_pkt_process()</b> for given SA. Note that it is caller responsibility to maintain correct order of packets to be processed. In other words - it is a caller responsibility to serialize process() invocations.</li>
</ul>
<p>Definition at line <b>70</b> of file <b>rte_ipsec_sa.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>anonymous enum</h3>
<p>SA type is an 64-bit value that contain the following information:</p>
<ul> <li>IP version (IPv4/IPv6)</li> <li>IPsec proto (ESP/AH)</li> <li>inbound/outbound</li> <li>mode (TRANSPORT/TUNNEL)</li> <li>for TUNNEL outer IP version (IPv4/IPv6)</li> <li>are SA SQN operations 'atomic'</li> <li>ESN enabled/disabled</li> <li>NAT-T UDP encapsulated (TUNNEL mode only) ...</li>
</ul>
<p>Definition at line <b>85</b> of file <b>rte_ipsec_sa.h</b>.</p> <h2>Function Documentation</h2> <h3>uint64_t rte_ipsec_sa_type (const struct rte_ipsec_sa * sa)</h3>
<p>get type of given SA</p>
<p><b>Returns</b></p>
<p>SA type value.</p> <h3>int rte_ipsec_sa_size (const struct <b>rte_ipsec_sa_prm</b> * prm)</h3>
<p>Calculate required SA size based on provided input parameters.</p>
<p><b>Parameters</b></p>
<p><i>prm</i> Parameters that will be used to initialise SA object.</p>
<p><b>Returns</b></p> <ul> <li>Actual size required for SA with given parameters.</li> <li>-EINVAL if the parameters are invalid.</li>
</ul> <h3>int rte_ipsec_sa_init (struct rte_ipsec_sa * sa, const struct <b>rte_ipsec_sa_prm</b> * prm, uint32_t size)</h3>
<p>initialise SA based on provided input parameters.</p>
<p><b>Parameters</b></p>
<p><i>sa</i> SA object to initialise.
<br/>
<i>prm</i> Parameters used to initialise given SA object.
<br/>
<i>size</i> size of the provided buffer for SA.</p>
<p><b>Returns</b></p> <ul> <li>Actual size of SA object if operation completed successfully.</li> <li>-EINVAL if the parameters are invalid.</li> <li>-ENOSPC if the size of the provided buffer is not big enough.</li>
</ul> <h3>void rte_ipsec_sa_fini (struct rte_ipsec_sa * sa)</h3>
<p>cleanup SA</p>
<p><b>Parameters</b></p>
<p><i>sa</i> Pointer to SA object to de-initialize.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_security_driver.h(3)"
name: "rte_security_driver-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_driver-h/"
description: "rte_security_driver.h"
---

<p>rte_security_driver.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compat.h&gt;
#include 'rte_security.h'</code></pre><h3>Data Structures</h3><p>struct rte_security_ctx struct rte_security_ops</p><h3>Macros</h3><pre><code>#define SECURITY_GET_SESS_PRIV(s)</code></pre><h3>Typedefs</h3><pre><code>typedef int(* security_session_create_t) (void *device, struct rte_security_session_conf *conf, struct rte_security_session *sess)
typedef int(* security_session_destroy_t) (void *device, struct rte_security_session *sess)
typedef int(* security_session_update_t) (void *device, struct rte_security_session *sess, struct rte_security_session_conf *conf)
typedef int(* security_macsec_sc_create_t) (void *device, struct rte_security_macsec_sc *conf)
typedef int(* security_macsec_sc_destroy_t) (void *device, uint16_t sc_id, enum rte_security_macsec_direction dir)
typedef int(* security_macsec_sa_create_t) (void *device, struct rte_security_macsec_sa *conf)
typedef int(* security_macsec_sa_destroy_t) (void *device, uint16_t sa_id, enum rte_security_macsec_direction dir)
typedef unsigned int(* security_session_get_size) (void *device)
typedef int(* security_session_stats_get_t) (void *device, struct rte_security_session *sess, struct rte_security_stats *stats)
typedef int(* security_macsec_sc_stats_get_t) (void *device, uint16_t sc_id, enum rte_security_macsec_direction dir, struct rte_security_macsec_sc_stats *stats)
typedef int(* security_macsec_sa_stats_get_t) (void *device, uint16_t sa_id, enum rte_security_macsec_direction dir, struct rte_security_macsec_sa_stats *stats)
typedef int(* security_set_pkt_metadata_t) (void *device, struct rte_security_session *sess, struct rte_mbuf *mb, void *params)
typedef const struct rte_security_capability *(* security_capabilities_get_t) (void *device)
typedef int(* security_rx_inject_configure) (void *device, uint16_t port_id, bool enable)
typedef uint16_t(* security_inb_pkt_rx_inject) (void *device, struct rte_mbuf **pkts, struct rte_security_session **sess, uint16_t nb_pkts)</code></pre><h2>Detailed Description</h2>
<p>RTE Security Common Definitions</p>
<p>Definition in file <b>rte_security_driver.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define SECURITY_GET_SESS_PRIV( s)</h3>
<p><b>Value:</b></p>
<pre>    ((void *)(((struct rte_security_session *)s)-&gt;driver_priv_data))</pre>

<p>Helper macro to get driver private data</p>
<p>Definition at line <b>66</b> of file <b>rte_security_driver.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* security_session_create_t) (void *device, struct <b>rte_security_session_conf</b> *conf, struct rte_security_session *sess)</h3>
<p>Configure a security session on a device.</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer
<br/>
<i>conf</i> Security session configuration
<br/>
<i>sess</i> Pointer to Security private session structure</p>
<p><b>Returns</b></p> <ul> <li>Returns 0 if private session structure have been created successfully.</li> <li>Returns -EINVAL if input parameters are invalid.</li> <li>Returns -ENOTSUP if crypto device does not support the crypto transform.</li>
</ul> <p>Definition at line <b>83</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> int(* security_session_destroy_t) (void *device, struct rte_security_session *sess)</h3>
<p>Free driver private session data.</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer
<br/>
<i>sess</i> Security session structure</p>
<p>Definition at line <b>93</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> int(* security_session_update_t) (void *device, struct rte_security_session *sess, struct <b>rte_security_session_conf</b> *conf)</h3>
<p>Update driver private session data.</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer
<br/>
<i>sess</i> Pointer to Security private session structure
<br/>
<i>conf</i> Security session configuration</p>
<p><b>Returns</b></p> <ul> <li>Returns 0 if private session structure have been updated successfully.</li> <li>Returns -EINVAL if input parameters are invalid.</li> <li>Returns -ENOTSUP if crypto device does not support the crypto transform.</li>
</ul> <p>Definition at line <b>108</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> int(* security_macsec_sc_create_t) (void *device, struct <b>rte_security_macsec_sc</b> *conf)</h3>
<p>Configure a MACsec secure channel (SC) on a device.</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer
<br/>
<i>conf</i> MACsec SC configuration params</p>
<p><b>Returns</b></p> <ul> <li>positive sc_id if SC is created successfully.</li> <li>-EINVAL if input parameters are invalid.</li> <li>-ENOTSUP if device does not support MACsec.</li> <li>-ENOMEM if the SC cannot be created.</li>
</ul> <p>Definition at line <b>124</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> int(* security_macsec_sc_destroy_t) (void *device, uint16_t sc_id, enum <b>rte_security_macsec_direction</b> dir)</h3>
<p>Free MACsec secure channel (SC).</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer
<br/>
<i>sc_id</i> MACsec SC ID
<br/>
<i>dir</i> Direction of SC</p>
<p>Definition at line <b>133</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> int(* security_macsec_sa_create_t) (void *device, struct <b>rte_security_macsec_sa</b> *conf)</h3>
<p>Configure a MACsec security Association (SA) on a device.</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer
<br/>
<i>conf</i> MACsec SA configuration params</p>
<p><b>Returns</b></p> <ul> <li>positive sa_id if SA is created successfully.</li> <li>-EINVAL if input parameters are invalid.</li> <li>-ENOTSUP if device does not support MACsec.</li> <li>-ENOMEM if the SA cannot be created.</li>
</ul> <p>Definition at line <b>148</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> int(* security_macsec_sa_destroy_t) (void *device, uint16_t sa_id, enum <b>rte_security_macsec_direction</b> dir)</h3>
<p>Free MACsec security association (SA).</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer
<br/>
<i>sa_id</i> MACsec SA ID
<br/>
<i>dir</i> Direction of SA</p>
<p>Definition at line <b>157</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> unsigned int(* security_session_get_size) (void *device)</h3>
<p>Get the size of a security session</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer</p>
<p><b>Returns</b></p> <ul> <li>On success returns the size of the session structure for device</li> <li>On failure returns 0</li>
</ul> <p>Definition at line <b>169</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> int(* security_session_stats_get_t) (void *device, struct rte_security_session *sess, struct rte_security_stats *stats)</h3>
<p>Get stats from the PMD.</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer
<br/>
<i>sess</i> Pointer to Security private session structure
<br/>
<i>stats</i> Security stats of the driver</p>
<p><b>Returns</b></p> <ul> <li>Returns 0 if private session structure have been updated successfully.</li> <li>Returns -EINVAL if session parameters are invalid.</li>
</ul> <p>Definition at line <b>182</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> int(* security_macsec_sc_stats_get_t) (void *device, uint16_t sc_id, enum <b>rte_security_macsec_direction</b> dir, struct rte_security_macsec_sc_stats *stats)</h3>
<p>Get MACsec secure channel stats from the PMD.</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer
<br/>
<i>sc_id</i> secure channel ID created by <b>rte_security_macsec_sc_create()</b>
<br/>
<i>dir</i> direction of SC
<br/>
<i>stats</i> SC stats of the driver</p>
<p><b>Returns</b></p> <ul> <li>0 if success.</li> <li>-EINVAL if sc_id or device is invalid.</li>
</ul> <p>Definition at line <b>198</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> int(* security_macsec_sa_stats_get_t) (void *device, uint16_t sa_id, enum <b>rte_security_macsec_direction</b> dir, struct rte_security_macsec_sa_stats *stats)</h3>
<p>Get MACsec SA stats from the PMD.</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer
<br/>
<i>sa_id</i> secure channel ID created by <b>rte_security_macsec_sc_create()</b>
<br/>
<i>dir</i> direction of SA
<br/>
<i>stats</i> SC stats of the driver</p>
<p><b>Returns</b></p> <ul> <li>0 if success.</li> <li>-EINVAL if sa_id or device is invalid.</li>
</ul> <p>Definition at line <b>214</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> int(* security_set_pkt_metadata_t) (void *device, struct rte_security_session *sess, struct <b>rte_mbuf</b> *mb, void *params)</h3>
<p>Update the mbuf with provided metadata.</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer
<br/>
<i>sess</i> Security session structure
<br/>
<i>mb</i> Packet buffer
<br/>
<i>params</i> Metadata</p>
<p><b>Returns</b></p> <ul> <li>Returns 0 if metadata updated successfully.</li> <li>Returns -ve value for errors.</li>
</ul> <p>Definition at line <b>243</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> const struct <b>rte_security_capability</b> *(* security_capabilities_get_t) (void *device)</h3>
<p>Get security capabilities of the device.</p>

<p><b>Parameters</b></p>
<p><i>device</i> crypto/eth device pointer</p>
<p><b>Returns</b></p> <ul> <li>Returns <b>rte_security_capability</b> pointer on success.</li> <li>Returns NULL on error.</li>
</ul> <p>Definition at line <b>243</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> int(* security_rx_inject_configure) (void *device, uint16_t port_id, bool enable)</h3>
<p>Configure security device to inject packets to an ethdev port.</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer
<br/>
<i>port_id</i> Port identifier of the ethernet device to which packets need to be injected.
<br/>
<i>enable</i> Flag to enable and disable connection between a security device and an ethdev port.</p>
<p><b>Returns</b></p> <ul> <li>0 if successful.</li> <li>-EINVAL if context NULL or port_id is invalid.</li> <li>-EBUSY if devices are not in stopped state.</li> <li>-ENOTSUP if security device does not support injecting to the ethdev port.</li>
</ul> <p>Definition at line <b>273</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>typedef</b> uint16_t(* security_inb_pkt_rx_inject) (void *device, struct <b>rte_mbuf</b> **pkts, struct rte_security_session **sess, uint16_t nb_pkts)</h3>
<p>Perform security processing of packets and inject the processed packet to ethdev Rx.</p>

<p>Rx inject would behave similarly to ethdev loopback but with the additional security processing.</p>

<p><b>Parameters</b></p>
<p><i>device</i> Crypto/eth device pointer
<br/>
<i>pkts</i> The address of an array of <i>nb_pkts</i> pointers to <i></i><b>rte_mbuf</b><i></i><b> structures which contain the packets.</b>
<br/>
<i>sess</i> The address of an array of <i>nb_pkts</i> pointers to <i>rte_security_session</i> structures corresponding to each packet.
<br/>
<i>nb_pkts</i> The maximum number of packets to process.</p>
<p><b>Returns</b></p>
<p>The number of packets successfully injected to ethdev Rx. The return value can be less than the value of the <i>nb_pkts</i> parameter when the PMD internal queues have been filled up.</p>
<p>Definition at line <b>295</b> of file <b>rte_security_driver.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

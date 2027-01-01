---
title: "RTE_SECURITY_ACTION_TYPE_LOOKASIDE_PROTOCOL(3)"
name: "rte_security_action_type_lookaside_protocol"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_action_type_lookaside_protocol/"
description: "rte_security.h"
---

<p>rte_security.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_crypto.h&gt;
#include &lt;rte_ip.h&gt;
#include &lt;rte_mbuf_dyn.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_security_ipsec_tunnel_param struct rte_security_ipsec_sa_options struct rte_security_ipsec_lifetime struct rte_security_ipsec_xform struct rte_security_macsec_sa struct rte_security_macsec_sc struct rte_security_macsec_xform struct rte_security_pdcp_xform struct rte_security_docsis_xform struct rte_security_tls_record_sess_options struct rte_security_tls_record_lifetime struct rte_security_tls_record_xform struct rte_security_session_conf struct rte_security_capability struct rte_security_capability_idx</p><h3>Macros</h3><pre><code>#define RTE_SECURITY_IPSEC_TUNNEL_VERIFY_DST_ADDR 0x1
#define RTE_SEC_CTX_F_FAST_SET_MDATA 0x00000001
#define RTE_SECURITY_MACSEC_NUM_AN 4
#define RTE_SECURITY_MACSEC_SALT_LEN 12
#define RTE_SECURITY_MACSEC_VALIDATE_DISABLE 0
#define RTE_SECURITY_MACSEC_VALIDATE_NO_DISCARD 1
#define RTE_SECURITY_MACSEC_VALIDATE_STRICT 2
#define RTE_SECURITY_MACSEC_VALIDATE_NO_OP 3
#define RTE_SECURITY_TLS_1_2_IMP_NONCE_LEN 4
#define RTE_SECURITY_TLS_1_3_IMP_NONCE_LEN 12
#define RTE_SECURITY_DTLS_1_2_IMP_NONCE_LEN 4
#define RTE_SECURITY_PDCP_ORDERING_CAP 0x00000001
#define RTE_SECURITY_PDCP_DUP_DETECT_CAP 0x00000002
#define RTE_SECURITY_TX_OLOAD_NEED_MDATA 0x00000001
#define RTE_SECURITY_TX_HW_TRAILER_OFFLOAD 0x00000002
#define RTE_SECURITY_RX_HW_TRAILER_OFFLOAD 0x00010000</code></pre><h3>Typedefs</h3><pre><code>typedef uint64_t rte_security_dynfield_t
typedef struct rte_mbuf * rte_security_oop_dynfield_t</code></pre><h3>Enumerations</h3><p>enum rte_security_ipsec_sa_mode { RTE_SECURITY_IPSEC_SA_MODE_TRANSPORT = 1, RTE_SECURITY_IPSEC_SA_MODE_TUNNEL } enum rte_security_ipsec_sa_protocol { RTE_SECURITY_IPSEC_SA_PROTO_AH = 1, RTE_SECURITY_IPSEC_SA_PROTO_ESP } enum rte_security_ipsec_tunnel_type { RTE_SECURITY_IPSEC_TUNNEL_IPV4 = 1, RTE_SECURITY_IPSEC_TUNNEL_IPV6 } enum rte_security_ipsec_sa_direction { RTE_SECURITY_IPSEC_SA_DIR_EGRESS, RTE_SECURITY_IPSEC_SA_DIR_INGRESS } enum rte_security_macsec_direction { RTE_SECURITY_MACSEC_DIR_TX, RTE_SECURITY_MACSEC_DIR_RX } enum rte_security_macsec_alg { RTE_SECURITY_MACSEC_ALG_GCM_128, RTE_SECURITY_MACSEC_ALG_GCM_256, RTE_SECURITY_MACSEC_ALG_GCM_XPN_128, RTE_SECURITY_MACSEC_ALG_GCM_XPN_256 } enum rte_security_pdcp_domain { RTE_SECURITY_PDCP_MODE_CONTROL, RTE_SECURITY_PDCP_MODE_DATA, RTE_SECURITY_PDCP_MODE_SHORT_MAC } enum rte_security_pdcp_direction { RTE_SECURITY_PDCP_UPLINK, RTE_SECURITY_PDCP_DOWNLINK } enum rte_security_pdcp_sn_size { RTE_SECURITY_PDCP_SN_SIZE_5 = 5, RTE_SECURITY_PDCP_SN_SIZE_7 = 7, RTE_SECURITY_PDCP_SN_SIZE_12 = 12, RTE_SECURITY_PDCP_SN_SIZE_15 = 15, RTE_SECURITY_PDCP_SN_SIZE_18 = 18 } enum rte_security_docsis_direction { RTE_SECURITY_DOCSIS_UPLINK, RTE_SECURITY_DOCSIS_DOWNLINK } enum rte_security_tls_version { RTE_SECURITY_VERSION_TLS_1_2, RTE_SECURITY_VERSION_TLS_1_3, RTE_SECURITY_VERSION_DTLS_1_2 } enum rte_security_tls_sess_type { RTE_SECURITY_TLS_SESS_TYPE_READ, RTE_SECURITY_TLS_SESS_TYPE_WRITE } enum rte_security_session_action_type { RTE_SECURITY_ACTION_TYPE_NONE, RTE_SECURITY_ACTION_TYPE_INLINE_CRYPTO, RTE_SECURITY_ACTION_TYPE_INLINE_PROTOCOL, RTE_SECURITY_ACTION_TYPE_LOOKASIDE_PROTOCOL, RTE_SECURITY_ACTION_TYPE_CPU_CRYPTO } enum rte_security_session_protocol { RTE_SECURITY_PROTOCOL_IPSEC = 1, RTE_SECURITY_PROTOCOL_MACSEC, RTE_SECURITY_PROTOCOL_PDCP, RTE_SECURITY_PROTOCOL_DOCSIS, RTE_SECURITY_PROTOCOL_TLS_RECORD }</p><h3>Functions</h3><pre><code>void * rte_security_session_create (void *instance, struct rte_security_session_conf *conf, struct rte_mempool *mp)
int rte_security_session_update (void *instance, void *sess, struct rte_security_session_conf *conf)
unsigned int rte_security_session_get_size (void *instance)
int rte_security_session_destroy (void *instance, void *sess)
int rte_security_macsec_sc_create (void *instance, struct rte_security_macsec_sc *conf)
int rte_security_macsec_sc_destroy (void *instance, uint16_t sc_id, enum rte_security_macsec_direction dir)
int rte_security_macsec_sa_create (void *instance, struct rte_security_macsec_sa *conf)
int rte_security_macsec_sa_destroy (void *instance, uint16_t sa_id, enum rte_security_macsec_direction dir)
static rte_security_dynfield_t * rte_security_dynfield (struct rte_mbuf *mbuf)
static __rte_experimental rte_security_oop_dynfield_t * rte_security_oop_dynfield (struct rte_mbuf *mbuf)
static bool rte_security_dynfield_is_registered (void)
static uint32_t rte_security_ctx_flags_get (void *ctx)
static void rte_security_ctx_flags_set (void *ctx, uint32_t flags)
static uint64_t rte_security_session_opaque_data_get (void *sess)
static void rte_security_session_opaque_data_set (void *sess, uint64_t opaque)
static uint64_t rte_security_session_fast_mdata_get (void *sess)
static void rte_security_session_fast_mdata_set (void *sess, uint64_t fdata)
int __rte_security_set_pkt_metadata (void *instance, void *sess, struct rte_mbuf *m, void *params)
static int rte_security_set_pkt_metadata (void *instance, void *sess, struct rte_mbuf *mb, void *params)
static int __rte_security_attach_session (struct rte_crypto_sym_op *sym_op, void *sess)
static int rte_security_attach_session (struct rte_crypto_op *op, void *sess)
int rte_security_session_stats_get (void *instance, void *sess, struct rte_security_stats *stats)
int rte_security_macsec_sa_stats_get (void *instance, uint16_t sa_id, enum rte_security_macsec_direction dir, struct rte_security_macsec_sa_stats *stats)
int rte_security_macsec_sc_stats_get (void *instance, uint16_t sc_id, enum rte_security_macsec_direction dir, struct rte_security_macsec_sc_stats *stats)
const struct rte_security_capability * rte_security_capabilities_get (void *instance)
const struct rte_security_capability * rte_security_capability_get (void *instance, struct rte_security_capability_idx *idx)
__rte_experimental int rte_security_rx_inject_configure (void *ctx, uint16_t port_id, bool enable)
__rte_experimental uint16_t rte_security_inb_pkt_rx_inject (void *ctx, struct rte_mbuf **pkts, void **sess, uint16_t nb_pkts)</code></pre><h3>Variables</h3><p>int rte_security_dynfield_offset int rte_security_oop_dynfield_offset</p><h2>Detailed Description</h2>
<p>RTE Security Common Definitions</p>
<p>Definition in file <b>rte_security.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_SECURITY_IPSEC_TUNNEL_VERIFY_DST_ADDR 0x1</h3>
<p>IPSEC tunnel header verification mode</p>

<p>Controls how outer IP header is verified in inbound.</p>
<p>Definition at line <b>56</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SEC_CTX_F_FAST_SET_MDATA 0x00000001</h3>
<p>Driver uses fast metadata update without using driver specific callback. For fast mdata, mbuf dynamic field would be registered by driver via rte_security_dynfield_register().</p>
<p>Definition at line <b>59</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_MACSEC_NUM_AN 4</h3>
<p>Maximum number of association numbers for a secure channel.</p>
<p>Definition at line <b>345</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_MACSEC_SALT_LEN 12</h3>
<p>Salt length for MACsec SA.</p>
<p>Definition at line <b>347</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_MACSEC_VALIDATE_DISABLE 0</h3>
<p>Disable Validation of MACsec frame.</p>
<p>Definition at line <b>418</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_MACSEC_VALIDATE_NO_DISCARD 1</h3>
<p>Validate MACsec frame but do not discard invalid frame.</p>
<p>Definition at line <b>420</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_MACSEC_VALIDATE_STRICT 2</h3>
<p>Validate MACsec frame and discart invalid frame.</p>
<p>Definition at line <b>422</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_MACSEC_VALIDATE_NO_OP 3</h3>
<p>Do not perform any MACsec operation.</p>
<p>Definition at line <b>424</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_TLS_1_2_IMP_NONCE_LEN 4</h3>
<p>Implicit nonce length to be used with AEAD algos in TLS 1.2</p>
<p>Definition at line <b>601</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_TLS_1_3_IMP_NONCE_LEN 12</h3>
<p>Implicit nonce length to be used with AEAD algos in TLS 1.3</p>
<p>Definition at line <b>603</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_DTLS_1_2_IMP_NONCE_LEN 4</h3>
<p>Implicit nonce length to be used with AEAD algos in DTLS 1.2</p>
<p>Definition at line <b>605</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_PDCP_ORDERING_CAP 0x00000001</h3>
<p>Underlying Hardware/driver which support PDCP may or may not support packet ordering. Set RTE_SECURITY_PDCP_ORDERING_CAP if it support. If it is not set, driver/HW assumes packets received are in order and it will be application's responsibility to maintain ordering.</p>
<p>Definition at line <b>1340</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_PDCP_DUP_DETECT_CAP 0x00000002</h3>
<p>Underlying Hardware/driver which support PDCP may or may not detect duplicate packet. Set RTE_SECURITY_PDCP_DUP_DETECT_CAP if it support. If it is not set, driver/HW assumes there is no duplicate packet received.</p>
<p>Definition at line <b>1346</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_TX_OLOAD_NEED_MDATA 0x00000001</h3>
<p>HW needs metadata update, see <b>rte_security_set_pkt_metadata()</b>.</p>
<p>Definition at line <b>1348</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_TX_HW_TRAILER_OFFLOAD 0x00000002</h3>
<p>HW constructs trailer of packets Transmitted packets will have the trailer added to them by hardware. The next protocol field will be based on the mbuf-&gt;inner_esp_next_proto field.</p>
<p>Definition at line <b>1352</b> of file <b>rte_security.h</b>.</p> <h3>#define RTE_SECURITY_RX_HW_TRAILER_OFFLOAD 0x00010000</h3>
<p>HW removes trailer of packets Received packets have no trailer, the next protocol field is supplied in the mbuf-&gt;inner_esp_next_proto field. Inner packet is not modified.</p>
<p>Definition at line <b>1358</b> of file <b>rte_security.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint64_t <b>rte_security_dynfield_t</b></h3>
<p>Device-specific metadata field type</p>
<p>Definition at line <b>915</b> of file <b>rte_security.h</b>.</p> <h3><b>typedef</b> struct <b>rte_mbuf</b>* <b>rte_security_oop_dynfield_t</b></h3>
<p>Out-of-Place(OOP) processing field type</p>
<p>Definition at line <b>920</b> of file <b>rte_security.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_security_ipsec_sa_mode</b></h3>
<p>IPSec protocol mode</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_IPSEC_SA_MODE_TRANSPORT </i></b></dt> 
<dd>IPSec Transport mode</dd> 
<dt><b><i>RTE_SECURITY_IPSEC_SA_MODE_TUNNEL </i></b></dt> 
<dd>IPSec Tunnel mode</dd>
</dl>
<p>Definition at line <b>28</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_ipsec_sa_protocol</b></h3>
<p>IPSec Protocol</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_IPSEC_SA_PROTO_AH </i></b></dt> 
<dd>AH protocol</dd> 
<dt><b><i>RTE_SECURITY_IPSEC_SA_PROTO_ESP </i></b></dt> 
<dd>ESP protocol</dd>
</dl>
<p>Definition at line <b>36</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_ipsec_tunnel_type</b></h3>
<p>IPSEC tunnel type</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_IPSEC_TUNNEL_IPV4 </i></b></dt> 
<dd>Outer header is IPv4</dd> 
<dt><b><i>RTE_SECURITY_IPSEC_TUNNEL_IPV6 </i></b></dt> 
<dd>Outer header is IPv6</dd>
</dl>
<p>Definition at line <b>44</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_ipsec_sa_direction</b></h3>
<p>IPSec security association direction</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_IPSEC_SA_DIR_EGRESS </i></b></dt> 
<dd>Encrypt and generate digest</dd> 
<dt><b><i>RTE_SECURITY_IPSEC_SA_DIR_INGRESS </i></b></dt> 
<dd>Verify digest and decrypt</dd>
</dl>
<p>Definition at line <b>265</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_macsec_direction</b></h3>
<p>MACSec packet flow direction</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_MACSEC_DIR_TX </i></b></dt> 
<dd>Generate SecTag and encrypt/authenticate</dd> 
<dt><b><i>RTE_SECURITY_MACSEC_DIR_RX </i></b></dt> 
<dd>Remove SecTag and decrypt/verify</dd>
</dl>
<p>Definition at line <b>337</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_macsec_alg</b></h3>
<p>MACsec Supported Algorithm list as per IEEE Std 802.1AE.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_MACSEC_ALG_GCM_128 </i></b></dt> 
<dd>AES-GCM 128 bit block cipher</dd> 
<dt><b><i>RTE_SECURITY_MACSEC_ALG_GCM_256 </i></b></dt> 
<dd>AES-GCM 256 bit block cipher</dd> 
<dt><b><i>RTE_SECURITY_MACSEC_ALG_GCM_XPN_128 </i></b></dt> 
<dd>AES-GCM 128 bit block cipher with unique SSCI</dd> 
<dt><b><i>RTE_SECURITY_MACSEC_ALG_GCM_XPN_256 </i></b></dt> 
<dd>AES-GCM 256 bit block cipher with unique SSCI</dd>
</dl>
<p>Definition at line <b>410</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_pdcp_domain</b></h3>
<p>PDCP Mode of session</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_PDCP_MODE_CONTROL </i></b></dt> 
<dd>PDCP control plane</dd> 
<dt><b><i>RTE_SECURITY_PDCP_MODE_DATA </i></b></dt> 
<dd>PDCP data plane</dd> 
<dt><b><i>RTE_SECURITY_PDCP_MODE_SHORT_MAC </i></b></dt> 
<dd>PDCP short mac</dd>
</dl>
<p>Definition at line <b>505</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_pdcp_direction</b></h3>
<p>PDCP Frame direction</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_PDCP_UPLINK </i></b></dt> 
<dd>Uplink</dd> 
<dt><b><i>RTE_SECURITY_PDCP_DOWNLINK </i></b></dt> 
<dd>Downlink</dd>
</dl>
<p>Definition at line <b>512</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_pdcp_sn_size</b></h3>
<p>PDCP Sequence Number Size selectors</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_PDCP_SN_SIZE_5 </i></b></dt> 
<dd>PDCP_SN_SIZE_5: 5bit sequence number</dd> 
<dt><b><i>RTE_SECURITY_PDCP_SN_SIZE_7 </i></b></dt> 
<dd>PDCP_SN_SIZE_7: 7bit sequence number</dd> 
<dt><b><i>RTE_SECURITY_PDCP_SN_SIZE_12 </i></b></dt> 
<dd>PDCP_SN_SIZE_12: 12bit sequence number</dd> 
<dt><b><i>RTE_SECURITY_PDCP_SN_SIZE_15 </i></b></dt> 
<dd>PDCP_SN_SIZE_15: 15bit sequence number</dd> 
<dt><b><i>RTE_SECURITY_PDCP_SN_SIZE_18 </i></b></dt> 
<dd>PDCP_SN_SIZE_18: 18bit sequence number</dd>
</dl>
<p>Definition at line <b>518</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_docsis_direction</b></h3>
<p>DOCSIS direction</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_DOCSIS_UPLINK </i></b></dt> 
<dd>Uplink</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Decryption, followed by CRC Verification</dd>
</dl>
<dl> 
<dt><b><i>RTE_SECURITY_DOCSIS_DOWNLINK </i></b></dt> 
<dd>Downlink</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>CRC Generation, followed by Encryption</dd>
</dl>
<p>Definition at line <b>579</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_tls_version</b></h3>
<p>TLS version</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_VERSION_TLS_1_2 </i></b></dt> 
<dd>TLS 1.2</dd> 
<dt><b><i>RTE_SECURITY_VERSION_TLS_1_3 </i></b></dt> 
<dd>TLS 1.3</dd> 
<dt><b><i>RTE_SECURITY_VERSION_DTLS_1_2 </i></b></dt> 
<dd>DTLS 1.2</dd>
</dl>
<p>Definition at line <b>608</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_tls_sess_type</b></h3>
<p>TLS session type</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_TLS_SESS_TYPE_READ </i></b></dt> 
<dd>Record read session</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Decrypt &amp; digest verification.</dd>
</dl>
<dl> 
<dt><b><i>RTE_SECURITY_TLS_SESS_TYPE_WRITE </i></b></dt> 
<dd>Record write session</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Encrypt &amp; digest generation.</dd>
</dl>
<p>Definition at line <b>615</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_session_action_type</b></h3>
<p>Security session action type.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_ACTION_TYPE_NONE </i></b></dt> 
<dd>No security actions</dd> 
<dt><b><i>RTE_SECURITY_ACTION_TYPE_INLINE_CRYPTO </i></b></dt> 
<dd>Crypto processing for security protocol is processed inline during transmission</dd> 
<dt><b><i>RTE_SECURITY_ACTION_TYPE_INLINE_PROTOCOL </i></b></dt> 
<dd>All security protocol processing is performed inline during transmission</dd> 
<dt><b><i>RTE_SECURITY_ACTION_TYPE_LOOKASIDE_PROTOCOL </i></b></dt> 
<dd>All security protocol processing including crypto is performed on a lookaside accelerator</dd> 
<dt><b><i>RTE_SECURITY_ACTION_TYPE_CPU_CRYPTO </i></b></dt> 
<dd>Similar to ACTION_TYPE_NONE but crypto processing for security protocol is processed synchronously by a CPU.</dd>
</dl>
<p>Definition at line <b>731</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_session_protocol</b></h3>
<p>Security session protocol definition</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SECURITY_PROTOCOL_IPSEC </i></b></dt> 
<dd>IPsec Protocol</dd> 
<dt><b><i>RTE_SECURITY_PROTOCOL_MACSEC </i></b></dt> 
<dd>MACSec Protocol</dd> 
<dt><b><i>RTE_SECURITY_PROTOCOL_PDCP </i></b></dt> 
<dd>PDCP Protocol</dd> 
<dt><b><i>RTE_SECURITY_PROTOCOL_DOCSIS </i></b></dt> 
<dd>DOCSIS Protocol</dd> 
<dt><b><i>RTE_SECURITY_PROTOCOL_TLS_RECORD </i></b></dt> 
<dd>TLS Record Protocol</dd>
</dl>
<p>Definition at line <b>755</b> of file <b>rte_security.h</b>.</p> <h2>Function Documentation</h2> <h3>void * rte_security_session_create (void * instance, struct <b>rte_security_session_conf</b> * conf, struct <b>rte_mempool</b> * mp)</h3>
<p>Create security session as specified by the session configuration</p>

<p><b>Parameters</b></p>
<p><i>instance</i> security instance
<br/>
<i>conf</i> session configuration parameters
<br/>
<i>mp</i> mempool to allocate session objects from</p>
<p><b>Returns</b></p> <ul> <li>On success, pointer to session</li> <li>On failure, NULL</li>
</ul> <h3>int rte_security_session_update (void * instance, void * sess, struct <b>rte_security_session_conf</b> * conf)</h3>
<p>Update security session as specified by the session configuration</p>

<p><b>Parameters</b></p>
<p><i>instance</i> security instance
<br/>
<i>sess</i> session to update parameters
<br/>
<i>conf</i> update configuration parameters</p>
<p><b>Returns</b></p> <ul> <li>On success returns 0</li> <li>On failure returns a negative errno value.</li>
</ul> <h3>unsigned int rte_security_session_get_size (void * instance)</h3>
<p>Get the size of the security session data for a device.</p>

<p><b>Parameters</b></p>
<p><i>instance</i> security instance.</p>
<p><b>Returns</b></p> <ul> <li>Size of the private data, if successful</li> <li>0 if device is invalid or does not support the operation.</li>
</ul> <h3>int rte_security_session_destroy (void * instance, void * sess)</h3>
<p>Free security session header and the session private data and return it to its original mempool.</p>

<p><b>Parameters</b></p>
<p><i>instance</i> security instance
<br/>
<i>sess</i> security session to be freed</p>
<p><b>Returns</b></p> <ul> <li>0 if successful.</li> <li>-EINVAL if session or context instance is NULL.</li> <li>-EBUSY if not all device private data has been freed.</li> <li>-ENOTSUP if destroying private data is not supported.</li> <li>other negative values in case of freeing private data errors.</li>
</ul> <h3>int rte_security_macsec_sc_create (void * instance, struct <b>rte_security_macsec_sc</b> * conf)</h3>
<p>Create MACsec security channel (SC).</p>

<p><b>Parameters</b></p>
<p><i>instance</i> security instance
<br/>
<i>conf</i> MACsec SC configuration params</p>
<p><b>Returns</b></p> <ul> <li>secure channel ID if successful.</li> <li>-EINVAL if configuration params are invalid of instance is NULL.</li> <li>-ENOTSUP if device does not support MACsec.</li> <li>-ENOMEM if PMD is not capable to create more SC.</li> <li>other negative value for other errors.</li>
</ul> <h3>int rte_security_macsec_sc_destroy (void * instance, uint16_t sc_id, enum <b>rte_security_macsec_direction</b> dir)</h3>
<p>Destroy MACsec security channel (SC).</p>

<p><b>Parameters</b></p>
<p><i>instance</i> security instance
<br/>
<i>sc_id</i> SC ID to be destroyed
<br/>
<i>dir</i> direction of the SC</p>
<p><b>Returns</b></p> <ul> <li>0 if successful.</li> <li>-EINVAL if sc_id is invalid or instance is NULL.</li> <li>-EBUSY if sc is being used by some session.</li>
</ul> <h3>int rte_security_macsec_sa_create (void * instance, struct <b>rte_security_macsec_sa</b> * conf)</h3>
<p>Create MACsec security association (SA).</p>

<p><b>Parameters</b></p>
<p><i>instance</i> security instance
<br/>
<i>conf</i> MACsec SA configuration params</p>
<p><b>Returns</b></p> <ul> <li>positive SA ID if successful.</li> <li>-EINVAL if configuration params are invalid of instance is NULL.</li> <li>-ENOTSUP if device does not support MACsec.</li> <li>-ENOMEM if PMD is not capable to create more SAs.</li> <li>other negative value for other errors.</li>
</ul> <h3>int rte_security_macsec_sa_destroy (void * instance, uint16_t sa_id, enum <b>rte_security_macsec_direction</b> dir)</h3>
<p>Destroy MACsec security association (SA).</p>

<p><b>Parameters</b></p>
<p><i>instance</i> security instance
<br/>
<i>sa_id</i> SA ID to be destroyed
<br/>
<i>dir</i> direction of the SA</p>
<p><b>Returns</b></p> <ul> <li>0 if successful.</li> <li>-EINVAL if sa_id is invalid or instance is NULL.</li> <li>-EBUSY if sa is being used by some session.</li>
</ul> <h3><b>rte_security_dynfield_t</b> * rte_security_dynfield (struct <b>rte_mbuf</b> * mbuf) [inline], [static]</h3>
<p>Get pointer to mbuf field for device-specific metadata.</p>

<p>For performance reason, no check is done, the dynamic field may not be registered.</p>
<p><b>See also</b></p>
<p><b>rte_security_dynfield_is_registered</b></p>
<p><b>Parameters</b></p>
<p><i>mbuf</i> packet to access</p>
<p><b>Returns</b></p>
<p>pointer to mbuf field</p>
<p>Definition at line <b>937</b> of file <b>rte_security.h</b>.</p> <h3>__rte_experimental <b>rte_security_oop_dynfield_t</b> * rte_security_oop_dynfield (struct <b>rte_mbuf</b> * mbuf) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Get pointer to mbuf field for original mbuf pointer when Out-Of-Place(OOP) processing is enabled in security session.</p>

<p><b>Parameters</b></p>
<p><i>mbuf</i> packet to access</p>
<p><b>Returns</b></p>
<p>pointer to mbuf field</p>
<p>Definition at line <b>956</b> of file <b>rte_security.h</b>.</p> <h3>bool rte_security_dynfield_is_registered (void ) [inline], [static]</h3>
<p>Check whether the dynamic field is registered.</p>

<p><b>Returns</b></p>
<p>true if rte_security_dynfield_register() has been called.</p>
<p>Definition at line <b>968</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t rte_security_ctx_flags_get (void * ctx) [inline], [static]</h3>
<p>Get security flags from security instance.</p>
<p>Definition at line <b>978</b> of file <b>rte_security.h</b>.</p> <h3>void rte_security_ctx_flags_set (void * ctx, uint32_t flags) [inline], [static]</h3>
<p>Set security flags in security instance.</p>
<p>Definition at line <b>987</b> of file <b>rte_security.h</b>.</p> <h3>uint64_t rte_security_session_opaque_data_get (void * sess) [inline], [static]</h3>
<p>Get opaque data from session handle</p>
<p>Definition at line <b>1000</b> of file <b>rte_security.h</b>.</p> <h3>void rte_security_session_opaque_data_set (void * sess, uint64_t opaque) [inline], [static]</h3>
<p>Set opaque data in session handle</p>
<p>Definition at line <b>1009</b> of file <b>rte_security.h</b>.</p> <h3>uint64_t rte_security_session_fast_mdata_get (void * sess) [inline], [static]</h3>
<p>Get fast mdata from session handle</p>
<p>Definition at line <b>1020</b> of file <b>rte_security.h</b>.</p> <h3>void rte_security_session_fast_mdata_set (void * sess, uint64_t fdata) [inline], [static]</h3>
<p>Set fast mdata in session handle</p>
<p>Definition at line <b>1029</b> of file <b>rte_security.h</b>.</p> <h3>int __rte_security_set_pkt_metadata (void * instance, void * sess, struct <b>rte_mbuf</b> * m, void * params)</h3>
<p>Function to call PMD specific function pointer set_pkt_metadata()</p> <h3>int rte_security_set_pkt_metadata (void * instance, void * sess, struct <b>rte_mbuf</b> * mb, void * params) [inline], [static]</h3>
<p>Updates the buffer with device-specific defined metadata</p>

<p><b>Parameters</b></p>
<p><i>instance</i> security instance
<br/>
<i>sess</i> security session
<br/>
<i>mb</i> packet mbuf to set metadata on.
<br/>
<i>params</i> device-specific defined parameters required for metadata</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <p>Definition at line <b>1055</b> of file <b>rte_security.h</b>.</p> <h3>int __rte_security_attach_session (struct <b>rte_crypto_sym_op</b> * sym_op, void * sess) [inline], [static]</h3>
<p>Attach a session to a symmetric crypto operation</p>

<p><b>Parameters</b></p>
<p><i>sym_op</i> crypto operation
<br/>
<i>sess</i> security session</p>
<p>Definition at line <b>1077</b> of file <b>rte_security.h</b>.</p> <h3>int rte_security_attach_session (struct <b>rte_crypto_op</b> * op, void * sess) [inline], [static]</h3>
<p>Attach a session to a crypto operation. This API is needed only in case of RTE_SECURITY_SESS_CRYPTO_PROTO_OFFLOAD For other <b>rte_security_session_action_type</b>, ol_flags in <b>rte_mbuf</b> may be defined to perform security operations.</p>

<p><b>Parameters</b></p>
<p><i>op</i> crypto operation
<br/>
<i>sess</i> security session</p>
<p>Definition at line <b>1094</b> of file <b>rte_security.h</b>.</p> <h3>int rte_security_session_stats_get (void * instance, void * sess, struct rte_security_stats * stats)</h3>
<p>Get security session statistics</p>

<p><b>Parameters</b></p>
<p><i>instance</i> security instance
<br/>
<i>sess</i> security session If security session is NULL then global (per security instance) statistics will be retrieved, if supported. Global statistics collection is not dependent on the per session statistics configuration.
<br/>
<i>stats</i> statistics</p>
<p><b>Returns</b></p> <ul> <li>On success, return 0</li> <li>On failure, a negative value</li>
</ul> <h3>int rte_security_macsec_sa_stats_get (void * instance, uint16_t sa_id, enum <b>rte_security_macsec_direction</b> dir, struct rte_security_macsec_sa_stats * stats)</h3>
<p>Get MACsec SA statistics.</p>

<p><b>Parameters</b></p>
<p><i>instance</i> security instance
<br/>
<i>sa_id</i> SA ID for which stats are needed
<br/>
<i>dir</i> direction of the SA
<br/>
<i>stats</i> statistics</p>
<p><b>Returns</b></p> <ul> <li>On success, return 0.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_security_macsec_sc_stats_get (void * instance, uint16_t sc_id, enum <b>rte_security_macsec_direction</b> dir, struct rte_security_macsec_sc_stats * stats)</h3>
<p>Get MACsec SC statistics.</p>

<p><b>Parameters</b></p>
<p><i>instance</i> security instance
<br/>
<i>sc_id</i> SC ID for which stats are needed
<br/>
<i>dir</i> direction of the SC
<br/>
<i>stats</i> SC statistics</p>
<p><b>Returns</b></p> <ul> <li>On success, return 0.</li> <li>On failure, a negative value.</li>
</ul> <h3>const struct <b>rte_security_capability</b> * rte_security_capabilities_get (void * instance)</h3>
<p>Returns array of security instance capabilities</p>

<p><b>Parameters</b></p>
<p><i>instance</i> Security instance.</p>
<p><b>Returns</b></p> <ul> <li>Returns array of security capabilities.</li> <li>Return NULL if no capabilities available.</li>
</ul> <h3>const struct <b>rte_security_capability</b> * rte_security_capability_get (void * instance, struct <b>rte_security_capability_idx</b> * idx)</h3>
<p>Query if a specific capability is available on security instance</p>

<p><b>Parameters</b></p>
<p><i>instance</i> security instance.
<br/>
<i>idx</i> security capability index to match against</p>
<p><b>Returns</b></p> <ul> <li>Returns pointer to security capability on match of capability index criteria.</li> <li>Return NULL if the capability not matched on security instance.</li>
</ul> <h3>__rte_experimental int rte_security_rx_inject_configure (void * ctx, uint16_t port_id, bool enable)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Configure security device to inject packets to an ethdev port.</p>

<p>This API must be called only when both security device and the ethdev is in stopped state. The security device need to be configured before any packets are submitted to <b>rte_security_inb_pkt_rx_inject</b><b> API.</b></p>

<p><b>Parameters</b></p>
<p><i>ctx</i> Security ctx
<br/>
<i>port_id</i> Port identifier of the ethernet device to which packets need to be injected.
<br/>
<i>enable</i> Flag to enable and disable connection between a security device and an ethdev port.</p>
<p><b>Returns</b></p> <ul> <li>0 if successful.</li> <li>-EINVAL if context NULL or port_id is invalid.</li> <li>-EBUSY if devices are not in stopped state.</li> <li>-ENOTSUP if security device does not support injecting to ethdev port.</li>
</ul> <p><b>See also</b></p>
<p><b>rte_security_inb_pkt_rx_inject</b></p> <h3>__rte_experimental uint16_t rte_security_inb_pkt_rx_inject (void * ctx, struct <b>rte_mbuf</b> ** pkts, void ** sess, uint16_t nb_pkts)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Perform security processing of packets and inject the processed packet to ethdev Rx.</p>

<p>Rx inject would behave similarly to ethdev loopback but with the additional security processing. In case of ethdev loopback, application would be submitting packets to ethdev Tx queues and would be received as is from ethdev Rx queues. With Rx inject, packets would be received after security processing from ethdev Rx queues.</p>

<p>With inline protocol offload capable ethdevs, Rx injection can be used to handle packets which failed the regular security Rx path. This can be due to cases such as outer fragmentation, in which case applications can reassemble the fragments and then subsequently submit for inbound processing and Rx injection, so that packets are received as regular security processed packets.</p>

<p>With lookaside protocol offload capable cryptodevs, Rx injection can be used to perform packet parsing after security processing. This would allow for re-classification after security protocol processing is done (ie, inner packet parsing). The ethdev queue on which the packet would be received would be based on rte_flow rules matching the packet after security processing.</p>

<p>The security device which is injecting packets to ethdev Rx need to be configured using <b>rte_security_rx_inject_configure</b><b> with enable flag set to </b>true<b> before any packets are submitted.</b></p>

<p>If hash.fdir.h field is set in mbuf, it would be treated as the value for MARK pattern for the subsequent rte_flow parsing. The packet would appear as if it is received from port field in mbuf.</p>

<p>Since the packet would be received back from ethdev Rx queues, it is expected that application retains/adds L2 header with the mbuf field 'l2_len' reflecting the size of L2 header in the packet.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> Security ctx
<br/>
<i>pkts</i> The address of an array of <i>nb_pkts</i> pointers to <i></i><b>rte_mbuf</b><i></i><b> structures which contain the packets.</b>
<br/>
<i>sess</i> The address of an array of <i>nb_pkts</i> pointers to security sessions corresponding to each packet.
<br/>
<i>nb_pkts</i> The maximum number of packets to process.</p>
<p><b>Returns</b></p>
<p>The number of packets successfully injected to ethdev Rx. The return value can be less than the value of the <i>nb_pkts</i> parameter when the PMD internal queues have been filled up.</p>
<p><b>See also</b></p>
<p><b>rte_security_rx_inject_configure</b></p> <h2>Variable Documentation</h2> <h3>int rte_security_dynfield_offset [extern]</h3>
<p>Dynamic mbuf field for device-specific metadata</p> <h3>int rte_security_oop_dynfield_offset [extern]</h3>
<p>Dynamic mbuf field for pointer to original mbuf for OOP processing session.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

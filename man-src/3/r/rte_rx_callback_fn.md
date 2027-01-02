---
title: "rte_rx_callback_fn(3)"
name: "rte_rx_callback_fn"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_rx_callback_fn/"
description: "rte_ethdev.h"
---

<p>rte_ethdev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_cman.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_log.h&gt;
#include &lt;rte_interrupts.h&gt;
#include &lt;rte_dev.h&gt;
#include &lt;rte_devargs.h&gt;
#include &lt;rte_bitops.h&gt;
#include &lt;rte_errno.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_power_intrinsics.h&gt;
#include 'rte_ethdev_trace_fp.h'
#include 'rte_dev_info.h'
#include 'rte_eth_ctrl.h'
#include &lt;rte_ethdev_core.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_eth_stats struct rte_eth_link struct rte_eth_speed_lanes_capa struct rte_eth_thresh struct rte_eth_rxmode struct rte_vlan_filter_conf struct rte_eth_rss_conf struct rte_eth_rss_reta_entry64 struct rte_eth_vmdq_dcb_conf struct rte_eth_vmdq_rx_conf struct rte_eth_txmode struct rte_eth_rxseg_split union rte_eth_rxseg struct rte_eth_rxconf struct rte_eth_txconf struct rte_eth_hairpin_queue_cap struct rte_eth_hairpin_cap struct rte_eth_hairpin_peer struct rte_eth_hairpin_conf struct rte_eth_desc_lim struct rte_eth_fc_conf struct rte_eth_pfc_conf struct rte_eth_pfc_queue_info struct rte_eth_pfc_queue_conf struct rte_eth_udp_tunnel struct rte_eth_intr_conf struct rte_eth_conf struct rte_eth_dev_portconf struct rte_eth_switch_info struct rte_eth_rxseg_capa struct rte_eth_dev_info struct rte_eth_rxq_info struct rte_eth_txq_info struct rte_eth_recycle_rxq_info struct rte_eth_burst_mode struct rte_eth_xstat struct rte_eth_xstat_name struct rte_eth_dcb_tc_queue_mapping struct rte_eth_dcb_info struct rte_eth_dev_tx_buffer struct rte_eth_event_macsec_desc struct rte_eth_event_ipsec_desc struct rte_eth_representor_range struct rte_eth_representor_info struct rte_eth_ip_reassembly_params struct rte_eth_ip_reassembly_dynfield_t struct rte_eth_cman_info struct rte_eth_cman_config</p><h3>Macros</h3><pre><code>#define RTE_ETH_FOREACH_MATCHING_DEV(id, devargs, iter)
#define RTE_ETH_SPEED_LANES_TO_CAPA(x)
#define RTE_ETH_FLOW_PORT 18
#define RTE_ETH_FLOW_VXLAN 19
#define RTE_ETH_FLOW_GENEVE 20
#define RTE_ETH_FLOW_NVGRE 21
#define RTE_ETH_FLOW_VXLAN_GPE 22
#define RTE_ETH_FLOW_GTPU 23
#define RTE_ETH_RSS_L4_CHKSUM RTE_BIT64(35)
#define RTE_ETH_RSS_IB_BTH RTE_BIT64(38)
#define RTE_ETH_RSS_LEVEL_PMD_DEFAULT (UINT64_C(0) &lt;&lt; 50)
#define RTE_ETH_RSS_LEVEL_OUTERMOST (UINT64_C(1) &lt;&lt; 50)
#define RTE_ETH_RSS_LEVEL_INNERMOST (UINT64_C(2) &lt;&lt; 50)
#define RTE_ETH_RSS_PROTO_MASK
#define RTE_ETH_NUM_RECEIVE_MAC_ADDR 128
#define RTE_ETH_VMDQ_NUM_UC_HASH_ARRAY 128
#define RTE_ETH_RX_OFFLOAD_VLAN_STRIP RTE_BIT64(0)
#define RTE_ETH_RX_OFFLOAD_TIMESTAMP RTE_BIT64(14)
#define RTE_ETH_TX_OFFLOAD_VLAN_INSERT RTE_BIT64(0)
#define RTE_ETH_TX_OFFLOAD_OUTER_IPV4_CKSUM RTE_BIT64(7)
#define RTE_ETH_TX_OFFLOAD_VXLAN_TNL_TSO RTE_BIT64(9)
#define RTE_ETH_TX_OFFLOAD_GRE_TNL_TSO RTE_BIT64(10)
#define RTE_ETH_TX_OFFLOAD_IPIP_TNL_TSO RTE_BIT64(11)
#define RTE_ETH_TX_OFFLOAD_GENEVE_TNL_TSO RTE_BIT64(12)
#define RTE_ETH_TX_OFFLOAD_MT_LOCKFREE RTE_BIT64(14)
#define RTE_ETH_TX_OFFLOAD_MULTI_SEGS RTE_BIT64(15)
#define RTE_ETH_TX_OFFLOAD_MBUF_FAST_FREE RTE_BIT64(16)
#define RTE_ETH_TX_OFFLOAD_UDP_TNL_TSO RTE_BIT64(18)
#define RTE_ETH_TX_OFFLOAD_IP_TNL_TSO RTE_BIT64(19)
#define RTE_ETH_TX_OFFLOAD_OUTER_UDP_CKSUM RTE_BIT64(20)
#define RTE_ETH_TX_OFFLOAD_SEND_ON_TIMESTAMP RTE_BIT64(21)
#define RTE_ETH_DEV_SWITCH_DOMAIN_ID_INVALID (UINT16_MAX)
#define RTE_ETH_BURST_FLAG_PER_QUEUE RTE_BIT64(0)
#define RTE_ETH_BURST_MODE_INFO_SIZE 1024
#define RTE_ETH_XSTATS_NAME_SIZE 64
#define RTE_ETH_FOREACH_DEV_OWNED_BY(p, o)
#define RTE_ETH_FOREACH_DEV(p)
#define RTE_ETH_FOREACH_DEV_OF(port_id, parent)
#define RTE_ETH_FOREACH_DEV_SIBLING(port_id, ref_port_id)
#define RTE_ETH_TX_BUFFER_SIZE(sz)
#define RTE_ETH_RX_METADATA_USER_FLAG RTE_BIT64(0)
#define RTE_ETH_RX_METADATA_USER_MARK RTE_BIT64(1)
#define RTE_ETH_RX_METADATA_TUNNEL_ID RTE_BIT64(2)
#define RTE_ETH_DEV_REASSEMBLY_F_IPV4 (RTE_BIT32(0))
#define RTE_ETH_DEV_REASSEMBLY_F_IPV6 (RTE_BIT32(1))</code></pre><p>Link speed capabilities Device supported speeds bitmap flags</p><pre><code>#define RTE_ETH_LINK_SPEED_AUTONEG 0
#define RTE_ETH_LINK_SPEED_FIXED RTE_BIT32(0)
#define RTE_ETH_LINK_SPEED_10M_HD RTE_BIT32(1)
#define RTE_ETH_LINK_SPEED_10M RTE_BIT32(2)
#define RTE_ETH_LINK_SPEED_100M_HD RTE_BIT32(3)
#define RTE_ETH_LINK_SPEED_100M RTE_BIT32(4)
#define RTE_ETH_LINK_SPEED_1G RTE_BIT32(5)
#define RTE_ETH_LINK_SPEED_2_5G RTE_BIT32(6)
#define RTE_ETH_LINK_SPEED_5G RTE_BIT32(7)
#define RTE_ETH_LINK_SPEED_10G RTE_BIT32(8)
#define RTE_ETH_LINK_SPEED_20G RTE_BIT32(9)
#define RTE_ETH_LINK_SPEED_25G RTE_BIT32(10)
#define RTE_ETH_LINK_SPEED_40G RTE_BIT32(11)
#define RTE_ETH_LINK_SPEED_50G RTE_BIT32(12)
#define RTE_ETH_LINK_SPEED_56G RTE_BIT32(13)
#define RTE_ETH_LINK_SPEED_100G RTE_BIT32(14)
#define RTE_ETH_LINK_SPEED_200G RTE_BIT32(15)
#define RTE_ETH_LINK_SPEED_400G RTE_BIT32(16)
#define RTE_ETH_LINK_SPEED_800G RTE_BIT32(17)</code></pre><p>Link speed Ethernet numeric link speeds in Mbps</p><pre><code>#define RTE_ETH_SPEED_NUM_NONE 0
#define RTE_ETH_SPEED_NUM_10M 10
#define RTE_ETH_SPEED_NUM_100M 100
#define RTE_ETH_SPEED_NUM_1G 1000
#define RTE_ETH_SPEED_NUM_2_5G 2500
#define RTE_ETH_SPEED_NUM_5G 5000
#define RTE_ETH_SPEED_NUM_10G 10000
#define RTE_ETH_SPEED_NUM_20G 20000
#define RTE_ETH_SPEED_NUM_25G 25000
#define RTE_ETH_SPEED_NUM_40G 40000
#define RTE_ETH_SPEED_NUM_50G 50000
#define RTE_ETH_SPEED_NUM_56G 56000
#define RTE_ETH_SPEED_NUM_100G 100000
#define RTE_ETH_SPEED_NUM_200G 200000
#define RTE_ETH_SPEED_NUM_400G 400000
#define RTE_ETH_SPEED_NUM_800G 800000
#define RTE_ETH_SPEED_NUM_UNKNOWN UINT32_MAX</code></pre><p>Link negotiation Constants used in link management.</p><pre><code>#define RTE_ETH_LINK_HALF_DUPLEX 0
#define RTE_ETH_LINK_FULL_DUPLEX 1
#define RTE_ETH_LINK_DOWN 0
#define RTE_ETH_LINK_UP 1
#define RTE_ETH_LINK_FIXED 0
#define RTE_ETH_LINK_AUTONEG 1
#define RTE_ETH_LINK_MAX_STR_LEN 40</code></pre><p>Multi-queue mode</p><p>See also</p><p>rte_eth_conf.rxmode.mq_mode.</p><pre><code>#define RTE_ETH_MQ_RX_RSS_FLAG RTE_BIT32(0)
#define RTE_ETH_MQ_RX_DCB_FLAG RTE_BIT32(1)
#define RTE_ETH_MQ_RX_VMDQ_FLAG RTE_BIT32(2)</code></pre><p>VMDq and DCB maximums</p><pre><code>#define RTE_ETH_VMDQ_MAX_VLAN_FILTERS 64
#define RTE_ETH_DCB_NUM_USER_PRIORITIES 8
#define RTE_ETH_VMDQ_DCB_NUM_QUEUES 128
#define RTE_ETH_DCB_NUM_QUEUES 128</code></pre><p>DCB capabilities</p><pre><code>#define RTE_ETH_DCB_PG_SUPPORT RTE_BIT32(0)
#define RTE_ETH_DCB_PFC_SUPPORT RTE_BIT32(1)</code></pre><p>VLAN offload bits</p><pre><code>#define RTE_ETH_VLAN_STRIP_OFFLOAD 0x0001
#define RTE_ETH_VLAN_FILTER_OFFLOAD 0x0002
#define RTE_ETH_VLAN_EXTEND_OFFLOAD 0x0004
#define RTE_ETH_QINQ_STRIP_OFFLOAD 0x0008
#define RTE_ETH_VLAN_STRIP_MASK 0x0001
#define RTE_ETH_VLAN_FILTER_MASK 0x0002
#define RTE_ETH_VLAN_EXTEND_MASK 0x0004
#define RTE_ETH_QINQ_STRIP_MASK 0x0008
#define RTE_ETH_VLAN_ID_MAX 0x0FFF</code></pre><p>VMDq Rx mode</p><p>See also</p><p>rte_eth_vmdq_rx_conf.rx_mode</p><pre><code>#define RTE_ETH_VMDQ_ACCEPT_UNTAG RTE_BIT32(0)
#define RTE_ETH_VMDQ_ACCEPT_HASH_MC RTE_BIT32(1)
#define RTE_ETH_VMDQ_ACCEPT_HASH_UC RTE_BIT32(2)
#define RTE_ETH_VMDQ_ACCEPT_BROADCAST RTE_BIT32(3)
#define RTE_ETH_VMDQ_ACCEPT_MULTICAST RTE_BIT32(4)</code></pre><p>Device capabilities Non-offload capabilities reported in rte_eth_dev_info.dev_capa.</p><pre><code>#define RTE_ETH_DEV_CAPA_RUNTIME_RX_QUEUE_SETUP RTE_BIT64(0)
#define RTE_ETH_DEV_CAPA_RUNTIME_TX_QUEUE_SETUP RTE_BIT64(1)
#define RTE_ETH_DEV_CAPA_RXQ_SHARE RTE_BIT64(2)
#define RTE_ETH_DEV_CAPA_FLOW_RULE_KEEP RTE_BIT64(3)
#define RTE_ETH_DEV_CAPA_FLOW_SHARED_OBJECT_KEEP RTE_BIT64(4)</code></pre><p>Rx/Tx queue states</p><pre><code>#define RTE_ETH_QUEUE_STATE_STOPPED 0
#define RTE_ETH_QUEUE_STATE_STARTED 1
#define RTE_ETH_QUEUE_STATE_HAIRPIN 2</code></pre><p>Device flags Flags internally saved in rte_eth_dev_data.dev_flags and reported in rte_eth_dev_info.dev_flags.</p><pre><code>#define RTE_ETH_DEV_FLOW_OPS_THREAD_SAFE RTE_BIT32(0)
#define RTE_ETH_DEV_INTR_LSC RTE_BIT32(1)
#define RTE_ETH_DEV_BONDING_MEMBER RTE_BIT32(2)
#define RTE_ETH_DEV_INTR_RMV RTE_BIT32(3)
#define RTE_ETH_DEV_REPRESENTOR RTE_BIT32(4)
#define RTE_ETH_DEV_NOLIVE_MAC_ADDR RTE_BIT32(5)
#define RTE_ETH_DEV_AUTOFILL_QUEUE_XSTATS RTE_BIT32(6)</code></pre><p>Rx hardware descriptor states</p><p>See also</p><p>rte_eth_rx_descriptor_status</p><pre><code>#define RTE_ETH_RX_DESC_AVAIL 0
#define RTE_ETH_RX_DESC_DONE 1
#define RTE_ETH_RX_DESC_UNAVAIL 2</code></pre><p>Tx hardware descriptor states</p><p>See also</p><p>rte_eth_tx_descriptor_status</p><pre><code>#define RTE_ETH_TX_DESC_FULL 0
#define RTE_ETH_TX_DESC_DONE 1
#define RTE_ETH_TX_DESC_UNAVAIL 2</code></pre><h3>Typedefs</h3><pre><code>typedef uint16_t(* rte_rx_callback_fn) (uint16_t port_id, uint16_t queue, struct rte_mbuf *pkts[], uint16_t nb_pkts, uint16_t max_pkts, void *user_param)
typedef uint16_t(* rte_tx_callback_fn) (uint16_t port_id, uint16_t queue, struct rte_mbuf *pkts[], uint16_t nb_pkts, void *user_param)
typedef int(* rte_eth_dev_cb_fn) (uint16_t port_id, enum rte_eth_event_type event, void *cb_arg, void *ret_param)</code></pre><h3>Enumerations</h3><p>enum rte_eth_link_connector { RTE_ETH_LINK_CONNECTOR_NONE = 0, RTE_ETH_LINK_CONNECTOR_TP, RTE_ETH_LINK_CONNECTOR_AUI, RTE_ETH_LINK_CONNECTOR_MII, RTE_ETH_LINK_CONNECTOR_FIBER, RTE_ETH_LINK_CONNECTOR_BNC, RTE_ETH_LINK_CONNECTOR_DAC, RTE_ETH_LINK_CONNECTOR_SGMII, RTE_ETH_LINK_CONNECTOR_QSGMII, RTE_ETH_LINK_CONNECTOR_XFI, RTE_ETH_LINK_CONNECTOR_SFI, RTE_ETH_LINK_CONNECTOR_XLAUI, RTE_ETH_LINK_CONNECTOR_GAUI, RTE_ETH_LINK_CONNECTOR_XAUI, RTE_ETH_LINK_CONNECTOR_CAUI, RTE_ETH_LINK_CONNECTOR_LAUI, RTE_ETH_LINK_CONNECTOR_SFP, RTE_ETH_LINK_CONNECTOR_SFP_PLUS, RTE_ETH_LINK_CONNECTOR_SFP28, RTE_ETH_LINK_CONNECTOR_SFP_DD, RTE_ETH_LINK_CONNECTOR_QSFP, RTE_ETH_LINK_CONNECTOR_QSFP_PLUS, RTE_ETH_LINK_CONNECTOR_QSFP28, RTE_ETH_LINK_CONNECTOR_QSFP56, RTE_ETH_LINK_CONNECTOR_QSFP_DD, RTE_ETH_LINK_CONNECTOR_OTHER = 63 } enum rte_eth_rx_mq_mode { RTE_ETH_MQ_RX_NONE = 0, RTE_ETH_MQ_RX_RSS = RTE_ETH_MQ_RX_RSS_FLAG, RTE_ETH_MQ_RX_DCB = RTE_ETH_MQ_RX_DCB_FLAG, RTE_ETH_MQ_RX_DCB_RSS = RTE_ETH_MQ_RX_RSS_FLAG | RTE_ETH_MQ_RX_DCB_FLAG, RTE_ETH_MQ_RX_VMDQ_ONLY = RTE_ETH_MQ_RX_VMDQ_FLAG, RTE_ETH_MQ_RX_VMDQ_RSS = RTE_ETH_MQ_RX_RSS_FLAG | RTE_ETH_MQ_RX_VMDQ_FLAG, RTE_ETH_MQ_RX_VMDQ_DCB = RTE_ETH_MQ_RX_VMDQ_FLAG | RTE_ETH_MQ_RX_DCB_FLAG, RTE_ETH_MQ_RX_VMDQ_DCB_RSS } enum rte_eth_tx_mq_mode { RTE_ETH_MQ_TX_NONE = 0, RTE_ETH_MQ_TX_DCB, RTE_ETH_MQ_TX_VMDQ_DCB, RTE_ETH_MQ_TX_VMDQ_ONLY } enum rte_vlan_type { } enum rte_eth_hash_function { RTE_ETH_HASH_FUNCTION_DEFAULT = 0, RTE_ETH_HASH_FUNCTION_TOEPLITZ, RTE_ETH_HASH_FUNCTION_SIMPLE_XOR, RTE_ETH_HASH_FUNCTION_SYMMETRIC_TOEPLITZ, RTE_ETH_HASH_FUNCTION_SYMMETRIC_TOEPLITZ_SORT, RTE_ETH_HASH_FUNCTION_MAX } enum rte_eth_nb_tcs { RTE_ETH_4_TCS = 4, RTE_ETH_8_TCS = 8 } enum rte_eth_nb_pools { RTE_ETH_8_POOLS = 8, RTE_ETH_16_POOLS = 16, RTE_ETH_32_POOLS = 32, RTE_ETH_64_POOLS = 64 } enum rte_eth_fc_mode { RTE_ETH_FC_NONE = 0, RTE_ETH_FC_RX_PAUSE, RTE_ETH_FC_TX_PAUSE, RTE_ETH_FC_FULL } enum rte_eth_tunnel_type enum rte_eth_representor_type { RTE_ETH_REPRESENTOR_NONE, RTE_ETH_REPRESENTOR_VF, RTE_ETH_REPRESENTOR_SF, RTE_ETH_REPRESENTOR_PF } enum rte_eth_err_handle_mode { RTE_ETH_ERROR_HANDLE_MODE_NONE, RTE_ETH_ERROR_HANDLE_MODE_PASSIVE, RTE_ETH_ERROR_HANDLE_MODE_PROACTIVE } enum rte_eth_fec_mode { RTE_ETH_FEC_NOFEC = 0, RTE_ETH_FEC_AUTO, RTE_ETH_FEC_BASER, RTE_ETH_FEC_RS, RTE_ETH_FEC_LLRS } enum rte_eth_dev_state { RTE_ETH_DEV_UNUSED = 0, RTE_ETH_DEV_ATTACHED, RTE_ETH_DEV_REMOVED } enum rte_eth_event_macsec_subtype { RTE_ETH_SUBEVENT_MACSEC_UNKNOWN, RTE_ETH_SUBEVENT_MACSEC_RX_SECTAG_V_EQ1, RTE_ETH_SUBEVENT_MACSEC_RX_SECTAG_E_EQ0_C_EQ1, RTE_ETH_SUBEVENT_MACSEC_RX_SECTAG_SL_GTE48, RTE_ETH_SUBEVENT_MACSEC_RX_SECTAG_ES_EQ1_SC_EQ1, RTE_ETH_SUBEVENT_MACSEC_RX_SECTAG_SC_EQ1_SCB_EQ1 } enum rte_eth_event_macsec_type { RTE_ETH_EVENT_MACSEC_UNKNOWN, RTE_ETH_EVENT_MACSEC_SECTAG_VAL_ERR, RTE_ETH_EVENT_MACSEC_RX_SA_PN_HARD_EXP, RTE_ETH_EVENT_MACSEC_RX_SA_PN_SOFT_EXP, RTE_ETH_EVENT_MACSEC_TX_SA_PN_HARD_EXP, RTE_ETH_EVENT_MACSEC_TX_SA_PN_SOFT_EXP, RTE_ETH_EVENT_MACSEC_SA_NOT_VALID } enum rte_eth_event_ipsec_subtype { RTE_ETH_EVENT_IPSEC_PMD_ERROR_START = -256, RTE_ETH_EVENT_IPSEC_PMD_ERROR_END = -1, RTE_ETH_EVENT_IPSEC_UNKNOWN = 0, RTE_ETH_EVENT_IPSEC_ESN_OVERFLOW, RTE_ETH_EVENT_IPSEC_SA_TIME_EXPIRY, RTE_ETH_EVENT_IPSEC_SA_BYTE_EXPIRY, RTE_ETH_EVENT_IPSEC_SA_PKT_EXPIRY, RTE_ETH_EVENT_IPSEC_SA_BYTE_HARD_EXPIRY, RTE_ETH_EVENT_IPSEC_SA_PKT_HARD_EXPIRY, RTE_ETH_EVENT_IPSEC_MAX } enum rte_eth_event_type { RTE_ETH_EVENT_UNKNOWN, RTE_ETH_EVENT_INTR_LSC, RTE_ETH_EVENT_QUEUE_STATE, RTE_ETH_EVENT_INTR_RESET, RTE_ETH_EVENT_VF_MBOX, RTE_ETH_EVENT_MACSEC, RTE_ETH_EVENT_INTR_RMV, RTE_ETH_EVENT_NEW, RTE_ETH_EVENT_DESTROY, RTE_ETH_EVENT_IPSEC, RTE_ETH_EVENT_FLOW_AGED, RTE_ETH_EVENT_RX_AVAIL_THRESH, RTE_ETH_EVENT_ERR_RECOVERING, RTE_ETH_EVENT_RECOVERY_SUCCESS, RTE_ETH_EVENT_RECOVERY_FAILED, RTE_ETH_EVENT_MAX } enum rte_eth_cman_obj { RTE_ETH_CMAN_OBJ_RX_QUEUE = RTE_BIT32(0), RTE_ETH_CMAN_OBJ_RX_QUEUE_MEMPOOL = RTE_BIT32(1) }</p><h3>Functions</h3><pre><code>int rte_eth_iterator_init (struct rte_dev_iterator *iter, const char *devargs)
uint16_t rte_eth_iterator_next (struct rte_dev_iterator *iter)
void rte_eth_iterator_cleanup (struct rte_dev_iterator *iter)
static uint64_t rte_eth_rss_hf_refine (uint64_t rss_hf)
uint64_t rte_eth_find_next_owned_by (uint16_t port_id, const uint64_t owner_id)
uint16_t rte_eth_find_next (uint16_t port_id)
uint16_t rte_eth_find_next_of (uint16_t port_id_start, const struct rte_device *parent)
uint16_t rte_eth_find_next_sibling (uint16_t port_id_start, uint16_t ref_port_id)
int rte_eth_dev_owner_new (uint64_t *owner_id)
int rte_eth_dev_owner_set (const uint16_t port_id, const struct rte_eth_dev_owner *owner)
int rte_eth_dev_owner_unset (const uint16_t port_id, const uint64_t owner_id)
int rte_eth_dev_owner_delete (const uint64_t owner_id)
int rte_eth_dev_owner_get (const uint16_t port_id, struct rte_eth_dev_owner *owner)
uint16_t rte_eth_dev_count_avail (void)
uint16_t rte_eth_dev_count_total (void)
uint32_t rte_eth_speed_bitflag (uint32_t speed, int duplex)
const char * rte_eth_dev_rx_offload_name (uint64_t offload)
const char * rte_eth_dev_tx_offload_name (uint64_t offload)
__rte_experimental const char * rte_eth_dev_capability_name (uint64_t capability)
int rte_eth_dev_configure (uint16_t port_id, uint16_t nb_rx_queue, uint16_t nb_tx_queue, const struct rte_eth_conf *eth_conf)
int rte_eth_dev_is_removed (uint16_t port_id)
int rte_eth_rx_queue_setup (uint16_t port_id, uint16_t rx_queue_id, uint16_t nb_rx_desc, unsigned int socket_id, const struct rte_eth_rxconf *rx_conf, struct rte_mempool *mb_pool)
__rte_experimental int rte_eth_rx_hairpin_queue_setup (uint16_t port_id, uint16_t rx_queue_id, uint16_t nb_rx_desc, const struct rte_eth_hairpin_conf *conf)
int rte_eth_tx_queue_setup (uint16_t port_id, uint16_t tx_queue_id, uint16_t nb_tx_desc, unsigned int socket_id, const struct rte_eth_txconf *tx_conf)
__rte_experimental int rte_eth_tx_hairpin_queue_setup (uint16_t port_id, uint16_t tx_queue_id, uint16_t nb_tx_desc, const struct rte_eth_hairpin_conf *conf)
__rte_experimental int rte_eth_hairpin_get_peer_ports (uint16_t port_id, uint16_t *peer_ports, size_t len, uint32_t direction)
__rte_experimental int rte_eth_hairpin_bind (uint16_t tx_port, uint16_t rx_port)
__rte_experimental int rte_eth_hairpin_unbind (uint16_t tx_port, uint16_t rx_port)
__rte_experimental int rte_eth_dev_count_aggr_ports (uint16_t port_id)
__rte_experimental int rte_eth_dev_map_aggr_tx_affinity (uint16_t port_id, uint16_t tx_queue_id, uint8_t affinity)
int rte_eth_dev_socket_id (uint16_t port_id)
int rte_eth_dev_is_valid_port (uint16_t port_id)
__rte_experimental int rte_eth_rx_queue_is_valid (uint16_t port_id, uint16_t queue_id)
__rte_experimental int rte_eth_tx_queue_is_valid (uint16_t port_id, uint16_t queue_id)
int rte_eth_dev_rx_queue_start (uint16_t port_id, uint16_t rx_queue_id)
int rte_eth_dev_rx_queue_stop (uint16_t port_id, uint16_t rx_queue_id)
int rte_eth_dev_tx_queue_start (uint16_t port_id, uint16_t tx_queue_id)
int rte_eth_dev_tx_queue_stop (uint16_t port_id, uint16_t tx_queue_id)
int rte_eth_dev_start (uint16_t port_id)
int rte_eth_dev_stop (uint16_t port_id)
int rte_eth_dev_set_link_up (uint16_t port_id)
int rte_eth_dev_set_link_down (uint16_t port_id)
int rte_eth_dev_close (uint16_t port_id)
int rte_eth_dev_reset (uint16_t port_id)
int rte_eth_promiscuous_enable (uint16_t port_id)
int rte_eth_promiscuous_disable (uint16_t port_id)
int rte_eth_promiscuous_get (uint16_t port_id)
int rte_eth_allmulticast_enable (uint16_t port_id)
int rte_eth_allmulticast_disable (uint16_t port_id)
int rte_eth_allmulticast_get (uint16_t port_id)
int rte_eth_link_get (uint16_t port_id, struct rte_eth_link *link) __rte_warn_unused_result
int rte_eth_link_get_nowait (uint16_t port_id, struct rte_eth_link *link) __rte_warn_unused_result
__rte_experimental const char * rte_eth_link_speed_to_str (uint32_t link_speed)
__rte_experimental const char * rte_eth_link_connector_to_str (enum rte_eth_link_connector link_connector)
__rte_experimental int rte_eth_link_to_str (char *str, size_t len, const struct rte_eth_link *eth_link)
__rte_experimental int rte_eth_speed_lanes_get (uint16_t port_id, uint32_t *lanes)
__rte_experimental int rte_eth_speed_lanes_set (uint16_t port_id, uint32_t speed_lanes)
__rte_experimental int rte_eth_speed_lanes_get_capability (uint16_t port_id, struct rte_eth_speed_lanes_capa *speed_lanes_capa, unsigned int num)
int rte_eth_stats_get (uint16_t port_id, struct rte_eth_stats *stats)
int rte_eth_stats_reset (uint16_t port_id)
int rte_eth_xstats_get_names (uint16_t port_id, struct rte_eth_xstat_name *xstats_names, unsigned int size)
int rte_eth_xstats_get (uint16_t port_id, struct rte_eth_xstat *xstats, unsigned int n)
int rte_eth_xstats_get_names_by_id (uint16_t port_id, struct rte_eth_xstat_name *xstats_names, unsigned int size, uint64_t *ids)
int rte_eth_xstats_get_by_id (uint16_t port_id, const uint64_t *ids, uint64_t *values, unsigned int size)
int rte_eth_xstats_get_id_by_name (uint16_t port_id, const char *xstat_name, uint64_t *id)
__rte_experimental int rte_eth_xstats_set_counter (uint16_t port_id, uint64_t id, int on_off)
__rte_experimental int rte_eth_xstats_query_state (uint16_t port_id, uint64_t id)
int rte_eth_xstats_reset (uint16_t port_id)
__rte_deprecated int rte_eth_dev_set_tx_queue_stats_mapping (uint16_t port_id, uint16_t tx_queue_id, uint8_t stat_idx)
__rte_deprecated int rte_eth_dev_set_rx_queue_stats_mapping (uint16_t port_id, uint16_t rx_queue_id, uint8_t stat_idx)
int rte_eth_macaddr_get (uint16_t port_id, struct rte_ether_addr *mac_addr)
__rte_experimental int rte_eth_macaddrs_get (uint16_t port_id, struct rte_ether_addr *ma, unsigned int num)
int rte_eth_dev_info_get (uint16_t port_id, struct rte_eth_dev_info *dev_info) __rte_warn_unused_result
__rte_experimental int rte_eth_dev_conf_get (uint16_t port_id, struct rte_eth_conf *dev_conf) __rte_warn_unused_result
int rte_eth_dev_fw_version_get (uint16_t port_id, char *fw_version, size_t fw_size) __rte_warn_unused_result
int rte_eth_dev_get_supported_ptypes (uint16_t port_id, uint32_t ptype_mask, uint32_t *ptypes, int num) __rte_warn_unused_result
int rte_eth_dev_set_ptypes (uint16_t port_id, uint32_t ptype_mask, uint32_t *set_ptypes, unsigned int num)
int rte_eth_dev_get_mtu (uint16_t port_id, uint16_t *mtu)
int rte_eth_dev_set_mtu (uint16_t port_id, uint16_t mtu)
int rte_eth_dev_vlan_filter (uint16_t port_id, uint16_t vlan_id, int on)
int rte_eth_dev_set_vlan_strip_on_queue (uint16_t port_id, uint16_t rx_queue_id, int on)
int rte_eth_dev_set_vlan_ether_type (uint16_t port_id, enum rte_vlan_type vlan_type, uint16_t tag_type)
int rte_eth_dev_set_vlan_offload (uint16_t port_id, int offload_mask)
int rte_eth_dev_get_vlan_offload (uint16_t port_id)
int rte_eth_dev_set_vlan_pvid (uint16_t port_id, uint16_t pvid, int on)
__rte_experimental int rte_eth_rx_avail_thresh_set (uint16_t port_id, uint16_t queue_id, uint8_t avail_thresh)
__rte_experimental int rte_eth_rx_avail_thresh_query (uint16_t port_id, uint16_t *queue_id, uint8_t *avail_thresh)
int rte_eth_tx_buffer_init (struct rte_eth_dev_tx_buffer *buffer, uint16_t size)
int rte_eth_tx_buffer_set_err_callback (struct rte_eth_dev_tx_buffer *buffer, buffer_tx_error_fn callback, void *userdata)
void rte_eth_tx_buffer_drop_callback (struct rte_mbuf **pkts, uint16_t unsent, void *userdata)
void rte_eth_tx_buffer_count_callback (struct rte_mbuf **pkts, uint16_t unsent, void *userdata)
int rte_eth_tx_done_cleanup (uint16_t port_id, uint16_t queue_id, uint32_t free_cnt)
int rte_eth_dev_callback_register (uint16_t port_id, enum rte_eth_event_type event, rte_eth_dev_cb_fn cb_fn, void *cb_arg)
int rte_eth_dev_callback_unregister (uint16_t port_id, enum rte_eth_event_type event, rte_eth_dev_cb_fn cb_fn, void *cb_arg)
int rte_eth_dev_rx_intr_enable (uint16_t port_id, uint16_t queue_id)
int rte_eth_dev_rx_intr_disable (uint16_t port_id, uint16_t queue_id)
int rte_eth_dev_rx_intr_ctl (uint16_t port_id, int epfd, int op, void *data)
int rte_eth_dev_rx_intr_ctl_q (uint16_t port_id, uint16_t queue_id, int epfd, int op, void *data)
int rte_eth_dev_rx_intr_ctl_q_get_fd (uint16_t port_id, uint16_t queue_id)
int rte_eth_led_on (uint16_t port_id)
int rte_eth_led_off (uint16_t port_id)
__rte_experimental int rte_eth_fec_get_capability (uint16_t port_id, struct rte_eth_fec_capa *speed_fec_capa, unsigned int num)
__rte_experimental int rte_eth_fec_get (uint16_t port_id, uint32_t *fec_capa)
__rte_experimental int rte_eth_fec_set (uint16_t port_id, uint32_t fec_capa)
int rte_eth_dev_flow_ctrl_get (uint16_t port_id, struct rte_eth_fc_conf *fc_conf)
int rte_eth_dev_flow_ctrl_set (uint16_t port_id, struct rte_eth_fc_conf *fc_conf)
int rte_eth_dev_priority_flow_ctrl_set (uint16_t port_id, struct rte_eth_pfc_conf *pfc_conf)
int rte_eth_dev_mac_addr_add (uint16_t port_id, struct rte_ether_addr *mac_addr, uint32_t pool)
__rte_experimental int rte_eth_dev_priority_flow_ctrl_queue_info_get (uint16_t port_id, struct rte_eth_pfc_queue_info *pfc_queue_info)
__rte_experimental int rte_eth_dev_priority_flow_ctrl_queue_configure (uint16_t port_id, struct rte_eth_pfc_queue_conf *pfc_queue_conf)
int rte_eth_dev_mac_addr_remove (uint16_t port_id, struct rte_ether_addr *mac_addr)
int rte_eth_dev_default_mac_addr_set (uint16_t port_id, struct rte_ether_addr *mac_addr)
int rte_eth_dev_rss_reta_update (uint16_t port_id, struct rte_eth_rss_reta_entry64 *reta_conf, uint16_t reta_size)
int rte_eth_dev_rss_reta_query (uint16_t port_id, struct rte_eth_rss_reta_entry64 *reta_conf, uint16_t reta_size)
int rte_eth_dev_uc_hash_table_set (uint16_t port_id, struct rte_ether_addr *addr, uint8_t on)
int rte_eth_dev_uc_all_hash_table_set (uint16_t port_id, uint8_t on)
int rte_eth_set_queue_rate_limit (uint16_t port_id, uint16_t queue_idx, uint32_t tx_rate)
int rte_eth_dev_rss_hash_update (uint16_t port_id, struct rte_eth_rss_conf *rss_conf)
int rte_eth_dev_rss_hash_conf_get (uint16_t port_id, struct rte_eth_rss_conf *rss_conf)
__rte_experimental const char * rte_eth_dev_rss_algo_name (enum rte_eth_hash_function rss_algo)
__rte_experimental int rte_eth_find_rss_algo (const char *name, uint32_t *algo)
int rte_eth_dev_udp_tunnel_port_add (uint16_t port_id, struct rte_eth_udp_tunnel *tunnel_udp)
int rte_eth_dev_udp_tunnel_port_delete (uint16_t port_id, struct rte_eth_udp_tunnel *tunnel_udp)
int rte_eth_dev_get_dcb_info (uint16_t port_id, struct rte_eth_dcb_info *dcb_info)
const struct rte_eth_rxtx_callback * rte_eth_add_rx_callback (uint16_t port_id, uint16_t queue_id, rte_rx_callback_fn fn, void *user_param)
const struct rte_eth_rxtx_callback * rte_eth_add_first_rx_callback (uint16_t port_id, uint16_t queue_id, rte_rx_callback_fn fn, void *user_param)
const struct rte_eth_rxtx_callback * rte_eth_add_tx_callback (uint16_t port_id, uint16_t queue_id, rte_tx_callback_fn fn, void *user_param)
int rte_eth_remove_rx_callback (uint16_t port_id, uint16_t queue_id, const struct rte_eth_rxtx_callback *user_cb)
int rte_eth_remove_tx_callback (uint16_t port_id, uint16_t queue_id, const struct rte_eth_rxtx_callback *user_cb)
int rte_eth_rx_queue_info_get (uint16_t port_id, uint16_t queue_id, struct rte_eth_rxq_info *qinfo)
int rte_eth_tx_queue_info_get (uint16_t port_id, uint16_t queue_id, struct rte_eth_txq_info *qinfo)
__rte_experimental int rte_eth_recycle_rx_queue_info_get (uint16_t port_id, uint16_t queue_id, struct rte_eth_recycle_rxq_info *recycle_rxq_info)
int rte_eth_rx_burst_mode_get (uint16_t port_id, uint16_t queue_id, struct rte_eth_burst_mode *mode)
int rte_eth_tx_burst_mode_get (uint16_t port_id, uint16_t queue_id, struct rte_eth_burst_mode *mode)
__rte_experimental int rte_eth_get_monitor_addr (uint16_t port_id, uint16_t queue_id, struct rte_power_monitor_cond *pmc)
__rte_experimental int rte_eth_dev_get_reg_info_ext (uint16_t port_id, struct rte_dev_reg_info *info)
int rte_eth_dev_get_reg_info (uint16_t port_id, struct rte_dev_reg_info *info) __rte_warn_unused_result
int rte_eth_dev_get_eeprom_length (uint16_t port_id)
int rte_eth_dev_get_eeprom (uint16_t port_id, struct rte_dev_eeprom_info *info)
int rte_eth_dev_set_eeprom (uint16_t port_id, struct rte_dev_eeprom_info *info)
__rte_experimental int rte_eth_dev_get_module_info (uint16_t port_id, struct rte_eth_dev_module_info *modinfo) __rte_warn_unused_result
__rte_experimental int rte_eth_dev_get_module_eeprom (uint16_t port_id, struct rte_dev_eeprom_info *info) __rte_warn_unused_result
int rte_eth_dev_set_mc_addr_list (uint16_t port_id, struct rte_ether_addr *mc_addr_set, uint32_t nb_mc_addr)
int rte_eth_timesync_enable (uint16_t port_id)
int rte_eth_timesync_disable (uint16_t port_id)
int rte_eth_timesync_read_rx_timestamp (uint16_t port_id, struct timespec *timestamp, uint32_t flags)
int rte_eth_timesync_read_tx_timestamp (uint16_t port_id, struct timespec *timestamp)
int rte_eth_timesync_adjust_time (uint16_t port_id, int64_t delta)
__rte_experimental int rte_eth_timesync_adjust_freq (uint16_t port_id, int64_t ppm)
int rte_eth_timesync_read_time (uint16_t port_id, struct timespec *time)
int rte_eth_timesync_write_time (uint16_t port_id, const struct timespec *time)
__rte_experimental int rte_eth_read_clock (uint16_t port_id, uint64_t *clock)
int rte_eth_dev_get_port_by_name (const char *name, uint16_t *port_id)
int rte_eth_dev_get_name_by_port (uint16_t port_id, char *name)
int rte_eth_dev_adjust_nb_rx_tx_desc (uint16_t port_id, uint16_t *nb_rx_desc, uint16_t *nb_tx_desc)
int rte_eth_dev_pool_ops_supported (uint16_t port_id, const char *pool)
void * rte_eth_dev_get_sec_ctx (uint16_t port_id)
__rte_experimental int rte_eth_dev_hairpin_capability_get (uint16_t port_id, struct rte_eth_hairpin_cap *cap)
__rte_experimental int rte_eth_representor_info_get (uint16_t port_id, struct rte_eth_representor_info *info)
int rte_eth_rx_metadata_negotiate (uint16_t port_id, uint64_t *features)
__rte_experimental int rte_eth_ip_reassembly_capability_get (uint16_t port_id, struct rte_eth_ip_reassembly_params *capa)
__rte_experimental int rte_eth_ip_reassembly_conf_get (uint16_t port_id, struct rte_eth_ip_reassembly_params *conf)
__rte_experimental int rte_eth_ip_reassembly_conf_set (uint16_t port_id, const struct rte_eth_ip_reassembly_params *conf)
__rte_experimental int rte_eth_dev_priv_dump (uint16_t port_id, FILE *file)
__rte_experimental int rte_eth_rx_descriptor_dump (uint16_t port_id, uint16_t queue_id, uint16_t offset, uint16_t num, FILE *file)
__rte_experimental int rte_eth_tx_descriptor_dump (uint16_t port_id, uint16_t queue_id, uint16_t offset, uint16_t num, FILE *file)
__rte_experimental int rte_eth_cman_info_get (uint16_t port_id, struct rte_eth_cman_info *info)
__rte_experimental int rte_eth_cman_config_init (uint16_t port_id, struct rte_eth_cman_config *config)
__rte_experimental int rte_eth_cman_config_set (uint16_t port_id, const struct rte_eth_cman_config *config)
__rte_experimental int rte_eth_cman_config_get (uint16_t port_id, struct rte_eth_cman_config *config)
static uint16_t rte_eth_rx_burst (uint16_t port_id, uint16_t queue_id, struct rte_mbuf **rx_pkts, const uint16_t nb_pkts)
static int rte_eth_rx_queue_count (uint16_t port_id, uint16_t queue_id)
static int rte_eth_rx_descriptor_status (uint16_t port_id, uint16_t queue_id, uint16_t offset)
static int rte_eth_tx_descriptor_status (uint16_t port_id, uint16_t queue_id, uint16_t offset)
static uint16_t rte_eth_tx_burst (uint16_t port_id, uint16_t queue_id, struct rte_mbuf **tx_pkts, uint16_t nb_pkts)
static uint16_t rte_eth_tx_prepare (uint16_t port_id, uint16_t queue_id, struct rte_mbuf **tx_pkts, uint16_t nb_pkts)
static uint16_t rte_eth_tx_buffer_flush (uint16_t port_id, uint16_t queue_id, struct rte_eth_dev_tx_buffer *buffer)
static __rte_always_inline uint16_t rte_eth_tx_buffer (uint16_t port_id, uint16_t queue_id, struct rte_eth_dev_tx_buffer *buffer, struct rte_mbuf *tx_pkt)
static __rte_experimental uint16_t rte_eth_recycle_mbufs (uint16_t rx_port_id, uint16_t rx_queue_id, uint16_t tx_port_id, uint16_t tx_queue_id, struct rte_eth_recycle_rxq_info *recycle_rxq_info)
__rte_experimental int rte_eth_buffer_split_get_supported_hdr_ptypes (uint16_t port_id, uint32_t *ptypes, int num) __rte_warn_unused_result
static __rte_experimental int rte_eth_tx_queue_count (uint16_t port_id, uint16_t queue_id)</code></pre><h2>Detailed Description</h2>
<p>RTE Ethernet Device API</p>

<p>The Ethernet Device API is composed of two parts:</p>

<ul> <li>The application-oriented Ethernet API that includes functions to setup an Ethernet device (configure it, setup its Rx and Tx queues and start it), to get its MAC address, the speed and the status of its physical link, to receive and to transmit packets, and so on.</li> <li>The driver-oriented Ethernet API that exports functions allowing an Ethernet Poll Mode Driver (PMD) to allocate an Ethernet device instance, create memzone for HW rings and process registered callbacks, and so on. PMDs should include ethdev_driver.h instead of this header.</li>
</ul>
<p>By default, all the functions of the Ethernet Device API exported by a PMD are lock-free functions which assume to not be invoked in parallel on different logical cores to work on the same target object. For instance, the receive function of a PMD cannot be invoked in parallel on two logical cores to poll the same Rx queue [of the same port]. Of course, this function can be invoked in parallel by different logical cores on different Rx queues. It is the responsibility of the upper level application to enforce this rule.</p>

<p>If needed, parallel accesses by multiple logical cores to shared queues shall be explicitly protected by dedicated inline lock-aware functions built on top of their corresponding lock-free functions of the PMD API.</p>

<p>In all functions of the Ethernet API, the Ethernet device is designated by an integer &gt;= 0 named the device port identifier.</p>

<p>At the Ethernet driver level, Ethernet devices are represented by a generic data structure of type <i>rte_eth_dev</i>.</p>

<p>Ethernet devices are dynamically registered during the PCI probing phase performed at EAL initialization time. When an Ethernet device is being probed, an <i>rte_eth_dev</i> structure and a new port identifier are allocated for that device. Then, the eth_dev_init() function supplied by the Ethernet driver matching the probed PCI device is invoked to properly initialize the device.</p>

<p>The role of the device init function consists of resetting the hardware, checking access to Non-volatile Memory (NVM), reading the MAC address from NVM etc.</p>

<p>If the device init operation is successful, the correspondence between the port identifier assigned to the new device and its associated <i>rte_eth_dev</i> structure is effectively registered. Otherwise, both the <i>rte_eth_dev</i> structure and the port identifier are freed.</p>

<p>The functions exported by the application Ethernet API to setup a device designated by its port identifier must be invoked in the following order:</p>
<ul> <li><b>rte_eth_dev_configure()</b></li> <li><b>rte_eth_tx_queue_setup()</b></li> <li><b>rte_eth_rx_queue_setup()</b></li> <li><b>rte_eth_dev_start()</b></li>
</ul>
<p>Then, the network application can invoke, in any order, the functions exported by the Ethernet API to get the MAC address of a given device, to get the speed and the status of a device physical link, to receive/transmit [burst of] packets, and so on.</p>

<p>If the application wants to change the configuration (i.e. call <b>rte_eth_dev_configure()</b>, <b>rte_eth_tx_queue_setup()</b>, or <b>rte_eth_rx_queue_setup()</b>), it must call <b>rte_eth_dev_stop()</b> first to stop the device and then do the reconfiguration before calling <b>rte_eth_dev_start()</b> again. The transmit and receive functions should not be invoked when the device or the queue is stopped.</p>

<p>Please note that some configuration is not stored between calls to <b>rte_eth_dev_stop()</b>/rte_eth_dev_start(). The following configuration will be retained:</p>

<pre>- MTU
- flow control settings
- receive mode configuration (promiscuous mode, all-multicast mode,
  hardware checksum mode, RSS/VMDq settings etc.)
- VLAN filtering configuration
- default MAC address
- MAC addresses supplied to MAC address array
- flow director filtering mode (but not filtering rules)
- NIC queue statistics mappings
</pre>
<p>The following configuration may be retained or not depending on the device capabilities:</p>

<pre>- flow rules
- flow-related shared objects, e.g. indirect actions
</pre>
<p>Any other configuration will not be stored and will need to be re-entered before a call to <b>rte_eth_dev_start()</b>.</p>

<p>Finally, a network application can close an Ethernet device by invoking the <b>rte_eth_dev_close()</b> function.</p>

<p>Each function of the application Ethernet API invokes a specific function of the PMD that controls the target device designated by its port identifier. For this purpose, all device-specific functions of an Ethernet driver are supplied through a set of pointers contained in a generic structure of type <i>eth_dev_ops</i>. The address of the <i>eth_dev_ops</i> structure is stored in the <i>rte_eth_dev</i> structure by the device init function of the Ethernet driver, which is invoked during the PCI probing phase, as explained earlier.</p>

<p>In other words, each function of the Ethernet API simply retrieves the <i>rte_eth_dev</i> structure associated with the device port identifier and performs an indirect invocation of the corresponding driver function supplied in the <i>eth_dev_ops</i> structure of the <i>rte_eth_dev</i> structure.</p>

<p>For performance reasons, the address of the burst-oriented Rx and Tx functions of the Ethernet driver are not contained in the <i>eth_dev_ops</i> structure. Instead, they are directly stored at the beginning of the <i>rte_eth_dev</i> structure to avoid an extra indirect memory access during their invocation.</p>

<p>RTE Ethernet device drivers do not use interrupts for transmitting or receiving. Instead, Ethernet drivers export Poll-Mode receive and transmit functions to applications. Both receive and transmit functions are packet-burst oriented to minimize their cost per packet through the following optimizations:</p>

<ul> <li>Sharing among multiple packets the incompressible cost of the invocation of receive/transmit functions.</li> <li>Enabling receive/transmit functions to take advantage of burst-oriented hardware features (L1 cache, prefetch instructions, NIC head/tail registers) to minimize the number of CPU cycles per packet, for instance, by avoiding useless read memory accesses to ring descriptors, or by systematically using arrays of pointers that exactly fit L1 cache line boundaries and sizes.</li>
</ul>
<p>The burst-oriented receive function does not provide any error notification, to avoid the corresponding overhead. As a hint, the upper-level application might check the status of the device link once being systematically returned a 0 value by the receive function of the driver for a given number of tries.</p>
<p>Definition in file <b>rte_ethdev.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_ETH_FOREACH_MATCHING_DEV( id, devargs, iter)</h3>
<p><b>Value:</b></p>
<pre>    for (rte_eth_iterator_init(iter, devargs), \
         id = rte_eth_iterator_next(iter); \
         id != RTE_MAX_ETHPORTS; \
         id = rte_eth_iterator_next(iter))</pre>

<p>Macro to iterate over all ethdev ports matching some devargs.</p>

<p>If a break is done before the end of the loop, the function <b>rte_eth_iterator_cleanup()</b> must be called.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Iterated port ID of type uint16_t.
<br/>
<i>devargs</i> Device parameters input as string of type char*.
<br/>
<i>iter</i> Iterator handle of type struct <b>rte_dev_iterator</b>, used internally.</p>
<p>Definition at line <b>247</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_AUTONEG 0</h3>
<p>Autonegotiate (all speeds)</p>
<p>Definition at line <b>280</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_FIXED <b>RTE_BIT32</b>(0)</h3>
<p>Disable autoneg (fixed speed)</p>
<p>Definition at line <b>281</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_10M_HD <b>RTE_BIT32</b>(1)</h3>
<p>10 Mbps half-duplex</p>
<p>Definition at line <b>282</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_10M <b>RTE_BIT32</b>(2)</h3>
<p>10 Mbps full-duplex</p>
<p>Definition at line <b>283</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_100M_HD <b><a href="/docs/linux/man/3-rte_bit32/">RTE_BIT32</a></b>(3)</h3>
<p>100 Mbps half-duplex</p>
<p>Definition at line <b>284</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_100M <b>RTE_BIT32</b>(4)</h3>
<p>100 Mbps full-duplex</p>
<p>Definition at line <b>285</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_1G <b>RTE_BIT32</b>(5)</h3>
<p>1 Gbps</p>
<p>Definition at line <b>286</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_2_5G <b>RTE_BIT32</b>(6)</h3>
<p>2.5 Gbps</p>
<p>Definition at line <b>287</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_5G <b>RTE_BIT32</b>(7)</h3>
<p>5 Gbps</p>
<p>Definition at line <b>288</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_10G <b>RTE_BIT32</b>(8)</h3>
<p>10 Gbps</p>
<p>Definition at line <b>289</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_20G <b>RTE_BIT32</b>(9)</h3>
<p>20 Gbps</p>
<p>Definition at line <b>290</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_25G <b>RTE_BIT32</b>(10)</h3>
<p>25 Gbps</p>
<p>Definition at line <b>291</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_40G <b>RTE_BIT32</b>(11)</h3>
<p>40 Gbps</p>
<p>Definition at line <b>292</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_50G <b>RTE_BIT32</b>(12)</h3>
<p>50 Gbps</p>
<p>Definition at line <b>293</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_56G <b>RTE_BIT32</b>(13)</h3>
<p>56 Gbps</p>
<p>Definition at line <b>294</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_100G <b>RTE_BIT32</b>(14)</h3>
<p>100 Gbps</p>
<p>Definition at line <b>295</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_200G <b>RTE_BIT32</b>(15)</h3>
<p>200 Gbps</p>
<p>Definition at line <b>296</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_400G <b>RTE_BIT32</b>(16)</h3>
<p>400 Gbps</p>
<p>Definition at line <b>297</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_SPEED_800G <b>RTE_BIT32</b>(17)</h3>
<p>800 Gbps</p>
<p>Definition at line <b>298</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_NONE 0</h3>
<p>Not defined</p>
<p>Definition at line <b>304</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_10M 10</h3>
<p>10 Mbps</p>
<p>Definition at line <b>305</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_100M 100</h3>
<p>100 Mbps</p>
<p>Definition at line <b>306</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_1G 1000</h3>
<p>1 Gbps</p>
<p>Definition at line <b>307</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_2_5G 2500</h3>
<p>2.5 Gbps</p>
<p>Definition at line <b>308</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_5G 5000</h3>
<p>5 Gbps</p>
<p>Definition at line <b>309</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_10G 10000</h3>
<p>10 Gbps</p>
<p>Definition at line <b>310</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_20G 20000</h3>
<p>20 Gbps</p>
<p>Definition at line <b>311</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_25G 25000</h3>
<p>25 Gbps</p>
<p>Definition at line <b>312</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_40G 40000</h3>
<p>40 Gbps</p>
<p>Definition at line <b>313</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_50G 50000</h3>
<p>50 Gbps</p>
<p>Definition at line <b>314</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_56G 56000</h3>
<p>56 Gbps</p>
<p>Definition at line <b>315</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_100G 100000</h3>
<p>100 Gbps</p>
<p>Definition at line <b>316</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_200G 200000</h3>
<p>200 Gbps</p>
<p>Definition at line <b>317</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_400G 400000</h3>
<p>400 Gbps</p>
<p>Definition at line <b>318</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_800G 800000</h3>
<p>800 Gbps</p>
<p>Definition at line <b>319</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_NUM_UNKNOWN UINT32_MAX</h3>
<p>Unknown</p>
<p>Definition at line <b>320</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_HALF_DUPLEX 0</h3>
<p>Half-duplex connection (see link_duplex).</p>
<p>Definition at line <b>379</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_FULL_DUPLEX 1</h3>
<p>Full-duplex connection (see link_duplex).</p>
<p>Definition at line <b>380</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_DOWN 0</h3>
<p>Link is down (see link_status).</p>
<p>Definition at line <b>381</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_UP 1</h3>
<p>Link is up (see link_status).</p>
<p>Definition at line <b>382</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_FIXED 0</h3>
<p>No autonegotiation (see link_autoneg).</p>
<p>Definition at line <b>383</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_AUTONEG 1</h3>
<p>Autonegotiated (see link_autoneg).</p>
<p>Definition at line <b>384</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_LINK_MAX_STR_LEN 40</h3>
<p>Max length of default link string.</p>
<p>Definition at line <b>385</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_SPEED_LANES_TO_CAPA( x)</h3>
<p><b>Value:</b></p>
<pre>RTE_BIT32(x)</pre>

<p>Translate from link speed lanes to speed lanes capabilities.</p>
<p>Definition at line <b>389</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_MQ_RX_RSS_FLAG <b>RTE_BIT32</b>(0)</h3>
<p>Enable RSS.</p>
<p><b>See also</b></p>
<p><b>rte_eth_rss_conf</b></p>
<p>Definition at line <b>410</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_MQ_RX_DCB_FLAG <b>RTE_BIT32</b>(1)</h3>
<p>Enable DCB.</p>
<p>Definition at line <b>411</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_MQ_RX_VMDQ_FLAG <b>RTE_BIT32</b>(2)</h3>
<p>Enable VMDq.</p>
<p>Definition at line <b>412</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_FLOW_PORT 18</h3>
<p>Consider device port number as a flow differentiator</p>
<p>Definition at line <b>572</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_FLOW_VXLAN 19</h3>
<p>VXLAN protocol based flow</p>
<p>Definition at line <b>573</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_FLOW_GENEVE 20</h3>
<p>GENEVE protocol based flow</p>
<p>Definition at line <b>574</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_FLOW_NVGRE 21</h3>
<p>NVGRE protocol based flow</p>
<p>Definition at line <b>575</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_FLOW_VXLAN_GPE 22</h3>
<p>VXLAN-GPE protocol based flow</p>
<p>Definition at line <b>576</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_FLOW_GTPU 23</h3>
<p>GTPU protocol based flow</p>
<p>Definition at line <b>577</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RSS_L4_CHKSUM <b>RTE_BIT64</b>(35)</h3>
<p>The RTE_ETH_RSS_L4_CHKSUM works on checksum field of any L4 header. It is similar to RTE_ETH_RSS_PORT that they don't specify the specific type of L4 header. This macro is defined to replace some specific L4 (TCP/UDP/SCTP) checksum type for constructing the use of RSS offload bits.</p>

<p>Due to above reason, some old APIs (and configuration) don't support RTE_ETH_RSS_L4_CHKSUM. The rte_flow RSS API supports it.</p>

<p>For the case that checksum is not used in an UDP header, it takes the reserved value 0 as input for the hash function.</p>
<p>Definition at line <b>629</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RSS_IB_BTH <b>RTE_BIT64</b>(38)</h3>
<p>RSS with RoCE InfiniBand BTH (Base Transport Header)</p>
<p>Definition at line <b>635</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RSS_LEVEL_PMD_DEFAULT (UINT64_C(0) &lt;&lt; 50)</h3>
<p>level 0, requests the default behavior. Depending on the packet type, it can mean outermost, innermost, anything in between or even no RSS. It basically stands for the innermost encapsulation level RSS can be performed on according to PMD and device capabilities.</p>
<p>Definition at line <b>679</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RSS_LEVEL_OUTERMOST (UINT64_C(1) &lt;&lt; 50)</h3>
<p>level 1, requests RSS to be performed on the outermost packet encapsulation level.</p>
<p>Definition at line <b>685</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RSS_LEVEL_INNERMOST (UINT64_C(2) &lt;&lt; 50)</h3>
<p>level 2, requests RSS to be performed on the specified inner packet encapsulation level, from outermost to innermost (lower to higher values).</p>
<p>Definition at line <b>691</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RSS_PROTO_MASK</h3>
<p><b>Value:</b></p>
<pre>    ( \
    RTE_ETH_RSS_IPV4 | \
    RTE_ETH_RSS_FRAG_IPV4 | \
    RTE_ETH_RSS_NONFRAG_IPV4_TCP | \
    RTE_ETH_RSS_NONFRAG_IPV4_UDP | \
    RTE_ETH_RSS_NONFRAG_IPV4_SCTP | \
    RTE_ETH_RSS_NONFRAG_IPV4_OTHER | \
    RTE_ETH_RSS_IPV6 | \
    RTE_ETH_RSS_FRAG_IPV6 | \
    RTE_ETH_RSS_NONFRAG_IPV6_TCP | \
    RTE_ETH_RSS_NONFRAG_IPV6_UDP | \
    RTE_ETH_RSS_NONFRAG_IPV6_SCTP | \
    RTE_ETH_RSS_NONFRAG_IPV6_OTHER | \
    RTE_ETH_RSS_L2_PAYLOAD | \
    RTE_ETH_RSS_IPV6_EX | \
    RTE_ETH_RSS_IPV6_TCP_EX | \
    RTE_ETH_RSS_IPV6_UDP_EX | \
    RTE_ETH_RSS_PORT  | \
    RTE_ETH_RSS_VXLAN | \
    RTE_ETH_RSS_GENEVE | \
    RTE_ETH_RSS_NVGRE | \
    RTE_ETH_RSS_MPLS)</pre>

<p>Mask of valid RSS hash protocols</p>
<p>Definition at line <b>847</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VMDQ_MAX_VLAN_FILTERS 64</h3>
<p>Maximum nb. of VMDq VLAN filters.</p>
<p>Definition at line <b>882</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DCB_NUM_USER_PRIORITIES 8</h3>
<p>Maximum nb. of DCB priorities.</p>
<p>Definition at line <b>883</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VMDQ_DCB_NUM_QUEUES 128</h3>
<p>Maximum nb. of VMDq DCB queues.</p>
<p>Definition at line <b>884</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DCB_NUM_QUEUES 128</h3>
<p>Maximum nb. of DCB queues.</p>
<p>Definition at line <b>885</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DCB_PG_SUPPORT <b>RTE_BIT32</b>(0)</h3>
<p>Priority Group(ETS) support.</p>
<p>Definition at line <b>889</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DCB_PFC_SUPPORT <b>RTE_BIT32</b>(1)</h3>
<p>Priority Flow Control support.</p>
<p>Definition at line <b>890</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VLAN_STRIP_OFFLOAD 0x0001</h3>
<p>VLAN Strip On/Off</p>
<p>Definition at line <b>894</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VLAN_FILTER_OFFLOAD 0x0002</h3>
<p>VLAN Filter On/Off</p>
<p>Definition at line <b>895</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VLAN_EXTEND_OFFLOAD 0x0004</h3>
<p>VLAN Extend On/Off</p>
<p>Definition at line <b>896</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_QINQ_STRIP_OFFLOAD 0x0008</h3>
<p>QINQ Strip On/Off</p>
<p>Definition at line <b>897</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VLAN_STRIP_MASK 0x0001</h3>
<p>VLAN Strip setting mask</p>
<p>Definition at line <b>899</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VLAN_FILTER_MASK 0x0002</h3>
<p>VLAN Filter setting mask</p>
<p>Definition at line <b>900</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VLAN_EXTEND_MASK 0x0004</h3>
<p>VLAN Extend setting mask</p>
<p>Definition at line <b>901</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_QINQ_STRIP_MASK 0x0008</h3>
<p>QINQ Strip setting mask</p>
<p>Definition at line <b>902</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VLAN_ID_MAX 0x0FFF</h3>
<p>VLAN ID is in lower 12 bits</p>
<p>Definition at line <b>903</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_NUM_RECEIVE_MAC_ADDR 128</h3>
<p>Maximum nb. of receive mac addr.</p>
<p>Definition at line <b>907</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VMDQ_NUM_UC_HASH_ARRAY 128</h3>
<p>Maximum nb. of UC hash array.</p>
<p>Definition at line <b>910</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VMDQ_ACCEPT_UNTAG <b>RTE_BIT32</b>(0)</h3>
<p>Accept untagged packets.</p>
<p>Definition at line <b>916</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VMDQ_ACCEPT_HASH_MC <b>RTE_BIT32</b>(1)</h3>
<p>Accept packets in multicast table.</p>
<p>Definition at line <b>918</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VMDQ_ACCEPT_HASH_UC <b>RTE_BIT32</b>(2)</h3>
<p>Accept packets in unicast table.</p>
<p>Definition at line <b>920</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VMDQ_ACCEPT_BROADCAST <b><a href="/docs/linux/man/3-rte_bit32/">RTE_BIT32</a></b>(3)</h3>
<p>Accept broadcast packets.</p>
<p>Definition at line <b>922</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_VMDQ_ACCEPT_MULTICAST <b>RTE_BIT32</b>(4)</h3>
<p>Multicast promiscuous.</p>
<p>Definition at line <b>924</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RX_OFFLOAD_VLAN_STRIP <b>RTE_BIT64</b>(0)</h3>
<p>Rx offload capabilities/configuration of a device or queue.</p>
<p>Definition at line <b>1583</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RX_OFFLOAD_TIMESTAMP <b>RTE_BIT64</b>(14)</h3>
<p>Timestamp is set by the driver in RTE_MBUF_DYNFIELD_TIMESTAMP_NAME and RTE_MBUF_DYNFLAG_RX_TIMESTAMP_NAME is set in ol_flags. The mbuf field and flag are registered when the offload is configured.</p>
<p>Definition at line <b>1599</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_OFFLOAD_VLAN_INSERT <b>RTE_BIT64</b>(0)</h3>
<p>Tx offload capabilities/configuration of a device or queue.</p>
<p>Definition at line <b>1623</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_OFFLOAD_OUTER_IPV4_CKSUM <b>RTE_BIT64</b>(7)</h3>
<p>Used for tunneling packet.</p>
<p>Definition at line <b>1630</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_OFFLOAD_VXLAN_TNL_TSO <b>RTE_BIT64</b>(9)</h3>
<p>Used for tunneling packet.</p>
<p>Definition at line <b>1632</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_OFFLOAD_GRE_TNL_TSO <b>RTE_BIT64</b>(10)</h3>
<p>Used for tunneling packet.</p>
<p>Definition at line <b>1633</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_OFFLOAD_IPIP_TNL_TSO <b>RTE_BIT64</b>(11)</h3>
<p>Used for tunneling packet.</p>
<p>Definition at line <b>1634</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_OFFLOAD_GENEVE_TNL_TSO <b>RTE_BIT64</b>(12)</h3>
<p>Used for tunneling packet.</p>
<p>Definition at line <b>1635</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_OFFLOAD_MT_LOCKFREE <b>RTE_BIT64</b>(14)</h3>
<p>Multiple threads can invoke <b>rte_eth_tx_burst()</b> concurrently on the same Tx queue without SW lock.</p>
<p>Definition at line <b>1641</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_OFFLOAD_MULTI_SEGS <b>RTE_BIT64</b>(15)</h3>
<p>Multi segment send.</p>
<p>Definition at line <b>1643</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_OFFLOAD_MBUF_FAST_FREE <b>RTE_BIT64</b>(16)</h3>
<p>Optimization for fast release of mbufs. When set application must guarantee that per-queue all mbufs come from the same mempool, have refcnt=1, and are direct.</p>

<p><b>See also</b></p>
<p><b>rte_mbuf_raw_free_bulk()</b></p>
<p>Definition at line <b>1651</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_OFFLOAD_UDP_TNL_TSO <b>RTE_BIT64</b>(18)</h3>
<p>Generic UDP tunneled packet TSO. Application must set RTE_MBUF_F_TX_TUNNEL_UDP and other mbuf fields required for tunnel TSO.</p>
<p>Definition at line <b>1658</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_OFFLOAD_IP_TNL_TSO <b>RTE_BIT64</b>(19)</h3>
<p>Generic IP tunneled packet TSO. Application must set RTE_MBUF_F_TX_TUNNEL_IP and other mbuf fields required for tunnel TSO.</p>
<p>Definition at line <b>1664</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_OFFLOAD_OUTER_UDP_CKSUM <b>RTE_BIT64</b>(20)</h3>
<p>Outer UDP checksum. Used for tunneling packet.</p>
<p>Definition at line <b>1666</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_OFFLOAD_SEND_ON_TIMESTAMP <b>RTE_BIT64</b>(21)</h3>
<p>Send on time read from RTE_MBUF_DYNFIELD_TIMESTAMP_NAME if RTE_MBUF_DYNFLAG_TX_TIMESTAMP_NAME is set in ol_flags. The mbuf field and flag are registered when the offload is configured.</p>
<p>Definition at line <b>1672</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_CAPA_RUNTIME_RX_QUEUE_SETUP <b>RTE_BIT64</b>(0)</h3>
<p>Device supports Rx queue setup after device started.</p>
<p>Definition at line <b>1682</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_CAPA_RUNTIME_TX_QUEUE_SETUP <b>RTE_BIT64</b>(1)</h3>
<p>Device supports Tx queue setup after device started.</p>
<p>Definition at line <b>1684</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_CAPA_RXQ_SHARE <b>RTE_BIT64</b>(2)</h3>
<p>Device supports shared Rx queue among ports within Rx domain and switch domain. Mbufs are consumed by shared Rx queue instead of each queue. Multiple groups are supported by share_group of Rx queue configuration. Shared Rx queue is identified by PMD using share_qid of Rx queue configuration. Polling any port in the group receive packets of all member ports, source port identified by mbuf-&gt;port field.</p>
<p>Definition at line <b>1694</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_CAPA_FLOW_RULE_KEEP <b><a href="/docs/linux/man/3-rte_bit64/">RTE_BIT64</a></b>(3)</h3>
<p>Device supports keeping flow rules across restart.</p>
<p>Definition at line <b>1696</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_CAPA_FLOW_SHARED_OBJECT_KEEP <b>RTE_BIT64</b>(4)</h3>
<p>Device supports keeping shared flow objects across restart.</p>
<p>Definition at line <b>1698</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_SWITCH_DOMAIN_ID_INVALID (UINT16_MAX)</h3>
<p>Default values for switch domain ID when ethdev does not support switch domain definitions.</p>
<p>Definition at line <b>1726</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_QUEUE_STATE_STOPPED 0</h3>
<p>Queue stopped.</p>
<p>Definition at line <b>1885</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_QUEUE_STATE_STARTED 1</h3>
<p>Queue started.</p>
<p>Definition at line <b>1886</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_QUEUE_STATE_HAIRPIN 2</h3>
<p>Queue used for hairpin.</p>
<p>Definition at line <b>1887</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_BURST_FLAG_PER_QUEUE <b>RTE_BIT64</b>(0)</h3>
<p>If the queues have different burst mode description, this bit will be set by PMD, then the application can iterate to retrieve burst description for all other queues.</p>
<p>Definition at line <b>1951</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_BURST_MODE_INFO_SIZE 1024</h3>
<p>Maximum size for information</p>
<p>Definition at line <b>1960</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_XSTATS_NAME_SIZE 64</h3>
<p>Maximum name length for extended statistics counters</p>
<p>Definition at line <b>1965</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_FLOW_OPS_THREAD_SAFE <b>RTE_BIT32</b>(0)</h3>
<p>PMD supports thread-safe flow operations</p>
<p>Definition at line <b>2157</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_INTR_LSC <b>RTE_BIT32</b>(1)</h3>
<p>Device supports link state interrupt</p>
<p>Definition at line <b>2159</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_BONDING_MEMBER <b>RTE_BIT32</b>(2)</h3>
<p>Device is a bonding member</p>
<p>Definition at line <b>2161</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_INTR_RMV <b><a href="/docs/linux/man/3-rte_bit32/">RTE_BIT32</a></b>(3)</h3>
<p>Device supports device removal interrupt</p>
<p>Definition at line <b>2163</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_REPRESENTOR <b>RTE_BIT32</b>(4)</h3>
<p>Device is port representor</p>
<p>Definition at line <b>2165</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_NOLIVE_MAC_ADDR <b>RTE_BIT32</b>(5)</h3>
<p>Device does not support MAC change after started</p>
<p>Definition at line <b>2167</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_AUTOFILL_QUEUE_XSTATS <b>RTE_BIT32</b>(6)</h3>
<p>Queue xstats filled automatically by ethdev layer. PMDs filling the queue xstats themselves should not set this flag</p>
<p>Definition at line <b>2172</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_FOREACH_DEV_OWNED_BY( p, o)</h3>
<p><b>Value:</b></p>
<pre>    for (p = rte_eth_find_next_owned_by(0, o); \
         (unsigned int)p &lt; (unsigned int)RTE_MAX_ETHPORTS; \
         p = rte_eth_find_next_owned_by(p + 1, o))</pre>

<p>Macro to iterate over all enabled ethdev ports owned by a specific owner.</p>
<p>Definition at line <b>2192</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_FOREACH_DEV( p)</h3>
<p><b>Value:</b></p>
<pre>    RTE_ETH_FOREACH_DEV_OWNED_BY(p, RTE_ETH_DEV_NO_OWNER)</pre>

<p>Macro to iterate over all enabled and ownerless ethdev ports.</p>
<p>Definition at line <b>2210</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_FOREACH_DEV_OF( port_id, parent)</h3>
<p><b>Value:</b></p>
<pre>    for (port_id = rte_eth_find_next_of(0, parent); \
        port_id &lt; RTE_MAX_ETHPORTS; \
        port_id = rte_eth_find_next_of(port_id + 1, parent))</pre>

<p>Macro to iterate over all ethdev ports of a specified device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The ID of the matching port being iterated.
<br/>
<i>parent</i> The rte_device pointer matching the iterated ports.</p>
<p>Definition at line <b>2236</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_FOREACH_DEV_SIBLING( port_id, ref_port_id)</h3>
<p><b>Value:</b></p>
<pre>    for (port_id = rte_eth_find_next_sibling(0, ref_port_id); \
        port_id &lt; RTE_MAX_ETHPORTS; \
        port_id = rte_eth_find_next_sibling(port_id + 1, ref_port_id))</pre>

<p>Macro to iterate over all ethdev ports sharing the same rte_device as the specified port. Note: the specified reference port is part of the loop iterations.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The ID of the matching port being iterated.
<br/>
<i>ref_port_id</i> The ID of the port being compared.</p>
<p>Definition at line <b>2265</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_BUFFER_SIZE( sz)</h3>
<p><b>Value:</b></p>
<pre>    (sizeof(struct rte_eth_dev_tx_buffer) + (sz) * sizeof(struct rte_mbuf *))</pre>

<p>Calculate the size of the Tx buffer.</p>

<p><b>Parameters</b></p>
<p><i>sz</i> Number of stored packets.</p>
<p>Definition at line <b>3931</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RX_METADATA_USER_FLAG <b>RTE_BIT64</b>(0)</h3>
<p>The NIC is able to deliver flag (if set) with packets to the PMD.</p>
<p>Definition at line <b>5809</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RX_METADATA_USER_MARK <b>RTE_BIT64</b>(1)</h3>
<p>The NIC is able to deliver mark ID with packets to the PMD.</p>
<p>Definition at line <b>5812</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RX_METADATA_TUNNEL_ID <b>RTE_BIT64</b>(2)</h3>
<p>The NIC is able to deliver tunnel ID with packets to the PMD.</p>
<p>Definition at line <b>5815</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_REASSEMBLY_F_IPV4 (<b>RTE_BIT32</b>(0))</h3>
<p>Flag to offload IP reassembly for IPv4 packets.</p>
<p>Definition at line <b>5859</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_DEV_REASSEMBLY_F_IPV6 (<b>RTE_BIT32</b>(1))</h3>
<p>Flag to offload IP reassembly for IPv6 packets.</p>
<p>Definition at line <b>5861</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RX_DESC_AVAIL 0</h3>
<p>Desc available for hw.</p>
<p>Definition at line <b>6457</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RX_DESC_DONE 1</h3>
<p>Desc done, filled by hw.</p>
<p>Definition at line <b>6458</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_RX_DESC_UNAVAIL 2</h3>
<p>Desc used by driver or hw.</p>
<p>Definition at line <b>6459</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_DESC_FULL 0</h3>
<p>Desc filled for hw, waiting xmit.</p>
<p>Definition at line <b>6527</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_DESC_DONE 1</h3>
<p>Desc done, packet is transmitted.</p>
<p>Definition at line <b>6528</b> of file <b>rte_ethdev.h</b>.</p> <h3>#define RTE_ETH_TX_DESC_UNAVAIL 2</h3>
<p>Desc used by driver or hw.</p>
<p>Definition at line <b>6529</b> of file <b>rte_ethdev.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint16_t(* rte_rx_callback_fn) (uint16_t port_id, uint16_t queue, struct <b>rte_mbuf</b> *pkts[], uint16_t nb_pkts, uint16_t max_pkts, void *user_param)</h3>
<p>Function type used for Rx packet processing packet callbacks.</p>

<p>The callback function is called on Rx with a burst of packets that have been received on the given port and queue.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The Ethernet port on which Rx is being performed.
<br/>
<i>queue</i> The queue on the Ethernet port which is being used to receive the packets.
<br/>
<i>pkts</i> The burst of packets that have just been received.
<br/>
<i>nb_pkts</i> The number of packets in the burst pointed to by &quot;pkts&quot;.
<br/>
<i>max_pkts</i> The max number of packets that can be stored in the &quot;pkts&quot; array.
<br/>
<i>user_param</i> The arbitrary user parameter passed in by the application when the callback was originally configured.</p>
<p><b>Returns</b></p>
<p>The number of packets returned to the user.</p>
<p>Definition at line <b>2094</b> of file <b>rte_ethdev.h</b>.</p> <h3><b>typedef</b> uint16_t(* rte_tx_callback_fn) (uint16_t port_id, uint16_t queue, struct <b>rte_mbuf</b> *pkts[], uint16_t nb_pkts, void *user_param)</h3>
<p>Function type used for Tx packet processing packet callbacks.</p>

<p>The callback function is called on Tx with a burst of packets immediately before the packets are put onto the hardware queue for transmission.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The Ethernet port on which Tx is being performed.
<br/>
<i>queue</i> The queue on the Ethernet port which is being used to transmit the packets.
<br/>
<i>pkts</i> The burst of packets that are about to be transmitted.
<br/>
<i>nb_pkts</i> The number of packets in the burst pointed to by &quot;pkts&quot;.
<br/>
<i>user_param</i> The arbitrary user parameter passed in by the application when the callback was originally configured.</p>
<p><b>Returns</b></p>
<p>The number of packets to be written to the NIC.</p>
<p>Definition at line <b>2118</b> of file <b>rte_ethdev.h</b>.</p> <h3><b>typedef</b> int(* rte_eth_dev_cb_fn) (uint16_t port_id, enum <b>rte_eth_event_type</b> event, void *cb_arg, void *ret_param)</h3>
<p>User application callback to be registered for interrupts.</p>

<p>Note: there is no guarantee in the DPDK drivers that a callback won't be called in the middle of other parts of the ethdev API. For example, imagine that thread A calls <b>rte_eth_dev_start()</b> and as part of this call, a RTE_ETH_EVENT_INTR_RESET event gets generated and the associated callback is ran on thread A. In that example, if the application protects its internal data using locks before calling <b>rte_eth_dev_start()</b>, and the callback takes a same lock, a deadlock occurs. Because of this, it is highly recommended NOT to take locks in those callbacks.</p>
<p>Definition at line <b>4295</b> of file <b>rte_ethdev.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_eth_link_connector</b></h3>
<p>Ethernet port link connector type.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_NONE </i></b></dt> 
<dd>None. Default unless driver specifies it</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_TP </i></b></dt> 
<dd>Twisted Pair</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_AUI </i></b></dt> 
<dd>Attachment Unit Interface</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_MII </i></b></dt> 
<dd>Media Independent Interface</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_FIBER </i></b></dt> 
<dd>Optical Fiber Link</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_BNC </i></b></dt> 
<dd>BNC Link type for RF connection</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_DAC </i></b></dt> 
<dd>Direct Attach copper</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_SGMII </i></b></dt> 
<dd>Serial Gigabit Media Independent Interface</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_QSGMII </i></b></dt> 
<dd>Link to multiplex 4 SGMII over one serial link</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_XFI </i></b></dt> 
<dd>10 Gigabit Attachment Unit Interface</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_SFI </i></b></dt> 
<dd>10 Gigabit Serial Interface for optical network</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_XLAUI </i></b></dt> 
<dd>40 Gigabit Attachment Unit Interface</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_GAUI </i></b></dt> 
<dd>Gigabit Interface for 50/100/200 Gbps</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_XAUI </i></b></dt> 
<dd>10 Gigabit Attachment Unit Interface</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_CAUI </i></b></dt> 
<dd>100 Gigabit Attachment Unit Interface</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_LAUI </i></b></dt> 
<dd>50 Gigabit Attachment Unit Interface</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_SFP </i></b></dt> 
<dd>Pluggable module for 1 Gigabit</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_SFP_PLUS </i></b></dt> 
<dd>Pluggable module for 10 Gigabit</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_SFP28 </i></b></dt> 
<dd>Pluggable module for 25 Gigabit</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_SFP_DD </i></b></dt> 
<dd>Pluggable module for 100 Gigabit</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_QSFP </i></b></dt> 
<dd>Module to mutiplex 4 SFP i.e. 4*1=4 Gbps</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_QSFP_PLUS </i></b></dt> 
<dd>Module to mutiplex 4 SFP_PLUS i.e. 4*10=40 Gbps</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_QSFP28 </i></b></dt> 
<dd>Module to mutiplex 4 SFP28 i.e. 4*25=100 Gbps</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_QSFP56 </i></b></dt> 
<dd>Module to mutiplex 4 SFP56 i.e. 4*50=200 Gbps</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_QSFP_DD </i></b></dt> 
<dd>Module to mutiplex 4 SFP_DD i.e. 4*100=400 Gbps</dd> 
<dt><b><i>RTE_ETH_LINK_CONNECTOR_OTHER </i></b></dt> 
<dd>non-physical interfaces like virtio, ring etc. It also includes unknown connector types, i.e. physical connectors not yet defined in this list of connector types.</dd>
</dl>
<p>Definition at line <b>326</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_rx_mq_mode</b></h3>
<p>A set of values to identify what method is to be used to route packets to multiple queues.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_MQ_RX_NONE </i></b></dt> 
<dd>None of DCB, RSS or VMDq mode</dd> 
<dt><b><i>RTE_ETH_MQ_RX_RSS </i></b></dt> 
<dd>For Rx side, only RSS is on</dd> 
<dt><b><i>RTE_ETH_MQ_RX_DCB </i></b></dt> 
<dd>For Rx side,only DCB is on.</dd> 
<dt><b><i>RTE_ETH_MQ_RX_DCB_RSS </i></b></dt> 
<dd>Both DCB and RSS enable</dd> 
<dt><b><i>RTE_ETH_MQ_RX_VMDQ_ONLY </i></b></dt> 
<dd>Only VMDq, no RSS nor DCB</dd> 
<dt><b><i>RTE_ETH_MQ_RX_VMDQ_RSS </i></b></dt> 
<dd>RSS mode with VMDq</dd> 
<dt><b><i>RTE_ETH_MQ_RX_VMDQ_DCB </i></b></dt> 
<dd>Use VMDq+DCB to route traffic to queues</dd> 
<dt><b><i>RTE_ETH_MQ_RX_VMDQ_DCB_RSS </i></b></dt> 
<dd>Enable both VMDq and DCB in VMDq</dd>
</dl>
<p>Definition at line <b>419</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_tx_mq_mode</b></h3>
<p>A set of values to identify what method is to be used to transmit packets using multi-TCs.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_MQ_TX_NONE </i></b></dt> 
<dd>It is in neither DCB nor VT mode.</dd> 
<dt><b><i>RTE_ETH_MQ_TX_DCB </i></b></dt> 
<dd>For Tx side,only DCB is on.</dd> 
<dt><b><i>RTE_ETH_MQ_TX_VMDQ_DCB </i></b></dt> 
<dd>For Tx side,both DCB and VT is on.</dd> 
<dt><b><i>RTE_ETH_MQ_TX_VMDQ_ONLY </i></b></dt> 
<dd>Only VT on, no DCB</dd>
</dl>
<p>Definition at line <b>445</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_vlan_type</b></h3>
<p>VLAN types to indicate if it is for single VLAN, inner VLAN or outer VLAN. Note that single VLAN is treated the same as inner VLAN.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_VLAN_TYPE_INNER </i></b></dt> 
<dd>Inner VLAN.</dd> 
<dt><b><i>RTE_ETH_VLAN_TYPE_OUTER </i></b></dt> 
<dd>Single VLAN, or outer VLAN.</dd>
</dl>
<p>Definition at line <b>476</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_hash_function</b></h3>
<p>Hash function types.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_HASH_FUNCTION_DEFAULT </i></b></dt> 
<dd>DEFAULT means driver decides which hash algorithm to pick.</dd> 
<dt><b><i>RTE_ETH_HASH_FUNCTION_TOEPLITZ </i></b></dt> 
<dd>Toeplitz</dd> 
<dt><b><i>RTE_ETH_HASH_FUNCTION_SIMPLE_XOR </i></b></dt> 
<dd>Simple XOR</dd> 
<dt><b><i>RTE_ETH_HASH_FUNCTION_SYMMETRIC_TOEPLITZ </i></b></dt> 
<dd>Symmetric Toeplitz: src, dst will be replaced by xor(src, dst). For the case with src/dst only, src or dst address will xor with zero pair.</dd> 
<dt><b><i>RTE_ETH_HASH_FUNCTION_SYMMETRIC_TOEPLITZ_SORT </i></b></dt> 
<dd>Symmetric Toeplitz: L3 and L4 fields are sorted prior to the hash function. If src_ip &gt; dst_ip, swap src_ip and dst_ip. If src_port &gt; dst_port, swap src_port and dst_port.</dd>
</dl>
<p>Definition at line <b>494</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_nb_tcs</b></h3>
<p>This enum indicates the possible number of traffic classes in DCB configurations</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_4_TCS </i></b></dt> 
<dd>4 TCs with DCB.</dd> 
<dt><b><i>RTE_ETH_8_TCS </i></b></dt> 
<dd>8 TCs with DCB.</dd>
</dl>
<p>Definition at line <b>944</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_nb_pools</b></h3>
<p>This enum indicates the possible number of queue pools in VMDq configurations.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_8_POOLS </i></b></dt> 
<dd>8 VMDq pools.</dd> 
<dt><b><i>RTE_ETH_16_POOLS </i></b></dt> 
<dd>16 VMDq pools.</dd> 
<dt><b><i>RTE_ETH_32_POOLS </i></b></dt> 
<dd>32 VMDq pools.</dd> 
<dt><b><i>RTE_ETH_64_POOLS </i></b></dt> 
<dd>64 VMDq pools.</dd>
</dl>
<p>Definition at line <b>953</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_fc_mode</b></h3>
<p>This enum indicates the flow control mode</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_FC_NONE </i></b></dt> 
<dd>Disable flow control.</dd> 
<dt><b><i>RTE_ETH_FC_RX_PAUSE </i></b></dt> 
<dd>Rx pause frame, enable flowctrl on Tx side.</dd> 
<dt><b><i>RTE_ETH_FC_TX_PAUSE </i></b></dt> 
<dd>Tx pause frame, enable flowctrl on Rx side.</dd> 
<dt><b><i>RTE_ETH_FC_FULL </i></b></dt> 
<dd>Enable flow control on both side.</dd>
</dl>
<p>Definition at line <b>1396</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_tunnel_type</b></h3>
<p>Tunnel type for device-specific classifier configuration.</p>
<p><b>See also</b></p>
<p><b>rte_eth_udp_tunnel</b></p>
<p>Definition at line <b>1485</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_representor_type</b></h3>
<p>Ethernet device information Ethernet device representor port type.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_REPRESENTOR_NONE </i></b></dt> 
<dd>not a representor.</dd> 
<dt><b><i>RTE_ETH_REPRESENTOR_VF </i></b></dt> 
<dd>representor of Virtual Function.</dd> 
<dt><b><i>RTE_ETH_REPRESENTOR_SF </i></b></dt> 
<dd>representor of Sub Function.</dd> 
<dt><b><i>RTE_ETH_REPRESENTOR_PF </i></b></dt> 
<dd>representor of Physical Function.</dd>
</dl>
<p>Definition at line <b>1772</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_err_handle_mode</b></h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this enumeration may change without prior notice.</p>
<p>Ethernet device error handling mode.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_ERROR_HANDLE_MODE_NONE </i></b></dt> 
<dd>No error handling modes are supported.</dd> 
<dt><b><i>RTE_ETH_ERROR_HANDLE_MODE_PASSIVE </i></b></dt> 
<dd>Passive error handling, after the PMD detects that a reset is required, the PMD reports</dd>
</dl>
<p><b>See also</b></p>
<p><b>RTE_ETH_EVENT_INTR_RESET</b> event, and the application invokes</p>
<p><b>rte_eth_dev_reset</b> to recover the port.</p> <dl> 
<dt><b><i>RTE_ETH_ERROR_HANDLE_MODE_PROACTIVE </i></b></dt> 
<dd>Proactive error handling, after the PMD detects that a reset is required, the PMD reports</dd>
</dl>
<p><b>See also</b></p>
<p><b>RTE_ETH_EVENT_ERR_RECOVERING</b> event, do recovery internally, and finally reports the recovery result event (</p>
<p>RTE_ETH_EVENT_RECOVERY_*).</p> <p>Definition at line <b>1785</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_fec_mode</b></h3>
<p>This enum indicates the possible Forward Error Correction (FEC) modes of an ethdev port.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_FEC_NOFEC </i></b></dt> 
<dd>FEC is off</dd> 
<dt><b><i>RTE_ETH_FEC_AUTO </i></b></dt> 
<dd>FEC autonegotiation modes</dd> 
<dt><b><i>RTE_ETH_FEC_BASER </i></b></dt> 
<dd>FEC using common algorithm</dd> 
<dt><b><i>RTE_ETH_FEC_RS </i></b></dt> 
<dd>FEC using RS algorithm</dd> 
<dt><b><i>RTE_ETH_FEC_LLRS </i></b></dt> 
<dd>FEC using LLRS algorithm</dd>
</dl>
<p>Definition at line <b>2035</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_dev_state</b></h3>
<p>Possible states of an ethdev port.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_DEV_UNUSED </i></b></dt> 
<dd>Device is unused before being probed.</dd> 
<dt><b><i>RTE_ETH_DEV_ATTACHED </i></b></dt> 
<dd>Device is attached when allocated in probing.</dd> 
<dt><b><i>RTE_ETH_DEV_REMOVED </i></b></dt> 
<dd>Device is in removed state when plug-out is detected.</dd>
</dl>
<p>Definition at line <b>2124</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_event_macsec_subtype</b></h3>
<p>Subtypes for MACsec offload event (<b>RTE_ETH_EVENT_MACSEC</b>) raised by Ethernet device.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_SUBEVENT_MACSEC_UNKNOWN </i></b></dt> 
<dd>Notifies unknown MACsec subevent.</dd> 
<dt><b><i>RTE_ETH_SUBEVENT_MACSEC_RX_SECTAG_V_EQ1 </i></b></dt> 
<dd>Subevent of RTE_ETH_EVENT_MACSEC_SECTAG_VAL_ERR sectag validation events Validation check: SecTag.TCI.V = 1</dd> 
<dt><b><i>RTE_ETH_SUBEVENT_MACSEC_RX_SECTAG_E_EQ0_C_EQ1 </i></b></dt> 
<dd>Subevent of RTE_ETH_EVENT_MACSEC_SECTAG_VAL_ERR sectag validation events Validation check: SecTag.TCI.E = 0 &amp;&amp; SecTag.TCI.C = 1</dd> 
<dt><b><i>RTE_ETH_SUBEVENT_MACSEC_RX_SECTAG_SL_GTE48 </i></b></dt> 
<dd>Subevent of RTE_ETH_EVENT_MACSEC_SECTAG_VAL_ERR sectag validation events Validation check: SecTag.SL &gt;= 'd48</dd> 
<dt><b><i>RTE_ETH_SUBEVENT_MACSEC_RX_SECTAG_ES_EQ1_SC_EQ1 </i></b></dt> 
<dd>Subevent of RTE_ETH_EVENT_MACSEC_SECTAG_VAL_ERR sectag validation events Validation check: SecTag.TCI.ES = 1 &amp;&amp; SecTag.TCI.SC = 1</dd> 
<dt><b><i>RTE_ETH_SUBEVENT_MACSEC_RX_SECTAG_SC_EQ1_SCB_EQ1 </i></b></dt> 
<dd>Subevent of RTE_ETH_EVENT_MACSEC_SECTAG_VAL_ERR sectag validation events Validation check: SecTag.TCI.SC = 1 &amp;&amp; SecTag.TCI.SCB = 1</dd>
</dl>
<p>Definition at line <b>4060</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_event_macsec_type</b></h3>
<p>Event types for MACsec offload event (<b>RTE_ETH_EVENT_MACSEC</b>) raised by eth device.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_EVENT_MACSEC_UNKNOWN </i></b></dt> 
<dd>Notifies unknown MACsec event.</dd> 
<dt><b><i>RTE_ETH_EVENT_MACSEC_SECTAG_VAL_ERR </i></b></dt> 
<dd>Notifies Sectag validation failure events.</dd> 
<dt><b><i>RTE_ETH_EVENT_MACSEC_RX_SA_PN_HARD_EXP </i></b></dt> 
<dd>Notifies Rx SA hard expiry events.</dd> 
<dt><b><i>RTE_ETH_EVENT_MACSEC_RX_SA_PN_SOFT_EXP </i></b></dt> 
<dd>Notifies Rx SA soft expiry events.</dd> 
<dt><b><i>RTE_ETH_EVENT_MACSEC_TX_SA_PN_HARD_EXP </i></b></dt> 
<dd>Notifies Tx SA hard expiry events.</dd> 
<dt><b><i>RTE_ETH_EVENT_MACSEC_TX_SA_PN_SOFT_EXP </i></b></dt> 
<dd>Notifies Tx SA soft events.</dd> 
<dt><b><i>RTE_ETH_EVENT_MACSEC_SA_NOT_VALID </i></b></dt> 
<dd>Notifies Invalid SA event.</dd>
</dl>
<p>Definition at line <b>4094</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_event_ipsec_subtype</b></h3>
<p>Subtypes for IPsec offload event(<b>RTE_ETH_EVENT_IPSEC</b>) raised by eth device.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_EVENT_IPSEC_PMD_ERROR_START </i></b></dt> 
<dd>PMD specific error start</dd> 
<dt><b><i>RTE_ETH_EVENT_IPSEC_PMD_ERROR_END </i></b></dt> 
<dd>PMD specific error end</dd> 
<dt><b><i>RTE_ETH_EVENT_IPSEC_UNKNOWN </i></b></dt> 
<dd>Unknown event type</dd> 
<dt><b><i>RTE_ETH_EVENT_IPSEC_ESN_OVERFLOW </i></b></dt> 
<dd>Sequence number overflow</dd> 
<dt><b><i>RTE_ETH_EVENT_IPSEC_SA_TIME_EXPIRY </i></b></dt> 
<dd>Soft time expiry of SA</dd> 
<dt><b><i>RTE_ETH_EVENT_IPSEC_SA_BYTE_EXPIRY </i></b></dt> 
<dd>Soft byte expiry of SA determined by <b>bytes_soft_limit</b></dd> 
<dt><b><i>RTE_ETH_EVENT_IPSEC_SA_PKT_EXPIRY </i></b></dt> 
<dd>Soft packet expiry of SA determined by <b>packets_soft_limit</b></dd> 
<dt><b><i>RTE_ETH_EVENT_IPSEC_SA_BYTE_HARD_EXPIRY </i></b></dt> 
<dd>Hard byte expiry of SA determined by <b>bytes_hard_limit</b></dd> 
<dt><b><i>RTE_ETH_EVENT_IPSEC_SA_PKT_HARD_EXPIRY </i></b></dt> 
<dd>Hard packet expiry of SA determined by <b>packets_hard_limit</b></dd> 
<dt><b><i>RTE_ETH_EVENT_IPSEC_MAX </i></b></dt> 
<dd>Max value of this enum</dd>
</dl>
<p>Definition at line <b>4136</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_event_type</b></h3>
<p>The eth device event type for interrupt, and maybe others in the future.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_EVENT_UNKNOWN </i></b></dt> 
<dd>unknown event type</dd> 
<dt><b><i>RTE_ETH_EVENT_INTR_LSC </i></b></dt> 
<dd>lsc interrupt event</dd> 
<dt><b><i>RTE_ETH_EVENT_QUEUE_STATE </i></b></dt> 
<dd>queue state event (enabled/disabled)</dd> 
<dt><b><i>RTE_ETH_EVENT_INTR_RESET </i></b></dt> 
<dd>reset interrupt event, sent to VF on PF reset</dd> 
<dt><b><i>RTE_ETH_EVENT_VF_MBOX </i></b></dt> 
<dd>message from the VF received by PF</dd> 
<dt><b><i>RTE_ETH_EVENT_MACSEC </i></b></dt> 
<dd>MACsec offload related event</dd> 
<dt><b><i>RTE_ETH_EVENT_INTR_RMV </i></b></dt> 
<dd>device removal event</dd> 
<dt><b><i>RTE_ETH_EVENT_NEW </i></b></dt> 
<dd>The port is being probed, i.e. allocated and not yet available. It is too early to check validity, query infos, and configure the port. But some functions, like <b>rte_eth_dev_socket_id()</b> and rte_eth_dev_owner_*() are available to the application.</dd> 
<dt><b><i>RTE_ETH_EVENT_DESTROY </i></b></dt> 
<dd>port is released</dd> 
<dt><b><i>RTE_ETH_EVENT_IPSEC </i></b></dt> 
<dd>IPsec offload related event</dd> 
<dt><b><i>RTE_ETH_EVENT_FLOW_AGED </i></b></dt> 
<dd>New aged-out flows is detected</dd> 
<dt><b><i>RTE_ETH_EVENT_RX_AVAIL_THRESH </i></b></dt> 
<dd>Number of available Rx descriptors is smaller than the threshold.</dd>
</dl>
<p><b>See also</b></p>
<p><b>rte_eth_rx_avail_thresh_set()</b></p>
<dl> 
<dt><b><i>RTE_ETH_EVENT_ERR_RECOVERING </i></b></dt> 
<dd>Port recovering from a hardware or firmware error. If PMD supports proactive error recovery, it should trigger this event to notify application that it detected an error and the recovery is being started. Upon receiving the event, the application should not invoke any control path API (such as rte_eth_dev_configure/rte_eth_dev_stop...) until receiving RTE_ETH_EVENT_RECOVERY_SUCCESS or RTE_ETH_EVENT_RECOVERY_FAILED event. The PMD will set the data path pointers to dummy functions, and re-set the data path pointers to non-dummy functions before reporting RTE_ETH_EVENT_RECOVERY_SUCCESS event. It means that the application cannot send or receive any packets during this period.</dd>
</dl>
<p><b>Note</b></p>
<p>Before the PMD reports the recovery result, the PMD may report the RTE_ETH_EVENT_ERR_RECOVERING event again, because a larger error may occur during the recovery.</p>
<dl> 
<dt><b><i>RTE_ETH_EVENT_RECOVERY_SUCCESS </i></b></dt> 
<dd>Port recovers successfully from the error. The PMD already re-configured the port, and the effect is the same as a restart operation. a) The following operation will be retained: (alphabetically)</dd>
</dl>
<ul> <li>DCB configuration</li> <li>FEC configuration</li> <li>Flow control configuration</li> <li>LRO configuration</li> <li>LSC configuration</li> <li>MTU</li> <li>MAC address (default and those supplied by MAC address array)</li> <li>Promiscuous and allmulticast mode</li> <li>PTP configuration</li> <li>Queue (Rx/Tx) settings</li> <li>Queue statistics mappings</li> <li>RSS configuration by rte_eth_dev_rss_xxx() family</li> <li>Rx checksum configuration</li> <li>Rx interrupt settings</li> <li>Traffic management configuration</li> <li>VLAN configuration (including filtering, tpid, strip, pvid)</li> <li>VMDq configuration b) The following configuration maybe retained or not depending on the device capabilities:</li> <li>flow rules (</li>
</ul>
<p><b>See also</b></p>
<p><b>RTE_ETH_DEV_CAPA_FLOW_RULE_KEEP</b>)</p>
<dl> 
<dt>•</dt> 
<dd>shared flow objects (</dd>
</dl>
<p><b>See also</b></p>
<p><b>RTE_ETH_DEV_CAPA_FLOW_SHARED_OBJECT_KEEP</b>) c) Any other configuration will not be stored and will need to be re-configured.</p>
<dl> 
<dt><b><i>RTE_ETH_EVENT_RECOVERY_FAILED </i></b></dt> 
<dd>Port recovery failed. It means that the port should not be usable anymore. The application should close the port.</dd> 
<dt><b><i>RTE_ETH_EVENT_MAX </i></b></dt> 
<dd>max value of this enum</dd>
</dl>
<p>Definition at line <b>4201</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_cman_obj</b></h3>
<p>Enumerate list of ethdev congestion management objects</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_CMAN_OBJ_RX_QUEUE </i></b></dt> 
<dd>Congestion management based on Rx queue depth</dd> 
<dt><b><i>RTE_ETH_CMAN_OBJ_RX_QUEUE_MEMPOOL </i></b></dt> 
<dd>Congestion management based on mempool depth associated with Rx queue</dd>
</dl>
<p><b>See also</b></p>
<p><b>rte_eth_rx_queue_setup()</b></p>
<p>Definition at line <b>6063</b> of file <b>rte_ethdev.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_eth_iterator_init (struct <b>rte_dev_iterator</b> * iter, const char * devargs)</h3>
<p>Initializes a device iterator.</p>

<p>This iterator allows accessing a list of devices matching some devargs.</p>

<p><b>Parameters</b></p>
<p><i>iter</i> Device iterator handle initialized by the function. The fields bus_str and cls_str might be dynamically allocated, and could be freed by calling <b>rte_eth_iterator_cleanup()</b>.
<br/>
<i>devargs</i> Device description string.</p>
<p><b>Returns</b></p>
<p>0 on successful initialization, negative otherwise.</p> <h3>uint16_t rte_eth_iterator_next (struct <b>rte_dev_iterator</b> * iter)</h3>
<p>Iterates on devices with devargs filter. The ownership is not checked.</p>

<p>The next port ID is returned, and the iterator is updated.</p>

<p><b>Parameters</b></p>
<p><i>iter</i> Device iterator handle initialized by <b>rte_eth_iterator_init()</b>. Some fields bus_str and cls_str might be freed when no more port is found, by calling <b>rte_eth_iterator_cleanup()</b>.</p>
<p><b>Returns</b></p>
<p>A port ID if found, RTE_MAX_ETHPORTS otherwise.</p> <h3>void rte_eth_iterator_cleanup (struct <b>rte_dev_iterator</b> * iter)</h3>
<p>Free some allocated fields of the iterator.</p>

<p>This function is automatically called by <b>rte_eth_iterator_next()</b> on the last iteration (i.e. when no more matching port is found).</p>

<p>It is safe to call this function twice; it will do nothing more.</p>

<p><b>Parameters</b></p>
<p><i>iter</i> Device iterator handle initialized by <b>rte_eth_iterator_init()</b>. The fields bus_str and cls_str are freed if needed.</p> <h3>uint64_t rte_eth_rss_hf_refine (uint64_t rss_hf) [inline], [static]</h3>
<p>For input set change of hash filter, if SRC_ONLY and DST_ONLY of the same level are used simultaneously, it is the same case as none of them are added.</p>

<p><b>Parameters</b></p>
<p><i>rss_hf</i> RSS types with SRC/DST_ONLY.</p>
<p><b>Returns</b></p>
<p>RSS types.</p>
<p>Definition at line <b>707</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t rte_eth_find_next_owned_by (uint16_t port_id, const uint64_t owner_id)</h3>
<p>Iterates over valid ethdev ports owned by a specific owner.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The ID of the next possible valid owned port.
<br/>
<i>owner_id</i> The owner identifier. RTE_ETH_DEV_NO_OWNER means iterate over all valid ownerless ports.</p>
<p><b>Returns</b></p>
<p>Next valid port ID owned by owner_id, RTE_MAX_ETHPORTS if there is none.</p> <h3>uint16_t rte_eth_find_next (uint16_t port_id)</h3>
<p>Iterates over valid ethdev ports.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The ID of the next possible valid port.</p>
<p><b>Returns</b></p>
<p>Next valid port ID, RTE_MAX_ETHPORTS if there is none.</p> <h3>uint16_t rte_eth_find_next_of (uint16_t port_id_start, const struct rte_device * parent)</h3>
<p>Iterates over ethdev ports of a specified device.</p>

<p><b>Parameters</b></p>
<p><i>port_id_start</i> The ID of the next possible valid port.
<br/>
<i>parent</i> The generic device behind the ports to iterate.</p>
<p><b>Returns</b></p>
<p>Next port ID of the device, possibly port_id_start, RTE_MAX_ETHPORTS if there is none.</p> <h3>uint16_t rte_eth_find_next_sibling (uint16_t port_id_start, uint16_t ref_port_id)</h3>
<p>Iterates over sibling ethdev ports (i.e. sharing the same rte_device).</p>

<p><b>Parameters</b></p>
<p><i>port_id_start</i> The ID of the next possible valid sibling port.
<br/>
<i>ref_port_id</i> The ID of a reference port to compare rte_device with.</p>
<p><b>Returns</b></p>
<p>Next sibling port ID, possibly port_id_start or ref_port_id itself, RTE_MAX_ETHPORTS if there is none.</p> <h3>int rte_eth_dev_owner_new (uint64_t * owner_id)</h3>
<p>Get a new unique owner identifier. An owner identifier is used to owns Ethernet devices by only one DPDK entity to avoid multiple management of device by different entities.</p>

<p><b>Parameters</b></p>
<p><i>owner_id</i> Owner identifier pointer.</p>
<p><b>Returns</b></p>
<p>Negative errno value on error, 0 on success.</p> <h3>int rte_eth_dev_owner_set (const uint16_t port_id, const struct rte_eth_dev_owner * owner)</h3>
<p>Set an Ethernet device owner.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The identifier of the port to own.
<br/>
<i>owner</i> The owner pointer.</p>
<p><b>Returns</b></p>
<p>Negative errno value on error, 0 on success.</p> <h3>int rte_eth_dev_owner_unset (const uint16_t port_id, const uint64_t owner_id)</h3>
<p>Unset Ethernet device owner to make the device ownerless.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The identifier of port to make ownerless.
<br/>
<i>owner_id</i> The owner identifier.</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno value on error.</p> <h3>int rte_eth_dev_owner_delete (const uint64_t owner_id)</h3>
<p>Remove owner from all Ethernet devices owned by a specific owner.</p>

<p><b>Parameters</b></p>
<p><i>owner_id</i> The owner identifier.</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno value on error.</p> <h3>int rte_eth_dev_owner_get (const uint16_t port_id, struct rte_eth_dev_owner * owner)</h3>
<p>Get the owner of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier.
<br/>
<i>owner</i> The owner structure pointer to fill.</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno value on error..</p> <h3>uint16_t rte_eth_dev_count_avail (void )</h3>
<p>Get the number of ports which are usable for the application.</p>

<p>These devices must be iterated by using the macro <b>RTE_ETH_FOREACH_DEV</b><b> or </b><b>RTE_ETH_FOREACH_DEV_OWNED_BY</b><b> to deal with non-contiguous ranges of devices.</b></p>

<p><b>Returns</b></p>
<p>The count of available Ethernet devices.</p> <h3>uint16_t rte_eth_dev_count_total (void )</h3>
<p>Get the total number of ports which are allocated.</p>

<p>Some devices may not be available for the application.</p>

<p><b>Returns</b></p>
<p>The total count of Ethernet devices.</p> <h3>uint32_t rte_eth_speed_bitflag (uint32_t speed, int duplex)</h3>
<p>Convert a numerical speed in Mbps to a bitmap flag that can be used in the bitmap link_speeds of the struct <b>rte_eth_conf</b></p>

<p><b>Parameters</b></p>
<p><i>speed</i> Numerical speed value in Mbps
<br/>
<i>duplex</i> RTE_ETH_LINK_[HALF/FULL]_DUPLEX (only for 10/100M speeds)</p>
<p><b>Returns</b></p>
<p>0 if the speed cannot be mapped</p> <h3>const char * rte_eth_dev_rx_offload_name (uint64_t offload)</h3>
<p>Get RTE_ETH_RX_OFFLOAD_* flag name.</p>

<p><b>Parameters</b></p>
<p><i>offload</i> Offload flag.</p>
<p><b>Returns</b></p>
<p>Offload name or 'UNKNOWN' if the flag cannot be recognised.</p> <h3>const char * rte_eth_dev_tx_offload_name (uint64_t offload)</h3>
<p>Get RTE_ETH_TX_OFFLOAD_* flag name.</p>

<p><b>Parameters</b></p>
<p><i>offload</i> Offload flag.</p>
<p><b>Returns</b></p>
<p>Offload name or 'UNKNOWN' if the flag cannot be recognised.</p> <h3>__rte_experimental const char * rte_eth_dev_capability_name (uint64_t capability)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Get RTE_ETH_DEV_CAPA_* flag name.</p>

<p><b>Parameters</b></p>
<p><i>capability</i> Capability flag.</p>
<p><b>Returns</b></p>
<p>Capability name or 'UNKNOWN' if the flag cannot be recognized.</p> <h3>int rte_eth_dev_configure (uint16_t port_id, uint16_t nb_rx_queue, uint16_t nb_tx_queue, const struct <b>rte_eth_conf</b> * eth_conf)</h3>
<p>Configure an Ethernet device. This function must be invoked first before any other function in the Ethernet API. This function can also be re-invoked when a device is in the stopped state.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device to configure.
<br/>
<i>nb_rx_queue</i> The number of receive queues to set up for the Ethernet device.
<br/>
<i>nb_tx_queue</i> The number of transmit queues to set up for the Ethernet device.
<br/>
<i>eth_conf</i> The pointer to the configuration data to be used for the Ethernet device. The <i></i><b>rte_eth_conf</b><i></i><b> structure includes:</b></p><ul> <li>the hardware offload features to activate, with dedicated fields for each statically configurable offload hardware feature provided by Ethernet devices, such as IP checksum or VLAN tag stripping for example. The Rx offload bitfield API is obsolete and will be deprecated. Applications should set the ignore_bitfield_offloads bit on <i>rxmode</i> structure and use offloads field to set per-port offloads instead.</li> <li>Any offloading set in eth_conf-&gt;[rt]xmode.offloads must be within the [rt]x_offload_capa returned from <b>rte_eth_dev_info_get()</b>. Any type of device supported offloading set in the input argument eth_conf-&gt;[rt]xmode.offloads to <b>rte_eth_dev_configure()</b> is enabled on all queues and it can't be disabled in rte_eth_[rt]x_queue_setup()</li> <li>the Receive Side Scaling (RSS) configuration when using multiple Rx queues per port. Any RSS hash function set in eth_conf-&gt;rss_conf.rss_hf must be within the flow_type_rss_offloads provided by drivers via <b>rte_eth_dev_info_get()</b> API.</li>
</ul> <p>Embedding all configuration information in a single data structure is the more flexible method that allows the addition of new features without changing the syntax of the API.</p>
<p><b>Returns</b></p> 
<ul> <li>0: Success, device configured.</li> <li>&lt;0: Error code returned by the driver configuration function.</li>
</ul> <h3>int rte_eth_dev_is_removed (uint16_t port_id)</h3>
<p>Check if an Ethernet device was physically removed.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p>
<p>1 when the Ethernet device is removed, otherwise 0.</p> <h3>int rte_eth_rx_queue_setup (uint16_t port_id, uint16_t rx_queue_id, uint16_t nb_rx_desc, unsigned int socket_id, const struct <b>rte_eth_rxconf</b> * rx_conf, struct <b>rte_mempool</b> * mb_pool)</h3>
<p>Allocate and set up a receive queue for an Ethernet device.</p>

<p>The function allocates a contiguous block of memory for <i>nb_rx_desc</i> receive descriptors from a memory zone associated with <i>socket_id</i> and initializes each receive descriptor with a network buffer allocated from the memory pool <i>mb_pool</i>.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>rx_queue_id</i> The index of the receive queue to set up. The value must be in the range [0, nb_rx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>nb_rx_desc</i> The number of receive descriptors to allocate for the receive ring.
<br/>
<i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in case of NUMA. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the DMA memory allocated for the receive descriptors of the ring.
<br/>
<i>rx_conf</i> The pointer to the configuration data to be used for the receive queue. NULL value is allowed, in which case default Rx configuration will be used. The <i>rx_conf</i> structure contains an <i>rx_thresh</i> structure with the values of the Prefetch, Host, and Write-Back threshold registers of the receive ring. In addition it contains the hardware offloads features to activate using the RTE_ETH_RX_OFFLOAD_* flags. If an offloading set in rx_conf-&gt;offloads hasn't been set in the input argument eth_conf-&gt;rxmode.offloads to <b>rte_eth_dev_configure()</b>, it is a new added offloading, it must be per-queue type and it is enabled for the queue. No need to repeat any bit in rx_conf-&gt;offloads which has already been enabled in <b>rte_eth_dev_configure()</b> at port level. An offloading enabled at port level can't be disabled at queue level. The configuration structure also contains the pointer to the array of the receiving buffer segment descriptions, see rx_seg and rx_nseg fields, this extended configuration might be used by split offloads like RTE_ETH_RX_OFFLOAD_BUFFER_SPLIT. If mb_pool is not NULL, the extended configuration fields must be set to NULL and zero.
<br/>
<i>mb_pool</i> The pointer to the memory pool from which to allocate <i></i><b>rte_mbuf</b><i></i><b> network memory buffers to populate each descriptor of the receive ring. There are two options to provide Rx buffer configuration:</b></p><ul> <li>single pool: mb_pool is not NULL, rx_conf.rx_nseg is 0.</li> <li>multiple segments description: mb_pool is NULL, rx_conf.rx_seg is not NULL, rx_conf.rx_nseg is not 0. Taken only if flag RTE_ETH_RX_OFFLOAD_BUFFER_SPLIT is set in offloads.</li>
</ul> <p><b>Returns</b></p> <ul> <li>0: Success, receive queue correctly set up.</li> <li>-EIO: if device is removed.</li> <li>-ENODEV: if <i>port_id</i> is invalid.</li> <li>-EINVAL: The memory pool pointer is null or the size of network buffers which can be allocated from this memory pool does not fit the various buffer sizes allowed by the device controller.</li> <li>-ENOMEM: Unable to allocate the receive ring descriptors or to allocate network memory buffers from the memory pool when initializing receive descriptors.</li>
</ul> <h3>__rte_experimental int rte_eth_rx_hairpin_queue_setup (uint16_t port_id, uint16_t rx_queue_id, uint16_t nb_rx_desc, const struct <b>rte_eth_hairpin_conf</b> * conf)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Allocate and set up a hairpin receive queue for an Ethernet device.</p>

<p>The function set up the selected queue to be used in hairpin.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>rx_queue_id</i> The index of the receive queue to set up. The value must be in the range [0, nb_rx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>nb_rx_desc</i> The number of receive descriptors to allocate for the receive ring. 0 means the PMD will use default value.
<br/>
<i>conf</i> The pointer to the hairpin configuration.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port_id</i> is invalid.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENOMEM) if unable to allocate the resources.</li>
</ul> <h3>int rte_eth_tx_queue_setup (uint16_t port_id, uint16_t tx_queue_id, uint16_t nb_tx_desc, unsigned int socket_id, const struct <b>rte_eth_txconf</b> * tx_conf)</h3>
<p>Allocate and set up a transmit queue for an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>tx_queue_id</i> The index of the transmit queue to set up. The value must be in the range [0, nb_tx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>nb_tx_desc</i> The number of transmit descriptors to allocate for the transmit ring.
<br/>
<i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in case of NUMA. Its value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the DMA memory allocated for the transmit descriptors of the ring.
<br/>
<i>tx_conf</i> The pointer to the configuration data to be used for the transmit queue. NULL value is allowed, in which case default Tx configuration will be used. The <i>tx_conf</i> structure contains the following data:</p><ul> <li>The <i>tx_thresh</i> structure with the values of the Prefetch, Host, and Write-Back threshold registers of the transmit ring. When setting Write-Back threshold to the value greater then zero, <i>tx_rs_thresh</i> value should be explicitly set to one.</li> <li>The <i>tx_free_thresh</i> value indicates the [minimum] number of network buffers that must be pending in the transmit ring to trigger their [implicit] freeing by the driver transmit function.</li> <li>The <i>tx_rs_thresh</i> value indicates the [minimum] number of transmit descriptors that must be pending in the transmit ring before setting the RS bit on a descriptor by the driver transmit function. The <i>tx_rs_thresh</i> value should be less or equal then <i>tx_free_thresh</i> value, and both of them should be less then <i>nb_tx_desc</i> - 3.</li> <li>The <i>offloads</i> member contains Tx offloads to be enabled. If an offloading set in tx_conf-&gt;offloads hasn't been set in the input argument eth_conf-&gt;txmode.offloads to <b>rte_eth_dev_configure()</b>, it is a new added offloading, it must be per-queue type and it is enabled for the queue. No need to repeat any bit in tx_conf-&gt;offloads which has already been enabled in <b>rte_eth_dev_configure()</b> at port level. An offloading enabled at port level can't be disabled at queue level.  </li>
</ul>
<p>Note that setting <i>tx_free_thresh</i> or <i>tx_rs_thresh</i> value to 0 forces the transmit function to use default values.</p> <p><b>Returns</b></p> <ul> <li>0: Success, the transmit queue is correctly set up.</li> <li>-ENOMEM: Unable to allocate the transmit ring descriptors.</li>
</ul> <h3>__rte_experimental int rte_eth_tx_hairpin_queue_setup (uint16_t port_id, uint16_t tx_queue_id, uint16_t nb_tx_desc, const struct <b>rte_eth_hairpin_conf</b> * conf)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Allocate and set up a transmit hairpin queue for an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>tx_queue_id</i> The index of the transmit queue to set up. The value must be in the range [0, nb_tx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>nb_tx_desc</i> The number of transmit descriptors to allocate for the transmit ring. 0 to set default PMD value.
<br/>
<i>conf</i> The hairpin configuration.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port_id</i> is invalid.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENOMEM) if unable to allocate the resources.</li>
</ul> <h3>__rte_experimental int rte_eth_hairpin_get_peer_ports (uint16_t port_id, uint16_t * peer_ports, size_t len, uint32_t direction)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Get all the hairpin peer Rx / Tx ports of the current port. The caller should ensure that the array is large enough to save the ports list.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>peer_ports</i> Pointer to the array to store the peer ports list.
<br/>
<i>len</i> Length of the array to store the port identifiers.
<br/>
<i>direction</i> Current port to peer port direction positive - current used as Tx to get all peer Rx ports. zero - current used as Rx to get all peer Tx ports.</p>
<p><b>Returns</b></p> <ul> <li>(0 or positive) actual peer ports number.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENODEV) if <i>port_id</i> invalid</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>Others detailed errors from PMDs.</li>
</ul> <h3>__rte_experimental int rte_eth_hairpin_bind (uint16_t tx_port, uint16_t rx_port)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Bind all hairpin Tx queues of one port to the Rx queues of the peer port. It is only allowed to call this function after all hairpin queues are configured properly and the devices are in started state.</p>

<p><b>Parameters</b></p>
<p><i>tx_port</i> The identifier of the Tx port.
<br/>
<i>rx_port</i> The identifier of peer Rx port. RTE_MAX_ETHPORTS is allowed for the traversal of all devices. Rx port ID could have the same value as Tx port ID.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if Tx port ID is invalid.</li> <li>(-EBUSY) if device is not in started state.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>Others detailed errors from PMDs.</li>
</ul> <h3>__rte_experimental int rte_eth_hairpin_unbind (uint16_t tx_port, uint16_t rx_port)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Unbind all hairpin Tx queues of one port from the Rx queues of the peer port. This should be called before closing the Tx or Rx devices, if the bind function is called before. After unbinding the hairpin ports pair, it is allowed to bind them again. Changing queues configuration should be after stopping the device(s).</p>

<p><b>Parameters</b></p>
<p><i>tx_port</i> The identifier of the Tx port.
<br/>
<i>rx_port</i> The identifier of peer Rx port. RTE_MAX_ETHPORTS is allowed for traversal of all devices. Rx port ID could have the same value as Tx port ID.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if Tx port ID is invalid.</li> <li>(-EBUSY) if device is in stopped state.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>Others detailed errors from PMDs.</li>
</ul> <h3>__rte_experimental int rte_eth_dev_count_aggr_ports (uint16_t port_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Get the number of aggregated ports of the DPDK port (specified with port_id). It is used when multiple ports are aggregated into a single one.</p>

<p>For the regular physical port doesn't have aggregated ports, the number of aggregated ports is reported as 0.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>(&gt;=0) the number of aggregated port if success.</dd>
</dl> <h3>__rte_experimental int rte_eth_dev_map_aggr_tx_affinity (uint16_t port_id, uint16_t tx_queue_id, uint8_t affinity)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Map a Tx queue with an aggregated port of the DPDK port (specified with port_id). When multiple ports are aggregated into a single one, it allows to choose which port to use for Tx via a queue.</p>

<p>The application should use <b>rte_eth_dev_map_aggr_tx_affinity()</b> after <b>rte_eth_dev_configure()</b>, <b>rte_eth_tx_queue_setup()</b>, and before <b>rte_eth_dev_start()</b>.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The identifier of the port used in <b>rte_eth_tx_burst()</b>.
<br/>
<i>tx_queue_id</i> The index of the transmit queue used in <b>rte_eth_tx_burst()</b>. The value must be in the range [0, nb_tx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>affinity</i> The number of the aggregated port. Value 0 means no affinity and traffic could be routed to any aggregated port. The first aggregated port is number 1 and so on. The maximum number is given by <b>rte_eth_dev_count_aggr_ports()</b>.</p>
<p><b>Returns</b></p>
<p>Zero if successful. Non-zero otherwise.</p> <h3>int rte_eth_dev_socket_id (uint16_t port_id)</h3>
<p>Return the NUMA socket to which an Ethernet device is connected</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device</p>
<p><b>Returns</b></p> <ul> <li>The NUMA socket ID which the Ethernet device is connected to.</li> <li>-1 (which translates to SOCKET_ID_ANY) if the socket could not be determined. rte_errno is then set to:</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>EINVAL is the port_id is invalid,</dd> 
<dt> •</dt> 
<dd>0 is the socket could not be determined,</dd>
</dl> <h3>int rte_eth_dev_is_valid_port (uint16_t port_id)</h3>
<p>Check if port_id of device is attached</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device</p>
<p><b>Returns</b></p> <ul> <li>0 if port is out of range or not attached</li> <li>1 if device is attached</li>
</ul> <h3>__rte_experimental int rte_eth_rx_queue_is_valid (uint16_t port_id, uint16_t queue_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice.</p>
<p>Check if Rx queue is valid. If the queue has been setup, it is considered valid.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The index of the receive queue.</p>
<p><b>Returns</b></p> <ul> <li>-ENODEV: if port_id is invalid.</li> <li>-EINVAL: if queue_id is out of range or queue has not been setup.</li> <li>0 if Rx queue is valid.</li>
</ul> <h3>__rte_experimental int rte_eth_tx_queue_is_valid (uint16_t port_id, uint16_t queue_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice.</p>
<p>Check if Tx queue is valid. If the queue has been setup, it is considered valid.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The index of the transmit queue.</p>
<p><b>Returns</b></p> <ul> <li>-ENODEV: if port_id is invalid.</li> <li>-EINVAL: if queue_id is out of range or queue has not been setup.</li> <li>0 if Tx queue is valid.</li>
</ul> <h3>int rte_eth_dev_rx_queue_start (uint16_t port_id, uint16_t rx_queue_id)</h3>
<p>Start specified Rx queue of a port. It is used when rx_deferred_start flag of the specified queue is true.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device
<br/>
<i>rx_queue_id</i> The index of the Rx queue to update the ring. The value must be in the range [0, nb_rx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, the receive queue is started.</li> <li>-ENODEV: if <i>port_id</i> is invalid.</li> <li>-EINVAL: The queue_id out of range or belong to hairpin.</li> <li>-EIO: if device is removed.</li> <li>-ENOTSUP: The function not supported in PMD.</li>
</ul> <h3>int rte_eth_dev_rx_queue_stop (uint16_t port_id, uint16_t rx_queue_id)</h3>
<p>Stop specified Rx queue of a port</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device
<br/>
<i>rx_queue_id</i> The index of the Rx queue to update the ring. The value must be in the range [0, nb_rx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, the receive queue is stopped.</li> <li>-ENODEV: if <i>port_id</i> is invalid.</li> <li>-EINVAL: The queue_id out of range or belong to hairpin.</li> <li>-EIO: if device is removed.</li> <li>-ENOTSUP: The function not supported in PMD.</li>
</ul> <h3>int rte_eth_dev_tx_queue_start (uint16_t port_id, uint16_t tx_queue_id)</h3>
<p>Start Tx for specified queue of a port. It is used when tx_deferred_start flag of the specified queue is true.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device
<br/>
<i>tx_queue_id</i> The index of the Tx queue to update the ring. The value must be in the range [0, nb_tx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, the transmit queue is started.</li> <li>-ENODEV: if <i>port_id</i> is invalid.</li> <li>-EINVAL: The queue_id out of range or belong to hairpin.</li> <li>-EIO: if device is removed.</li> <li>-ENOTSUP: The function not supported in PMD.</li>
</ul> <h3>int rte_eth_dev_tx_queue_stop (uint16_t port_id, uint16_t tx_queue_id)</h3>
<p>Stop specified Tx queue of a port</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device
<br/>
<i>tx_queue_id</i> The index of the Tx queue to update the ring. The value must be in the range [0, nb_tx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, the transmit queue is stopped.</li> <li>-ENODEV: if <i>port_id</i> is invalid.</li> <li>-EINVAL: The queue_id out of range or belong to hairpin.</li> <li>-EIO: if device is removed.</li> <li>-ENOTSUP: The function not supported in PMD.</li>
</ul> <h3>int rte_eth_dev_start (uint16_t port_id)</h3>
<p>Start an Ethernet device.</p>

<p>The device start step is the last one and consists of setting the configured offload features and in starting the transmit and the receive units of the device.</p>

<p>Device RTE_ETH_DEV_NOLIVE_MAC_ADDR flag causes MAC address to be set before PMD port start callback function is invoked.</p>

<p>All device queues (except form deferred start queues) status should be <b>RTE_ETH_QUEUE_STATE_STARTED</b><b> after start.</b></p>

<p>On success, all basic functions exported by the Ethernet API (link status, receive/transmit, and so on) can be invoked.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, Ethernet device started.</li> <li>-EAGAIN: If start operation must be retried.</li> <li>&lt;0: Error code of the driver device start function.</li>
</ul> <h3>int rte_eth_dev_stop (uint16_t port_id)</h3>
<p>Stop an Ethernet device. The device can be restarted with a call to <b>rte_eth_dev_start()</b></p>

<p>All device queues status should be <b>RTE_ETH_QUEUE_STATE_STOPPED</b><b> after stop.</b></p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, Ethernet device stopped.</li> <li>-EBUSY: If stopping the port is not allowed in current state.</li> <li>&lt;0: Error code of the driver device stop function.</li>
</ul> <h3>int rte_eth_dev_set_link_up (uint16_t port_id)</h3>
<p>Link up an Ethernet device.</p>

<p>Set device link up will re-enable the device Rx/Tx functionality after it is previously set device linked down.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, Ethernet device linked up.</li> <li>&lt;0: Error code of the driver device link up function.</li>
</ul> <h3>int rte_eth_dev_set_link_down (uint16_t port_id)</h3>
<p>Link down an Ethernet device. The device Rx/Tx functionality will be disabled if success, and it can be re-enabled with a call to <b>rte_eth_dev_set_link_up()</b></p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p> <h3>int rte_eth_dev_close (uint16_t port_id)</h3>
<p>Close a stopped Ethernet device. The device cannot be restarted! The function frees all port resources.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>Zero if the port is closed successfully.</li> <li>Negative if something went wrong.</li>
</ul> <h3>int rte_eth_dev_reset (uint16_t port_id)</h3>
<p>Reset a Ethernet device and keep its port ID.</p>

<p>When a port has to be reset passively, the DPDK application can invoke this function. For example when a PF is reset, all its VFs should also be reset. Normally a DPDK application can invoke this function when RTE_ETH_EVENT_INTR_RESET event is detected, but can also use it to start a port reset in other circumstances.</p>

<p>When this function is called, it first stops the port and then calls the PMD specific dev_uninit( ) and dev_init( ) to return the port to initial state, in which no Tx and Rx queues are setup, as if the port has been reset and not started. The port keeps the port ID it had before the function call.</p>

<p>After calling <b>rte_eth_dev_reset( )</b>, the application should use <b>rte_eth_dev_configure( )</b>, <b>rte_eth_rx_queue_setup( )</b>, <b>rte_eth_tx_queue_setup( )</b>, and <b>rte_eth_dev_start( )</b> to reconfigure the device as appropriate.</p>

<p>Note: To avoid unexpected behavior, the application should stop calling Tx and Rx functions before calling <b>rte_eth_dev_reset( )</b>. For thread safety, all these controlling functions should be called from the same thread.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port_id</i> is invalid.</li> <li>(-ENOTSUP) if hardware doesn't support this function.</li> <li>(-EPERM) if not ran from the primary process.</li> <li>(-EIO) if re-initialisation failed or device is removed.</li> <li>(-ENOMEM) if the reset failed due to OOM.</li> <li>(-EAGAIN) if the reset temporarily failed and should be retried later.</li>
</ul> <h3>int rte_eth_promiscuous_enable (uint16_t port_id)</h3>
<p>Enable receipt in promiscuous mode for an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if support for promiscuous_enable() does not exist for the device.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li>
</ul> <h3>int rte_eth_promiscuous_disable (uint16_t port_id)</h3>
<p>Disable receipt in promiscuous mode for an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if support for promiscuous_disable() does not exist for the device.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li>
</ul> <h3>int rte_eth_promiscuous_get (uint16_t port_id)</h3>
<p>Return the value of promiscuous mode for an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(1) if promiscuous is enabled</li> <li>(0) if promiscuous is disabled.</li> <li>(-1) on error</li>
</ul> <h3>int rte_eth_allmulticast_enable (uint16_t port_id)</h3>
<p>Enable the receipt of any multicast frame by an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if support for allmulticast_enable() does not exist for the device.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li>
</ul> <h3>int rte_eth_allmulticast_disable (uint16_t port_id)</h3>
<p>Disable the receipt of all multicast frames by an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if support for allmulticast_disable() does not exist for the device.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li>
</ul> <h3>int rte_eth_allmulticast_get (uint16_t port_id)</h3>
<p>Return the value of allmulticast mode for an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(1) if allmulticast is enabled</li> <li>(0) if allmulticast is disabled.</li> <li>(-1) on error</li>
</ul> <h3>int rte_eth_link_get (uint16_t port_id, struct <b>rte_eth_link</b> * link)</h3>
<p>Retrieve the link status (up/down), the duplex mode (half/full), the negotiation (auto/fixed), and if available, the speed (Mbps).</p>

<p>It might need to wait up to 9 seconds.</p>
<p><b>See also</b></p>
<p><b>rte_eth_link_get_nowait</b>.</p>
<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>link</i> Link information written back.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if the function is not supported in PMD.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_eth_link_get_nowait (uint16_t port_id, struct <b>rte_eth_link</b> * link)</h3>
<p>Retrieve the link status (up/down), the duplex mode (half/full), the negotiation (auto/fixed), and if available, the speed (Mbps).</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>link</i> Link information written back.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if the function is not supported in PMD.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>__rte_experimental const char * rte_eth_link_speed_to_str (uint32_t link_speed)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>The function converts a link_speed to a string. It handles all special values like unknown or none speed.</p>

<p><b>Parameters</b></p>
<p><i>link_speed</i> link_speed of <b>rte_eth_link</b> struct</p>
<p><b>Returns</b></p>
<p>Link speed in textual format. It's pointer to immutable memory. No free is required.</p> <h3>__rte_experimental const char * rte_eth_link_connector_to_str (enum <b>rte_eth_link_connector</b> link_connector)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>This function converts an Ethernet link type to a string.</p>

<p><b>Parameters</b></p>
<p><i>link_connector</i> The link type to convert.</p>
<p><b>Returns</b></p>
<p>NULL for invalid link connector values otherwise the string representation of the link type.</p> <h3>__rte_experimental int rte_eth_link_to_str (char * str, size_t len, const struct <b>rte_eth_link</b> * eth_link)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>The function converts a <b>rte_eth_link</b> struct representing a link status to a string.</p>

<p><b>Parameters</b></p>
<p><i>str</i> A pointer to a string to be filled with textual representation of device status. At least RTE_ETH_LINK_MAX_STR_LEN bytes should be allocated to store default link status text.
<br/>
<i>len</i> Length of available memory at 'str' string.
<br/>
<i>eth_link</i> Link status returned by rte_eth_link_get function</p>
<p><b>Returns</b></p>
<p>Number of bytes written to str array or -EINVAL if bad parameter.</p> <h3>__rte_experimental int rte_eth_speed_lanes_get (uint16_t port_id, uint32_t * lanes)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Get Active lanes.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>lanes</i> Driver updates lanes with the number of active lanes. On a supported NIC on link up, lanes will be a non-zero value irrespective whether the link is Autonegotiated or Fixed speed. No information is displayed for error.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if underlying hardware OR driver doesn't support. that operation.</li> <li>(-EIO) if device is removed.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li>
</ul> <h3>__rte_experimental int rte_eth_speed_lanes_set (uint16_t port_id, uint32_t speed_lanes)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Set speed lanes supported by the NIC.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>speed_lanes</i> A non-zero number of speed lanes, that will be applied to the ethernet PHY along with the fixed speed configuration. Driver returns error if the user lanes is not in speeds capability list.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if underlying hardware OR driver doesn't support. that operation.</li> <li>(-EIO) if device is removed.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if <i>lanes</i> count not in speeds capability list.</li>
</ul> <h3>__rte_experimental int rte_eth_speed_lanes_get_capability (uint16_t port_id, struct <b>rte_eth_speed_lanes_capa</b> * speed_lanes_capa, unsigned int num)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Get speed lanes supported by the NIC.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>speed_lanes_capa</i> An array of supported speed and its supported lanes.
<br/>
<i>num</i> Size of the speed_lanes_capa array. The size is equal to the supported speeds list size. Value of num is derived by calling this api with speed_lanes_capa=NULL and num=0</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if underlying hardware OR driver doesn't support. that operation.</li> <li>(-EIO) if device is removed.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if <i>speed_lanes</i> invalid</li>
</ul> <h3>int rte_eth_stats_get (uint16_t port_id, struct <b>rte_eth_stats</b> * stats)</h3>
<p>Retrieve the general I/O statistics of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>stats</i> A pointer to a structure of type <i></i><b>rte_eth_stats</b><i></i><b> to be filled with the values of device counters for the following set of statistics:</b></p><ul> <li><i>ipackets</i> with the total of successfully received packets.</li> <li><i>opackets</i> with the total of successfully transmitted packets.</li> <li><i>ibytes</i> with the total of successfully received bytes.</li> <li><i>obytes</i> with the total of successfully transmitted bytes.</li> <li><i>ierrors</i> with the total of erroneous received packets.</li> <li><i>oerrors</i> with the total of failed transmitted packets.</li>
</ul> <p><b>Returns</b></p>
<p>Zero if successful. Non-zero otherwise.</p> <h3>int rte_eth_stats_reset (uint16_t port_id)</h3>
<p>Reset the general I/O statistics of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if device notified to reset stats.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(&lt;0): Error code of the driver stats reset function.</li>
</ul> <h3>int rte_eth_xstats_get_names (uint16_t port_id, struct <b>rte_eth_xstat_name</b> * xstats_names, unsigned int size)</h3>
<p>Retrieve names of extended statistics of an Ethernet device.</p>

<p>There is an assumption that 'xstat_names' and 'xstats' arrays are matched by array index: xstats_names[i].name =&gt; xstats[i].value</p>

<p>And the array index is same with id field of 'struct <b>rte_eth_xstat</b>': xstats[i].id == i</p>

<p>This assumption makes key-value pair matching less flexible but simpler.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>xstats_names</i> An <b>rte_eth_xstat_name</b> array of at least <i>size</i> elements to be filled. If set to NULL, the function returns the required number of elements.
<br/>
<i>size</i> The size of the xstats_names array (number of elements).</p>
<p><b>Returns</b></p> <ul> <li>A positive value lower or equal to size: success. The return value is the number of entries filled in the stats table.</li> <li>A positive value higher than size: error, the given statistics table is too small. The return value corresponds to the size that should be given to succeed. The entries in the table are not valid and shall not be used by the caller.</li> <li>A negative value on error (invalid port ID).</li>
</ul> <h3>int rte_eth_xstats_get (uint16_t port_id, struct <b>rte_eth_xstat</b> * xstats, unsigned int n)</h3>
<p>Retrieve extended statistics of an Ethernet device.</p>

<p>There is an assumption that 'xstat_names' and 'xstats' arrays are matched by array index: xstats_names[i].name =&gt; xstats[i].value</p>

<p>And the array index is same with id field of 'struct <b>rte_eth_xstat</b>': xstats[i].id == i</p>

<p>This assumption makes key-value pair matching less flexible but simpler.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>xstats</i> A pointer to a table of structure of type <i></i><b>rte_eth_xstat</b><i></i><b> to be filled with device statistics ids and values. This parameter can be set to NULL if and only if n is 0.</b>
<br/>
<i>n</i> The size of the xstats array (number of elements). If lower than the required number of elements, the function returns the required number of elements. If equal to zero, the xstats must be NULL, the function returns the required number of elements.</p>
<p><b>Returns</b></p> <ul> <li>A positive value lower or equal to n: success. The return value is the number of entries filled in the stats table.</li> <li>A positive value higher than n: error, the given statistics table is too small. The return value corresponds to the size that should be given to succeed. The entries in the table are not valid and shall not be used by the caller.</li> <li>A negative value on error (invalid port ID).</li>
</ul> <h3>int rte_eth_xstats_get_names_by_id (uint16_t port_id, struct <b>rte_eth_xstat_name</b> * xstats_names, unsigned int size, uint64_t * ids)</h3>
<p>Retrieve names of extended statistics of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>xstats_names</i> Array to be filled in with names of requested device statistics. Must not be NULL if ids are specified (not NULL).
<br/>
<i>size</i> Number of elements in xstats_names array (if not NULL) and in ids array (if not NULL). Must be 0 if both array pointers are NULL.
<br/>
<i>ids</i> IDs array given by app to retrieve specific statistics. May be NULL to retrieve names of all available statistics or, if xstats_names is NULL as well, just the number of available statistics.</p>
<p><b>Returns</b></p> <ul> <li>A positive value lower or equal to size: success. The return value is the number of entries filled in the stats table.</li> <li>A positive value higher than size: success. The given statistics table is too small. The return value corresponds to the size that should be given to succeed. The entries in the table are not valid and shall not be used by the caller.</li> <li>A negative value on error.</li>
</ul> <h3>int rte_eth_xstats_get_by_id (uint16_t port_id, const uint64_t * ids, uint64_t * values, unsigned int size)</h3>
<p>Retrieve extended statistics of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>ids</i> IDs array given by app to retrieve specific statistics. May be NULL to retrieve all available statistics or, if values is NULL as well, just the number of available statistics.
<br/>
<i>values</i> Array to be filled in with requested device statistics. Must not be NULL if ids are specified (not NULL).
<br/>
<i>size</i> Number of elements in values array (if not NULL) and in ids array (if not NULL). Must be 0 if both array pointers are NULL.</p>
<p><b>Returns</b></p> <ul> <li>A positive value lower or equal to size: success. The return value is the number of entries filled in the stats table.</li> <li>A positive value higher than size: success: The given statistics table is too small. The return value corresponds to the size that should be given to succeed. The entries in the table are not valid and shall not be used by the caller.</li> <li>A negative value on error.</li>
</ul> <h3>int rte_eth_xstats_get_id_by_name (uint16_t port_id, const char * xstat_name, uint64_t * id)</h3>
<p>Gets the ID of a statistic from its name.</p>

<p>This function searches for the statistics using string compares, and as such should not be used on the fast-path. For fast-path retrieval of specific statistics, store the ID as provided in <i>id</i> from this function, and pass the ID to <b>rte_eth_xstats_get()</b></p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port to look up statistics from
<br/>
<i>xstat_name</i> The name of the statistic to return
<br/>
<i>id</i> A pointer to an app-supplied uint64_t which should be set to the ID of the stat if the stat exists.</p>
<p><b>Returns</b></p>
<p>0 on success -ENODEV for invalid port_id, -EIO if device is removed, -EINVAL if the xstat_name doesn't exist in port_id -ENOMEM if bad parameter.</p> <h3>__rte_experimental int rte_eth_xstats_set_counter (uint16_t port_id, uint64_t id, int on_off)</h3>
<p>Enable/Disable the xstat counter of the given id.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port to look up statistics from
<br/>
<i>id</i> The ID of the counter to enable
<br/>
<i>on_off</i> The state to set the counter to.</p>
<p><b>Returns</b></p> <ul> <li>(0) on success</li> <li>(-EEXIST) counter already enabled</li> <li>(-ENOTSUP) enable/disable is not implemented</li> <li>(-EINVAL) xstat id is invalid</li> <li>(-EPERM) enabling this counter is not permitted</li> <li>(-ENOSPC) no resources</li>
</ul> <h3>__rte_experimental int rte_eth_xstats_query_state (uint16_t port_id, uint64_t id)</h3>
<p>Query the state of the xstat counter.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port to look up statistics from
<br/>
<i>id</i> The ID of the counter to query</p>
<p><b>Returns</b></p> <ul> <li>(0) xstat is enabled</li> <li>(1) xstat is disabled</li> <li>(-ENOTSUP) enable/disabling is not implemented</li> <li>(-EINVAL) xstat id is invalid</li>
</ul> <h3>int rte_eth_xstats_reset (uint16_t port_id)</h3>
<p>Reset extended statistics of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if device notified to reset extended stats.</li> <li>(-ENOTSUP) if pmd doesn't support both extended stats and basic stats reset.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(&lt;0): Error code of the driver xstats reset function.</li>
</ul> <h3>__rte_deprecated int rte_eth_dev_set_tx_queue_stats_mapping (uint16_t port_id, uint16_t tx_queue_id, uint8_t stat_idx)</h3>
<p>Set a mapping for the specified transmit queue to the specified per-queue statistics counter.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>tx_queue_id</i> The index of the transmit queue for which a queue stats mapping is required. The value must be in the range [0, nb_tx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>stat_idx</i> The per-queue packet statistics functionality number that the transmit queue is to be assigned. The value must be in the range [0, RTE_ETHDEV_QUEUE_STAT_CNTRS - 1]. Max RTE_ETHDEV_QUEUE_STAT_CNTRS being 256.</p>
<p><b>Returns</b></p>
<p>Zero if successful. Non-zero otherwise.</p> <h3>__rte_deprecated int rte_eth_dev_set_rx_queue_stats_mapping (uint16_t port_id, uint16_t rx_queue_id, uint8_t stat_idx)</h3>
<p>Set a mapping for the specified receive queue to the specified per-queue statistics counter.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>rx_queue_id</i> The index of the receive queue for which a queue stats mapping is required. The value must be in the range [0, nb_rx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>stat_idx</i> The per-queue packet statistics functionality number that the receive queue is to be assigned. The value must be in the range [0, RTE_ETHDEV_QUEUE_STAT_CNTRS - 1]. Max RTE_ETHDEV_QUEUE_STAT_CNTRS being 256.</p>
<p><b>Returns</b></p>
<p>Zero if successful. Non-zero otherwise.</p> <h3>int rte_eth_macaddr_get (uint16_t port_id, struct rte_ether_addr * mac_addr)</h3>
<p>Retrieve the Ethernet address of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mac_addr</i> A pointer to a structure of type <i>ether_addr</i> to be filled with the Ethernet address of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>__rte_experimental int rte_eth_macaddrs_get (uint16_t port_id, struct rte_ether_addr * ma, unsigned int num)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Retrieve the Ethernet addresses of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>ma</i> A pointer to an array of structures of type <i>ether_addr</i> to be filled with the Ethernet addresses of the Ethernet device.
<br/>
<i>num</i> Number of elements in the ma array. Note that <b>rte_eth_dev_info::max_mac_addrs</b> can be used to retrieve max number of Ethernet addresses for given port.</p>
<p><b>Returns</b></p> <ul> <li>number of retrieved addresses if successful</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_eth_dev_info_get (uint16_t port_id, struct <b>rte_eth_dev_info</b> * dev_info)</h3>
<p>Retrieve the contextual information of an Ethernet device.</p>

<p>This function returns the Ethernet device information based on the values stored internally in the device specific data. For example: number of queues, descriptor limits, device capabilities and offload flags.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>dev_info</i> A pointer to a structure of type <i></i><b>rte_eth_dev_info</b><i></i><b> to be filled with the contextual information of the Ethernet device.</b></p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if support for dev_infos_get() does not exist for the device.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>__rte_experimental int rte_eth_dev_conf_get (uint16_t port_id, struct <b>rte_eth_conf</b> * dev_conf)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Retrieve the configuration of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>dev_conf</i> Location for Ethernet device configuration to be filled in.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_eth_dev_fw_version_get (uint16_t port_id, char * fw_version, size_t fw_size)</h3>
<p>Retrieve the firmware version of a device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the device.
<br/>
<i>fw_version</i> A pointer to a string array storing the firmware version of a device, the string includes terminating null. This pointer is allocated by caller.
<br/>
<i>fw_size</i> The size of the string array pointed by fw_version, which should be large enough to store firmware version of the device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if operation is not supported.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-EINVAL) if bad parameter.</li> <li>(&gt;0) if <i>fw_size</i> is not enough to store firmware version, return the size of the non truncated string.</li>
</ul> <h3>int rte_eth_dev_get_supported_ptypes (uint16_t port_id, uint32_t ptype_mask, uint32_t * ptypes, int num)</h3>
<p>Retrieve the supported packet types of an Ethernet device.</p>

<p>When a packet type is announced as supported, it <i>must</i> be recognized by the PMD. For instance, if RTE_PTYPE_L2_ETHER, RTE_PTYPE_L2_ETHER_VLAN and RTE_PTYPE_L3_IPV4 are announced, the PMD must return the following packet types for these packets:</p>
<ul> <li>Ether/IPv4 -&gt; RTE_PTYPE_L2_ETHER | RTE_PTYPE_L3_IPV4</li> <li>Ether/VLAN/IPv4 -&gt; RTE_PTYPE_L2_ETHER_VLAN | RTE_PTYPE_L3_IPV4</li> <li>Ether/[anything else] -&gt; RTE_PTYPE_L2_ETHER</li> <li>Ether/VLAN/[anything else] -&gt; RTE_PTYPE_L2_ETHER_VLAN</li>
</ul>
<p>When a packet is received by a PMD, the most precise type must be returned among the ones supported. However a PMD is allowed to set packet type that is not in the supported list, at the condition that it is more precise. Therefore, a PMD announcing no supported packet types can still set a matching packet type in a received packet.</p>

<p><b>Note</b></p>
<p>Better to invoke this API after the device is already started or Rx burst function is decided, to obtain correct supported ptypes.</p>
<p>if a given PMD does not report what ptypes it supports, then the supported ptype count is reported as 0.</p> <p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>ptype_mask</i> A hint of what kind of packet type which the caller is interested in.
<br/>
<i>ptypes</i> An array pointer to store adequate packet types, allocated by caller.
<br/>
<i>num</i> Size of the array pointed by param ptypes.</p>
<p><b>Returns</b></p> <ul> <li>(&gt;=0) Number of supported ptypes. If the number of types exceeds num, only num entries will be filled into the ptypes array, but the full count of supported ptypes will be returned.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_eth_dev_set_ptypes (uint16_t port_id, uint32_t ptype_mask, uint32_t * set_ptypes, unsigned int num)</h3>
<p>Inform Ethernet device about reduced range of packet types to handle.</p>

<p>Application can use this function to set only specific ptypes that it's interested. This information can be used by the PMD to optimize Rx path.</p>

<p>The function accepts an array set_ptypes allocated by the caller to store the packet types set by the driver, the last element of the array is set to RTE_PTYPE_UNKNOWN. The size of the set_ptype array should be <b>rte_eth_dev_get_supported_ptypes()</b> + 1<b> else it might only be filled partially.</b></p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>ptype_mask</i> The ptype family that application is interested in should be bitwise OR of RTE_PTYPE_*_MASK or 0.
<br/>
<i>set_ptypes</i> An array pointer to store set packet types, allocated by caller. The function marks the end of array with RTE_PTYPE_UNKNOWN.
<br/>
<i>num</i> Size of the array pointed by param ptypes. Should be <b>rte_eth_dev_get_supported_ptypes()</b> + 1 to accommodate the set ptypes.</p>
<p><b>Returns</b></p> <ul> <li>(0) if Success.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if <i>ptype_mask</i> is invalid (or) set_ptypes is NULL and num &gt; 0.</li>
</ul> <h3>int rte_eth_dev_get_mtu (uint16_t port_id, uint16_t * mtu)</h3>
<p>Retrieve the MTU of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtu</i> A pointer to a uint16_t where the retrieved MTU is to be stored.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_eth_dev_set_mtu (uint16_t port_id, uint16_t mtu)</h3>
<p>Change the MTU of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtu</i> A uint16_t for the MTU to be applied.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if operation is not supported.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-EINVAL) if <i>mtu</i> invalid, validation of mtu can occur within rte_eth_dev_set_mtu if dev_infos_get is supported by the device or when the mtu is set using dev-&gt;dev_ops-&gt;mtu_set.</li> <li>(-EBUSY) if operation is not allowed when the port is running</li>
</ul> <h3>int rte_eth_dev_vlan_filter (uint16_t port_id, uint16_t vlan_id, int on)</h3>
<p>Enable/Disable hardware filtering by an Ethernet device of received VLAN packets tagged with a given VLAN Tag Identifier.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>vlan_id</i> The VLAN Tag Identifier whose filtering must be enabled or disabled.
<br/>
<i>on</i> If &gt; 0, enable VLAN filtering of VLAN packets tagged with <i>vlan_id</i>. Otherwise, disable VLAN filtering of VLAN packets tagged with <i>vlan_id</i>.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware-assisted VLAN filtering not configured.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-ENOSYS) if VLAN filtering on <i>port_id</i> disabled.</li> <li>(-EINVAL) if <i>vlan_id</i> &gt; 4095.</li>
</ul> <h3>int rte_eth_dev_set_vlan_strip_on_queue (uint16_t port_id, uint16_t rx_queue_id, int on)</h3>
<p>Enable/Disable hardware VLAN Strip by a Rx queue of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>rx_queue_id</i> The index of the receive queue on which to enable/disable VLAN stripping. The value must be in the range [0, nb_rx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>on</i> If 1, Enable VLAN Stripping of the receive queue of the Ethernet port. If 0, Disable VLAN Stripping of the receive queue of the Ethernet port.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware-assisted VLAN stripping not configured.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if <i>rx_queue_id</i> invalid.</li>
</ul> <h3>int rte_eth_dev_set_vlan_ether_type (uint16_t port_id, enum <b>rte_vlan_type</b> vlan_type, uint16_t tag_type)</h3>
<p>Set the Outer VLAN Ether Type by an Ethernet device, it can be inserted to the VLAN header.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>vlan_type</i> The VLAN type.
<br/>
<i>tag_type</i> The Tag Protocol ID</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware-assisted VLAN TPID setup is not supported.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li>
</ul> <h3>int rte_eth_dev_set_vlan_offload (uint16_t port_id, int offload_mask)</h3>
<p>Set VLAN offload configuration on an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>offload_mask</i> The VLAN Offload bit mask can be mixed use with &quot;OR&quot; RTE_ETH_VLAN_STRIP_OFFLOAD RTE_ETH_VLAN_FILTER_OFFLOAD RTE_ETH_VLAN_EXTEND_OFFLOAD RTE_ETH_QINQ_STRIP_OFFLOAD</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware-assisted VLAN filtering not configured.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li>
</ul> <h3>int rte_eth_dev_get_vlan_offload (uint16_t port_id)</h3>
<p>Read VLAN Offload configuration from an Ethernet device</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(&gt;0) if successful. Bit mask to indicate RTE_ETH_VLAN_STRIP_OFFLOAD RTE_ETH_VLAN_FILTER_OFFLOAD RTE_ETH_VLAN_EXTEND_OFFLOAD RTE_ETH_QINQ_STRIP_OFFLOAD</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li>
</ul> <h3>int rte_eth_dev_set_vlan_pvid (uint16_t port_id, uint16_t pvid, int on)</h3>
<p>Set port based Tx VLAN insertion on or off.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>pvid</i> Port based Tx VLAN identifier together with user priority.
<br/>
<i>on</i> Turn on or off the port based Tx VLAN insertion.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>negative if failed.</li>
</ul> <h3>__rte_experimental int rte_eth_rx_avail_thresh_set (uint16_t port_id, uint16_t queue_id, uint8_t avail_thresh)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Set Rx queue available descriptors threshold.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The index of the receive queue.
<br/>
<i>avail_thresh</i> The available descriptors threshold is percentage of Rx queue size which describes the availability of Rx queue for hardware. If the Rx queue availability is below it, the event RTE_ETH_EVENT_RX_AVAIL_THRESH is triggered. [1-99] to set a new available descriptors threshold. 0 to disable threshold monitoring.</p>
<p><b>Returns</b></p> <ul> <li>0 if successful.</li> <li>(-ENODEV) if port_id is invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENOTSUP) if available Rx descriptors threshold is not supported.</li> <li>(-EIO) if device is removed.</li>
</ul> <h3>__rte_experimental int rte_eth_rx_avail_thresh_query (uint16_t port_id, uint16_t * queue_id, uint8_t * avail_thresh)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Find Rx queue with RTE_ETH_EVENT_RX_AVAIL_THRESH event pending.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> On input starting Rx queue index to search from. If the queue_id is bigger than maximum queue ID of the port, search is started from 0. So that application can keep calling this function to handle all pending events with a simple increment of queue_id on the next call. On output if return value is 1, Rx queue index with the event pending.
<br/>
<i>avail_thresh</i> Location for available descriptors threshold of the found Rx queue.</p>
<p><b>Returns</b></p> <ul> <li>1 if an Rx queue with pending event is found.</li> <li>0 if no Rx queue with pending event is found.</li> <li>(-ENODEV) if port_id is invalid.</li> <li>(-EINVAL) if bad parameter (e.g. queue_id is NULL).</li> <li>(-ENOTSUP) if operation is not supported.</li> <li>(-EIO) if device is removed.</li>
</ul> <h3>int rte_eth_tx_buffer_init (struct <b>rte_eth_dev_tx_buffer</b> * buffer, uint16_t size)</h3>
<p>Initialize default values for buffered transmitting</p>

<p><b>Parameters</b></p>
<p><i>buffer</i> Tx buffer to be initialized.
<br/>
<i>size</i> Buffer size</p>
<p><b>Returns</b></p>
<p>0 if no error</p> <h3>int rte_eth_tx_buffer_set_err_callback (struct <b>rte_eth_dev_tx_buffer</b> * buffer, buffer_tx_error_fn callback, void * userdata)</h3>
<p>Configure a callback for buffered packets which cannot be sent</p>

<p>Register a specific callback to be called when an attempt is made to send all packets buffered on an Ethernet port, but not all packets can successfully be sent. The callback registered here will be called only from calls to <b>rte_eth_tx_buffer()</b> and <b>rte_eth_tx_buffer_flush()</b> APIs. The default callback configured for each queue by default just frees the packets back to the calling mempool. If additional behaviour is required, for example, to count dropped packets, or to retry transmission of packets which cannot be sent, this function should be used to register a suitable callback function to implement the desired behaviour. The example callback &quot;rte_eth_tx_buffer_count_callback()&quot; is also provided as reference.</p>

<p><b>Parameters</b></p>
<p><i>buffer</i> The port identifier of the Ethernet device.
<br/>
<i>callback</i> The function to be used as the callback.
<br/>
<i>userdata</i> Arbitrary parameter to be passed to the callback function</p>
<p><b>Returns</b></p>
<p>0 on success, or -EINVAL if bad parameter</p> <h3>void rte_eth_tx_buffer_drop_callback (struct <b>rte_mbuf</b> ** pkts, uint16_t unsent, void * userdata)</h3>
<p>Callback function for silently dropping unsent buffered packets.</p>

<p>This function can be passed to <b>rte_eth_tx_buffer_set_err_callback()</b> to adjust the default behavior when buffered packets cannot be sent. This function drops any unsent packets silently and is used by Tx buffered operations as default behavior.</p>

<p>NOTE: this function should not be called directly, instead it should be used as a callback for packet buffering.</p>

<p>NOTE: when configuring this function as a callback with <b>rte_eth_tx_buffer_set_err_callback()</b>, the final, userdata parameter should point to an uint64_t value.</p>

<p><b>Parameters</b></p>
<p><i>pkts</i> The previously buffered packets which could not be sent
<br/>
<i>unsent</i> The number of unsent packets in the pkts array
<br/>
<i>userdata</i> Not used</p> <h3>void rte_eth_tx_buffer_count_callback (struct <b>rte_mbuf</b> ** pkts, uint16_t unsent, void * userdata)</h3>
<p>Callback function for tracking unsent buffered packets.</p>

<p>This function can be passed to <b>rte_eth_tx_buffer_set_err_callback()</b> to adjust the default behavior when buffered packets cannot be sent. This function drops any unsent packets, but also updates a user-supplied counter to track the overall number of packets dropped. The counter should be an uint64_t variable.</p>

<p>NOTE: this function should not be called directly, instead it should be used as a callback for packet buffering.</p>

<p>NOTE: when configuring this function as a callback with <b>rte_eth_tx_buffer_set_err_callback()</b>, the final, userdata parameter should point to an uint64_t value.</p>

<p><b>Parameters</b></p>
<p><i>pkts</i> The previously buffered packets which could not be sent
<br/>
<i>unsent</i> The number of unsent packets in the pkts array
<br/>
<i>userdata</i> Pointer to an uint64_t value, which will be incremented by unsent</p> <h3>int rte_eth_tx_done_cleanup (uint16_t port_id, uint16_t queue_id, uint32_t free_cnt)</h3>
<p>Request the driver to free mbufs currently cached by the driver. The driver will only free the mbuf if it is no longer in use. It is the application's responsibility to ensure rte_eth_tx_buffer_flush(..) is called if needed.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The index of the transmit queue through which output packets must be sent. The value must be in the range [0, nb_tx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>free_cnt</i> Maximum number of packets to free. Use 0 to indicate all possible packets should be freed. Note that a packet may be using multiple mbufs.</p>
<p><b>Returns</b></p>
<p>Failure: &lt; 0 -ENODEV: Invalid interface -EIO: device is removed -ENOTSUP: Driver does not support function Success: &gt;= 0 0-n: Number of packets freed. More packets may still remain in ring that are in use.</p> <h3>int rte_eth_dev_callback_register (uint16_t port_id, enum <b>rte_eth_event_type</b> event, <b>rte_eth_dev_cb_fn</b> cb_fn, void * cb_arg)</h3>
<p>Register a callback function for port event.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port ID. RTE_ETH_ALL means register the event for all port ids.
<br/>
<i>event</i> Event interested.
<br/>
<i>cb_fn</i> User supplied callback function to be called.
<br/>
<i>cb_arg</i> Pointer to the parameters for the registered callback.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_eth_dev_callback_unregister (uint16_t port_id, enum <b>rte_eth_event_type</b> event, <b>rte_eth_dev_cb_fn</b> cb_fn, void * cb_arg)</h3>
<p>Unregister a callback function for port event.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port ID. RTE_ETH_ALL means unregister the event for all port ids.
<br/>
<i>event</i> Event interested.
<br/>
<i>cb_fn</i> User supplied callback function to be called.
<br/>
<i>cb_arg</i> Pointer to the parameters for the registered callback. -1 means to remove all for the same callback address and same event.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_eth_dev_rx_intr_enable (uint16_t port_id, uint16_t queue_id)</h3>
<p>When there is no Rx packet coming in Rx Queue for a long time, we can sleep lcore related to Rx Queue for power saving, and enable Rx interrupt to be triggered when Rx packet arrives.</p>

<p>The <b>rte_eth_dev_rx_intr_enable()</b> function enables Rx queue interrupt on specific Rx queue of a port.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The index of the receive queue from which to retrieve input packets. The value must be in the range [0, nb_rx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if underlying hardware OR driver doesn't support that operation.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li>
</ul> <h3>int rte_eth_dev_rx_intr_disable (uint16_t port_id, uint16_t queue_id)</h3>
<p>When lcore wakes up from Rx interrupt indicating packet coming, disable Rx interrupt and returns to polling mode.</p>

<p>The <b>rte_eth_dev_rx_intr_disable()</b> function disables Rx queue interrupt on specific Rx queue of a port.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The index of the receive queue from which to retrieve input packets. The value must be in the range [0, nb_rx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if underlying hardware OR driver doesn't support that operation.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li>
</ul> <h3>int rte_eth_dev_rx_intr_ctl (uint16_t port_id, int epfd, int op, void * data)</h3>
<p>Rx Interrupt control per port.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>epfd</i> Epoll instance fd which the intr vector associated to. Using RTE_EPOLL_PER_THREAD allows to use per thread epoll instance.
<br/>
<i>op</i> The operation be performed for the vector. Operation type of {RTE_INTR_EVENT_ADD, RTE_INTR_EVENT_DEL}.
<br/>
<i>data</i> User raw data.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_eth_dev_rx_intr_ctl_q (uint16_t port_id, uint16_t queue_id, int epfd, int op, void * data)</h3>
<p>Rx Interrupt control per queue.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The index of the receive queue from which to retrieve input packets. The value must be in the range [0, nb_rx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>epfd</i> Epoll instance fd which the intr vector associated to. Using RTE_EPOLL_PER_THREAD allows to use per thread epoll instance.
<br/>
<i>op</i> The operation be performed for the vector. Operation type of {RTE_INTR_EVENT_ADD, RTE_INTR_EVENT_DEL}.
<br/>
<i>data</i> User raw data.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_eth_dev_rx_intr_ctl_q_get_fd (uint16_t port_id, uint16_t queue_id)</h3>
<p>Get interrupt fd per Rx queue.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The index of the receive queue from which to retrieve input packets. The value must be in the range [0, nb_rx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.</p>
<p><b>Returns</b></p> <ul> <li>(&gt;=0) the interrupt fd associated to the requested Rx queue if successful.</li> <li>(-1) on error.</li>
</ul> <h3>int rte_eth_led_on (uint16_t port_id)</h3>
<p>Turn on the LED on the Ethernet device. This function turns on the LED on the Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if underlying hardware OR driver doesn't support that operation.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li>
</ul> <h3>int rte_eth_led_off (uint16_t port_id)</h3>
<p>Turn off the LED on the Ethernet device. This function turns off the LED on the Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if underlying hardware OR driver doesn't support that operation.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li>
</ul> <h3>__rte_experimental int rte_eth_fec_get_capability (uint16_t port_id, struct rte_eth_fec_capa * speed_fec_capa, unsigned int num)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Get Forward Error Correction(FEC) capability.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>speed_fec_capa</i> speed_fec_capa is out only with per-speed capabilities. If set to NULL, the function returns the required number of required array entries.
<br/>
<i>num</i> a number of elements in an speed_fec_capa array.</p>
<p><b>Returns</b></p> <ul> <li>A non-negative value lower or equal to num: success. The return value is the number of entries filled in the fec capa array.</li> <li>A non-negative value higher than num: error, the given fec capa array is too small. The return value corresponds to the num that should be given to succeed. The entries in fec capa array are not valid and shall not be used by the caller.</li> <li>(-ENOTSUP) if underlying hardware OR driver doesn't support. that operation.</li> <li>(-EIO) if device is removed.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if <i>num</i> or <i>speed_fec_capa</i> invalid</li>
</ul> <h3>__rte_experimental int rte_eth_fec_get (uint16_t port_id, uint32_t * fec_capa)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Get current Forward Error Correction(FEC) mode. If link is down and AUTO is enabled, AUTO is returned, otherwise, configured FEC mode is returned. If link is up, current FEC mode is returned.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>fec_capa</i> A bitmask with the current FEC mode.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if underlying hardware OR driver doesn't support. that operation.</li> <li>(-EIO) if device is removed.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li>
</ul> <h3>__rte_experimental int rte_eth_fec_set (uint16_t port_id, uint32_t fec_capa)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Set Forward Error Correction(FEC) mode.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>fec_capa</i> A bitmask of allowed FEC modes. If only the AUTO bit is set, the decision on which FEC mode to use will be made by HW/FW or driver. If the AUTO bit is set with some FEC modes, only specified FEC modes can be set. If AUTO bit is clear, specify FEC mode to be used (only one valid mode per speed may be set).</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-EINVAL) if the FEC mode is not valid.</li> <li>(-ENOTSUP) if underlying hardware OR driver doesn't support.</li> <li>(-EIO) if device is removed.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li>
</ul> <h3>int rte_eth_dev_flow_ctrl_get (uint16_t port_id, struct <b>rte_eth_fc_conf</b> * fc_conf)</h3>
<p>Get current status of the Ethernet link flow control for Ethernet device</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>fc_conf</i> The pointer to the structure where to store the flow control parameters.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support flow control.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_eth_dev_flow_ctrl_set (uint16_t port_id, struct <b>rte_eth_fc_conf</b> * fc_conf)</h3>
<p>Configure the Ethernet link flow control for Ethernet device</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>fc_conf</i> The pointer to the structure of the flow control parameters.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support flow control mode.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter</li> <li>(-EIO) if flow control setup failure or device is removed.</li>
</ul> <h3>int rte_eth_dev_priority_flow_ctrl_set (uint16_t port_id, struct <b>rte_eth_pfc_conf</b> * pfc_conf)</h3>
<p>Configure the Ethernet priority flow control under DCB environment for Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>pfc_conf</i> The pointer to the structure of the priority flow control parameters.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support priority flow control mode.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter</li> <li>(-EIO) if flow control setup failure or device is removed.</li>
</ul> <h3>int rte_eth_dev_mac_addr_add (uint16_t port_id, struct rte_ether_addr * mac_addr, uint32_t pool)</h3>
<p>Add a MAC address to the set used for filtering incoming packets.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mac_addr</i> The MAC address to add.
<br/>
<i>pool</i> VMDq pool index to associate address with (if VMDq is enabled). If VMDq is not enabled, this should be set to 0.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successfully added or <i>mac_addr</i> was already added.</li> <li>(-ENOTSUP) if hardware doesn't support this feature.</li> <li>(-ENODEV) if <i>port</i> is invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-ENOSPC) if no more MAC addresses can be added.</li> <li>(-EINVAL) if MAC address is invalid.</li>
</ul> <h3>__rte_experimental int rte_eth_dev_priority_flow_ctrl_queue_info_get (uint16_t port_id, struct <b>rte_eth_pfc_queue_info</b> * pfc_queue_info)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Retrieve the information for queue based PFC.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>pfc_queue_info</i> A pointer to a structure of type <i></i><b>rte_eth_pfc_queue_info</b><i></i><b> to be filled with the information about queue based PFC.</b></p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if support for priority_flow_ctrl_queue_info_get does not exist.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>__rte_experimental int rte_eth_dev_priority_flow_ctrl_queue_configure (uint16_t port_id, struct <b>rte_eth_pfc_queue_conf</b> * pfc_queue_conf)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Configure the queue based priority flow control for a given queue for Ethernet device.</p>

<p><b>Note</b></p>
<p>When an ethdev port switches to queue based PFC mode, the unconfigured queues shall be configured by the driver with default values such as lower priority value for TC etc.</p>
<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>pfc_queue_conf</i> The pointer to the structure of the priority flow control parameters for the queue.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support queue based PFC mode.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter</li> <li>(-EIO) if flow control setup queue failure</li>
</ul> <h3>int rte_eth_dev_mac_addr_remove (uint16_t port_id, struct rte_ether_addr * mac_addr)</h3>
<p>Remove a MAC address from the internal array of addresses.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mac_addr</i> MAC address to remove.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful, or <i>mac_addr</i> didn't exist.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EADDRINUSE) if attempting to remove the default MAC address.</li> <li>(-EINVAL) if MAC address is invalid.</li>
</ul> <h3>int rte_eth_dev_default_mac_addr_set (uint16_t port_id, struct rte_ether_addr * mac_addr)</h3>
<p>Set the default MAC address. It replaces the address at index 0 of the MAC address list. If the address was already in the MAC address list, please remove it first.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mac_addr</i> New default MAC address.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful, or <i>mac_addr</i> didn't exist.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if MAC address is invalid.</li> <li>(-EEXIST) if MAC address was already in the address list.</li>
</ul> <h3>int rte_eth_dev_rss_reta_update (uint16_t port_id, struct <b>rte_eth_rss_reta_entry64</b> * reta_conf, uint16_t reta_size)</h3>
<p>Update Redirection Table(RETA) of Receive Side Scaling of Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>reta_conf</i> RETA to update.
<br/>
<i>reta_size</i> Redirection table size. The table size can be queried by <b>rte_eth_dev_info_get()</b>.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port_id</i> is invalid.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-EIO) if device is removed.</li>
</ul> <h3>int rte_eth_dev_rss_reta_query (uint16_t port_id, struct <b>rte_eth_rss_reta_entry64</b> * reta_conf, uint16_t reta_size)</h3>
<p>Query Redirection Table(RETA) of Receive Side Scaling of Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>reta_conf</i> RETA to query. For each requested reta entry, corresponding bit in mask must be set.
<br/>
<i>reta_size</i> Redirection table size. The table size can be queried by <b>rte_eth_dev_info_get()</b>.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port_id</i> is invalid.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-EIO) if device is removed.</li>
</ul> <h3>int rte_eth_dev_uc_hash_table_set (uint16_t port_id, struct rte_ether_addr * addr, uint8_t on)</h3>
<p>Updates unicast hash table for receiving packet with the given destination MAC address, and the packet is routed to all VFs for which the Rx mode is accept packets that match the unicast hash table.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>addr</i> Unicast MAC address.
<br/>
<i>on</i> 1 - Set an unicast hash bit for receiving packets with the MAC address. 0 - Clear an unicast hash bit.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_eth_dev_uc_all_hash_table_set (uint16_t port_id, uint8_t on)</h3>
<p>Updates all unicast hash bitmaps for receiving packet with any Unicast Ethernet MAC addresses,the packet is routed to all VFs for which the Rx mode is accept packets that match the unicast hash table.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>on</i> 1 - Set all unicast hash bitmaps for receiving all the Ethernet MAC addresses 0 - Clear all unicast hash bitmaps</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_eth_set_queue_rate_limit (uint16_t port_id, uint16_t queue_idx, uint32_t tx_rate)</h3>
<p>Set the rate limitation for a queue on an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_idx</i> The queue ID.
<br/>
<i>tx_rate</i> The Tx rate in Mbps. Allocated from the total port link speed.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support this feature.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_eth_dev_rss_hash_update (uint16_t port_id, struct <b>rte_eth_rss_conf</b> * rss_conf)</h3>
<p>Configuration of Receive Side Scaling hash computation of Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>rss_conf</i> The new configuration to use for RSS hash computation on the port.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if port identifier is invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_eth_dev_rss_hash_conf_get (uint16_t port_id, struct <b>rte_eth_rss_conf</b> * rss_conf)</h3>
<p>Retrieve current configuration of Receive Side Scaling hash computation of Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>rss_conf</i> Where to store the current RSS hash configuration of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if port identifier is invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-ENOTSUP) if hardware doesn't support RSS.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>__rte_experimental const char * rte_eth_dev_rss_algo_name (enum <b>rte_eth_hash_function</b> rss_algo)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice.</p>
<p>Get the name of RSS hash algorithm.</p>

<p><b>Parameters</b></p>
<p><i>rss_algo</i> Hash algorithm.</p>
<p><b>Returns</b></p>
<p>Hash algorithm name or 'UNKNOWN' if the rss_algo cannot be recognized.</p> <h3>__rte_experimental int rte_eth_find_rss_algo (const char * name, uint32_t * algo)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice.</p>
<p>Get RSS hash algorithm by its name.</p>

<p><b>Parameters</b></p>
<p><i>name</i> RSS hash algorithm.
<br/>
<i>algo</i> Return the RSS hash algorithm found,</p>
<p><b>See also</b></p>
<p><b>rte_eth_hash_function</b>.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-EINVAL) if not found.</li>
</ul> <h3>int rte_eth_dev_udp_tunnel_port_add (uint16_t port_id, struct <b>rte_eth_udp_tunnel</b> * tunnel_udp)</h3>
<p>Add UDP tunneling port for a type of tunnel.</p>

<p>Some NICs may require such configuration to properly parse a tunnel with any standard or custom UDP port. The packets with this UDP port will be parsed for this type of tunnel. The device parser will also check the rest of the tunnel headers before classifying the packet.</p>

<p>With some devices, this API will affect packet classification, i.e.:</p>
<ul> <li>mbuf.packet_type reported on Rx</li> <li>rte_flow rules with tunnel items</li>
</ul>
<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>tunnel_udp</i> UDP tunneling configuration.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if port identifier is invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-ENOTSUP) if hardware doesn't support tunnel type.</li>
</ul> <h3>int rte_eth_dev_udp_tunnel_port_delete (uint16_t port_id, struct <b>rte_eth_udp_tunnel</b> * tunnel_udp)</h3>
<p>Delete UDP tunneling port for a type of tunnel.</p>

<p>The packets with this UDP port will not be classified as this type of tunnel anymore if the device use such mapping for tunnel packet classification.</p>

<p><b>See also</b></p>
<p><b>rte_eth_dev_udp_tunnel_port_add</b></p>
<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>tunnel_udp</i> UDP tunneling configuration.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if port identifier is invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-ENOTSUP) if hardware doesn't support tunnel type.</li>
</ul> <h3>int rte_eth_dev_get_dcb_info (uint16_t port_id, struct <b>rte_eth_dcb_info</b> * dcb_info)</h3>
<p>Get DCB information on an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>dcb_info</i> DCB information.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if port identifier is invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>const struct rte_eth_rxtx_callback * rte_eth_add_rx_callback (uint16_t port_id, uint16_t queue_id, <b>rte_rx_callback_fn</b> fn, void * user_param)</h3>
<p>Add a callback to be called on packet Rx on a given port and queue.</p>

<p>This API configures a function to be called for each burst of packets received on a given NIC port queue. The return value is a pointer that can be used to later remove the callback using <b>rte_eth_remove_rx_callback()</b>.</p>

<p>Multiple functions are called in the order that they are added.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The queue on the Ethernet device on which the callback is to be added.
<br/>
<i>fn</i> The callback function
<br/>
<i>user_param</i> A generic pointer parameter which will be passed to each invocation of the callback function on this port and queue. Inter-thread synchronization of any user data changes is the responsibility of the user.</p>
<p><b>Returns</b></p>
<p>NULL on error. On success, a pointer value which can later be used to remove the callback.</p> <h3>const struct rte_eth_rxtx_callback * rte_eth_add_first_rx_callback (uint16_t port_id, uint16_t queue_id, <b>rte_rx_callback_fn</b> fn, void * user_param)</h3>
<p>Add a callback that must be called first on packet Rx on a given port and queue.</p>

<p>This API configures a first function to be called for each burst of packets received on a given NIC port queue. The return value is a pointer that can be used to later remove the callback using <b>rte_eth_remove_rx_callback()</b>.</p>

<p>Multiple functions are called in the order that they are added.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The queue on the Ethernet device on which the callback is to be added.
<br/>
<i>fn</i> The callback function
<br/>
<i>user_param</i> A generic pointer parameter which will be passed to each invocation of the callback function on this port and queue. Inter-thread synchronization of any user data changes is the responsibility of the user.</p>
<p><b>Returns</b></p>
<p>NULL on error. On success, a pointer value which can later be used to remove the callback.</p> <h3>const struct rte_eth_rxtx_callback * rte_eth_add_tx_callback (uint16_t port_id, uint16_t queue_id, <b>rte_tx_callback_fn</b> fn, void * user_param)</h3>
<p>Add a callback to be called on packet Tx on a given port and queue.</p>

<p>This API configures a function to be called for each burst of packets sent on a given NIC port queue. The return value is a pointer that can be used to later remove the callback using <b>rte_eth_remove_tx_callback()</b>.</p>

<p>Multiple functions are called in the order that they are added.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The queue on the Ethernet device on which the callback is to be added.
<br/>
<i>fn</i> The callback function
<br/>
<i>user_param</i> A generic pointer parameter which will be passed to each invocation of the callback function on this port and queue. Inter-thread synchronization of any user data changes is the responsibility of the user.</p>
<p><b>Returns</b></p>
<p>NULL on error. On success, a pointer value which can later be used to remove the callback.</p> <h3>int rte_eth_remove_rx_callback (uint16_t port_id, uint16_t queue_id, const struct rte_eth_rxtx_callback * user_cb)</h3>
<p>Remove an Rx packet callback from a given port and queue.</p>

<p>This function is used to removed callbacks that were added to a NIC port queue using <b>rte_eth_add_rx_callback()</b>.</p>

<p>Note: the callback is removed from the callback list but it isn't freed since the it may still be in use. The memory for the callback can be subsequently freed back by the application by calling <b>rte_free()</b>:</p>

<ul> <li>Immediately - if the port is stopped, or the user knows that no callbacks are in flight e.g. if called from the thread doing Rx/Tx on that queue.</li> <li>After a short delay - where the delay is sufficient to allow any in-flight callbacks to complete. Alternately, the RCU mechanism can be used to detect when data plane threads have ceased referencing the callback memory.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The queue on the Ethernet device from which the callback is to be removed.
<br/>
<i>user_cb</i> User supplied callback created via <b>rte_eth_add_rx_callback()</b>.</p>
<p><b>Returns</b></p> <ul> <li>0: Success. Callback was removed.</li> <li>-ENODEV: If <i>port_id</i> is invalid.</li> <li>-ENOTSUP: Callback support is not available.</li> <li>-EINVAL: The queue_id is out of range, or the callback is NULL or not found for the port/queue.</li>
</ul> <h3>int rte_eth_remove_tx_callback (uint16_t port_id, uint16_t queue_id, const struct rte_eth_rxtx_callback * user_cb)</h3>
<p>Remove a Tx packet callback from a given port and queue.</p>

<p>This function is used to removed callbacks that were added to a NIC port queue using <b>rte_eth_add_tx_callback()</b>.</p>

<p>Note: the callback is removed from the callback list but it isn't freed since the it may still be in use. The memory for the callback can be subsequently freed back by the application by calling <b>rte_free()</b>:</p>

<ul> <li>Immediately - if the port is stopped, or the user knows that no callbacks are in flight e.g. if called from the thread doing Rx/Tx on that queue.</li> <li>After a short delay - where the delay is sufficient to allow any in-flight callbacks to complete. Alternately, the RCU mechanism can be used to detect when data plane threads have ceased referencing the callback memory.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The queue on the Ethernet device from which the callback is to be removed.
<br/>
<i>user_cb</i> User supplied callback created via <b>rte_eth_add_tx_callback()</b>.</p>
<p><b>Returns</b></p> <ul> <li>0: Success. Callback was removed.</li> <li>-ENODEV: If <i>port_id</i> is invalid.</li> <li>-ENOTSUP: Callback support is not available.</li> <li>-EINVAL: The queue_id is out of range, or the callback is NULL or not found for the port/queue.</li>
</ul> <h3>int rte_eth_rx_queue_info_get (uint16_t port_id, uint16_t queue_id, struct <b>rte_eth_rxq_info</b> * qinfo)</h3>
<p>Retrieve information about given port's Rx queue.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The Rx queue on the Ethernet device for which information will be retrieved.
<br/>
<i>qinfo</i> A pointer to a structure of type <i>rte_eth_rxq_info_info</i> to be filled with the information of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-ENODEV: If <i>port_id</i> is invalid.</li> <li>-ENOTSUP: routine is not supported by the device PMD.</li> <li>-EINVAL: The queue_id is out of range, or the queue is hairpin queue.</li>
</ul> <h3>int rte_eth_tx_queue_info_get (uint16_t port_id, uint16_t queue_id, struct <b>rte_eth_txq_info</b> * qinfo)</h3>
<p>Retrieve information about given port's Tx queue.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The Tx queue on the Ethernet device for which information will be retrieved.
<br/>
<i>qinfo</i> A pointer to a structure of type <i>rte_eth_txq_info_info</i> to be filled with the information of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-ENODEV: If <i>port_id</i> is invalid.</li> <li>-ENOTSUP: routine is not supported by the device PMD.</li> <li>-EINVAL: The queue_id is out of range, or the queue is hairpin queue.</li>
</ul> <h3>__rte_experimental int rte_eth_recycle_rx_queue_info_get (uint16_t port_id, uint16_t queue_id, struct <b>rte_eth_recycle_rxq_info</b> * recycle_rxq_info)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Retrieve information about given ports's Rx queue for recycling mbufs.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The Rx queue on the Ethernet devicefor which information will be retrieved.
<br/>
<i>recycle_rxq_info</i> A pointer to a structure of type <i></i><b>rte_eth_recycle_rxq_info</b><i></i><b> to be filled.</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-ENODEV: If <i>port_id</i> is invalid.</li> <li>-ENOTSUP: routine is not supported by the device PMD.</li> <li>-EINVAL: The queue_id is out of range.</li>
</ul> <h3>int rte_eth_rx_burst_mode_get (uint16_t port_id, uint16_t queue_id, struct <b>rte_eth_burst_mode</b> * mode)</h3>
<p>Retrieve information about the Rx packet burst mode.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The Rx queue on the Ethernet device for which information will be retrieved.
<br/>
<i>mode</i> A pointer to a structure of type <i></i><b>rte_eth_burst_mode</b><i></i><b> to be filled with the information of the packet burst mode.</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-ENODEV: If <i>port_id</i> is invalid.</li> <li>-ENOTSUP: routine is not supported by the device PMD.</li> <li>-EINVAL: The queue_id is out of range.</li>
</ul> <h3>int rte_eth_tx_burst_mode_get (uint16_t port_id, uint16_t queue_id, struct <b>rte_eth_burst_mode</b> * mode)</h3>
<p>Retrieve information about the Tx packet burst mode.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The Tx queue on the Ethernet device for which information will be retrieved.
<br/>
<i>mode</i> A pointer to a structure of type <i></i><b>rte_eth_burst_mode</b><i></i><b> to be filled with the information of the packet burst mode.</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-ENODEV: If <i>port_id</i> is invalid.</li> <li>-ENOTSUP: routine is not supported by the device PMD.</li> <li>-EINVAL: The queue_id is out of range.</li>
</ul> <h3>__rte_experimental int rte_eth_get_monitor_addr (uint16_t port_id, uint16_t queue_id, struct rte_power_monitor_cond * pmc)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Retrieve the monitor condition for a given receive queue.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The Rx queue on the Ethernet device for which information will be retrieved.
<br/>
<i>pmc</i> The pointer to power-optimized monitoring condition structure.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>0: Success. -ENOTSUP: Operation not supported. -EINVAL: Invalid parameters. -ENODEV: Invalid port ID.</dd>
</dl> <h3>__rte_experimental int rte_eth_dev_get_reg_info_ext (uint16_t port_id, struct rte_dev_reg_info * info)</h3>
<p>Retrieve the filtered device registers (values and names) and register attributes (number of registers and register size)</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>info</i> Pointer to rte_dev_reg_info structure to fill in.</p><ul> <li>If info-&gt;filter is NULL, return info for all registers (seen as filter none).</li> <li>If info-&gt;filter is not NULL, return error if the driver does not support filter. Fill the length field with filtered register number.</li> <li>If info-&gt;data is NULL, the function fills in the width and length fields.</li> <li>If info-&gt;data is not NULL, ethdev considers there are enough spaces to store the registers, and the values of registers with the filter string as the module name are put into the buffer pointed at by info-&gt;data.</li> <li>If info-&gt;names is not NULL, drivers should fill it or the ethdev fills it with default names.</li>
</ul> <p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>others depends on the specific operations implementation.</li>
</ul> <h3>int rte_eth_dev_get_reg_info (uint16_t port_id, struct rte_dev_reg_info * info)</h3>
<p>Retrieve device registers and register attributes (number of registers and register size)</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>info</i> Pointer to rte_dev_reg_info structure to fill in. If info-&gt;data is NULL the function fills in the width and length fields. If non-NULL the registers are put into the buffer pointed at by the data field.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>others depends on the specific operations implementation.</li>
</ul> <h3>int rte_eth_dev_get_eeprom_length (uint16_t port_id)</h3>
<p>Retrieve size of device EEPROM</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(&gt;=0) EEPROM size if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>others depends on the specific operations implementation.</li>
</ul> <h3>int rte_eth_dev_get_eeprom (uint16_t port_id, struct rte_dev_eeprom_info * info)</h3>
<p>Retrieve EEPROM and EEPROM attribute</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>info</i> The template includes buffer for return EEPROM data and EEPROM attributes to be filled.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>others depends on the specific operations implementation.</li>
</ul> <h3>int rte_eth_dev_set_eeprom (uint16_t port_id, struct rte_dev_eeprom_info * info)</h3>
<p>Program EEPROM with provided data</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>info</i> The template includes EEPROM data for programming and EEPROM attributes to be filled</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-EIO) if device is removed.</li> <li>others depends on the specific operations implementation.</li>
</ul> <h3>__rte_experimental int rte_eth_dev_get_module_info (uint16_t port_id, struct <b>rte_eth_dev_module_info</b> * modinfo)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Retrieve the type and size of plugin module EEPROM</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>modinfo</i> The type and size of plugin module EEPROM.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-EIO) if device is removed.</li> <li>others depends on the specific operations implementation.</li>
</ul> <h3>__rte_experimental int rte_eth_dev_get_module_eeprom (uint16_t port_id, struct rte_dev_eeprom_info * info)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Retrieve the data of plugin module EEPROM</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>info</i> The template includes the plugin module EEPROM attributes, and the buffer for return plugin module EEPROM data.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>others depends on the specific operations implementation.</li>
</ul> <h3>int rte_eth_dev_set_mc_addr_list (uint16_t port_id, struct rte_ether_addr * mc_addr_set, uint32_t nb_mc_addr)</h3>
<p>Set the list of multicast addresses to filter on an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mc_addr_set</i> The array of multicast addresses to set. Equal to NULL when the function is invoked to flush the set of filtered addresses.
<br/>
<i>nb_mc_addr</i> The number of multicast addresses in the <i>mc_addr_set</i> array. Equal to 0 when the function is invoked to flush the set of filtered addresses.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-ENOTSUP) if PMD of <i>port_id</i> doesn't support multicast filtering.</li> <li>(-ENOSPC) if <i>port_id</i> has not enough multicast filtering resources.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_eth_timesync_enable (uint16_t port_id)</h3>
<p>Enable IEEE1588/802.1AS timestamping for an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>-ENODEV: The port ID is invalid.</li> <li>-EIO: if device is removed.</li> <li>-ENOTSUP: The function is not supported by the Ethernet driver.</li>
</ul> <h3>int rte_eth_timesync_disable (uint16_t port_id)</h3>
<p>Disable IEEE1588/802.1AS timestamping for an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>-ENODEV: The port ID is invalid.</li> <li>-EIO: if device is removed.</li> <li>-ENOTSUP: The function is not supported by the Ethernet driver.</li>
</ul> <h3>int rte_eth_timesync_read_rx_timestamp (uint16_t port_id, struct timespec * timestamp, uint32_t flags)</h3>
<p>Read an IEEE1588/802.1AS Rx timestamp from an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>timestamp</i> Pointer to the timestamp struct.
<br/>
<i>flags</i> Device specific flags. Used to pass the Rx timesync register index to i40e. Unused in igb/ixgbe, pass 0 instead.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>-EINVAL: No timestamp is available.</li> <li>-ENODEV: The port ID is invalid.</li> <li>-EIO: if device is removed.</li> <li>-ENOTSUP: The function is not supported by the Ethernet driver.</li>
</ul> <h3>int rte_eth_timesync_read_tx_timestamp (uint16_t port_id, struct timespec * timestamp)</h3>
<p>Read an IEEE1588/802.1AS Tx timestamp from an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>timestamp</i> Pointer to the timestamp struct.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>-EINVAL: No timestamp is available.</li> <li>-ENODEV: The port ID is invalid.</li> <li>-EIO: if device is removed.</li> <li>-ENOTSUP: The function is not supported by the Ethernet driver.</li>
</ul> <h3>int rte_eth_timesync_adjust_time (uint16_t port_id, int64_t delta)</h3>
<p>Adjust the timesync clock on an Ethernet device.</p>

<p>This is usually used in conjunction with other Ethdev timesync functions to synchronize the device time using the IEEE1588/802.1AS protocol.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>delta</i> The adjustment in nanoseconds.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>-ENODEV: The port ID is invalid.</li> <li>-EIO: if device is removed.</li> <li>-ENOTSUP: The function is not supported by the Ethernet driver.</li>
</ul> <h3>__rte_experimental int rte_eth_timesync_adjust_freq (uint16_t port_id, int64_t ppm)</h3>
<p>Adjust the clock frequency on an Ethernet device.</p>

<p>Adjusts the base frequency by a specified percentage of ppm (parts per million). This is usually used in conjunction with other Ethdev timesync functions to synchronize the device time using the IEEE1588/802.1AS protocol.</p>

<p>The clock is subject to frequency deviation and rate of change drift due to the environment. The upper layer APP calculates the frequency compensation value of the slave clock relative to the master clock via a servo algorithm and adjusts the device clock frequency via &quot;rte_eth_timesync_adjust_freq()&quot;. Commonly used servo algorithms are pi/linreg/ntpshm, for implementation see: https://github.com/nxp-archive/openil_linuxptp.git.</p>

<p>The adjustment value obtained by the servo algorithm is usually in ppb (parts per billion). For consistency with the kernel driver .adjfine, the tuning values are in ppm. Note that 1 ppb is approximately 65.536 scaled ppm, see Linux kernel upstream commit 1060707e3809 (‘ptp: introduce helpers to adjust by scaled parts per million’).</p>

<p>In addition, the device reference frequency is usually also the stepping threshold for the servo algorithm, and the frequency up and down adjustment range is limited by the device. The device clock frequency should be adjusted with &quot;rte_eth_timesync_adjust_freq()&quot; every time the clock is synchronised. Also use ‘rte_eth_timesync_adjust_time()’ to update the device clock only if the absolute value of the master/slave clock offset is greater than or equal to the step threshold.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>ppm</i> Parts per million with 16-bit fractional field</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>-ENODEV: The port ID is invalid.</li> <li>-EIO: if device is removed.</li> <li>-ENOTSUP: The function is not supported by the Ethernet driver.</li>
</ul> <h3>int rte_eth_timesync_read_time (uint16_t port_id, struct timespec * time)</h3>
<p>Read the time from the timesync clock on an Ethernet device.</p>

<p>This is usually used in conjunction with other Ethdev timesync functions to synchronize the device time using the IEEE1588/802.1AS protocol.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>time</i> Pointer to the timespec struct that holds the time.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>-EINVAL: Bad parameter.</li>
</ul> <h3>int rte_eth_timesync_write_time (uint16_t port_id, const struct timespec * time)</h3>
<p>Set the time of the timesync clock on an Ethernet device.</p>

<p>This is usually used in conjunction with other Ethdev timesync functions to synchronize the device time using the IEEE1588/802.1AS protocol.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>time</i> Pointer to the timespec struct that holds the time.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>-EINVAL: No timestamp is available.</li> <li>-ENODEV: The port ID is invalid.</li> <li>-EIO: if device is removed.</li> <li>-ENOTSUP: The function is not supported by the Ethernet driver.</li>
</ul> <h3>__rte_experimental int rte_eth_read_clock (uint16_t port_id, uint64_t * clock)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Read the current clock counter of an Ethernet device</p>

<p>This returns the current raw clock value of an Ethernet device. It is a raw amount of ticks, with no given time reference. The value returned here is from the same clock than the one filling timestamp field of Rx packets when using hardware timestamp offload. Therefore it can be used to compute a precise conversion of the device clock to the real time.</p>

<p>E.g, a simple heuristic to derivate the frequency would be: uint64_t start, end; rte_eth_read_clock(port, start); rte_delay_ms(100); rte_eth_read_clock(port, end); double freq = (end - start) * 10;</p>

<p>Compute a common reference with: uint64_t base_time_sec = current_time(); uint64_t base_clock; rte_eth_read_clock(port, base_clock);</p>

<p>Then, convert the raw mbuf timestamp with: base_time_sec + (double)(*timestamp_dynfield(mbuf) - base_clock) / freq;</p>

<p>This simple example will not provide a very good accuracy. One must at least measure multiple times the frequency and do a regression. To avoid deviation from the system time, the common reference can be repeated from time to time. The integer division can also be converted by a multiplication and a shift for better performance.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>clock</i> Pointer to the uint64_t that holds the raw clock value.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>-ENODEV: The port ID is invalid.</li> <li>-ENOTSUP: The function is not supported by the Ethernet driver.</li> <li>-EINVAL: if bad parameter.</li>
</ul> <h3>int rte_eth_dev_get_port_by_name (const char * name, uint16_t * port_id)</h3>
<p>Get the port ID from device name. The device name should be specified as below:</p>
<ul> <li>PCIe address (Domain:Bus:Device.Function), for example- 0000:2:00.0</li> <li>SoC device name, for example- fsl-gmac0</li> <li>vdev dpdk name, for example- net_[pcap0|null0|tap0]</li>
</ul>
<p><b>Parameters</b></p>
<p><i>name</i> PCI address or name of the device.
<br/>
<i>port_id</i> Pointer to port identifier of the device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful and port_id is filled.</li> <li>(-ENODEV or -EINVAL) on failure.</li>
</ul> <h3>int rte_eth_dev_get_name_by_port (uint16_t port_id, char * name)</h3>
<p>Get the device name from port ID. The device name is specified as below:</p>
<ul> <li>PCIe address (Domain:Bus:Device.Function), for example- 0000:02:00.0</li> <li>SoC device name, for example- fsl-gmac0</li> <li>vdev dpdk name, for example- net_[pcap0|null0|tun0|tap0]</li>
</ul>
<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of the device.
<br/>
<i>name</i> Buffer of size RTE_ETH_NAME_MAX_LEN to store the name.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port_id</i> is invalid.</li> <li>(-EINVAL) on failure.</li>
</ul> <h3>int rte_eth_dev_adjust_nb_rx_tx_desc (uint16_t port_id, uint16_t * nb_rx_desc, uint16_t * nb_tx_desc)</h3>
<p>Check that numbers of Rx and Tx descriptors satisfy descriptors limits from the Ethernet device information, otherwise adjust them to boundaries.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>nb_rx_desc</i> A pointer to a uint16_t where the number of receive descriptors stored.
<br/>
<i>nb_tx_desc</i> A pointer to a uint16_t where the number of transmit descriptors stored.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP, -ENODEV or -EINVAL) on failure.</li>
</ul> <h3>int rte_eth_dev_pool_ops_supported (uint16_t port_id, const char * pool)</h3>
<p>Test if a port supports specific mempool ops.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of the Ethernet device.
<br/>
<i>pool</i> The name of the pool operations to test.</p>
<p><b>Returns</b></p> <ul> <li>0: best mempool ops choice for this port.</li> <li>1: mempool ops are supported for this port.</li> <li>-ENOTSUP: mempool ops not supported for this port.</li> <li>-ENODEV: Invalid port Identifier.</li> <li>-EINVAL: Pool param is null.</li>
</ul> <h3>void * rte_eth_dev_get_sec_ctx (uint16_t port_id)</h3>
<p>Get the security context for the Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of the Ethernet device</p>
<p><b>Returns</b></p> <ul> <li>NULL on error.</li> <li>pointer to security context on success.</li>
</ul> <h3>__rte_experimental int rte_eth_dev_hairpin_capability_get (uint16_t port_id, struct <b>rte_eth_hairpin_cap</b> * cap)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Query the device hairpin capabilities.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>cap</i> Pointer to a structure that will hold the hairpin capabilities.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>__rte_experimental int rte_eth_representor_info_get (uint16_t port_id, struct <b>rte_eth_representor_info</b> * info)</h3>
<p>Retrieve the representor info of the device.</p>

<p>Get device representor info to be able to calculate a unique representor ID.</p>
<p><b>See also</b></p>
<p>rte_eth_representor_id_get helper.</p>
<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the device.
<br/>
<i>info</i> A pointer to a representor info structure. NULL to return number of range entries and allocate memory for next call to store detail. The number of ranges that were written into this structure will be placed into its nb_ranges field. This number cannot be larger than the nb_ranges_alloc that by the user before calling this function. It can be smaller than the value returned by the function, however.</p>
<p><b>Returns</b></p> <ul> <li>(-ENOTSUP) if operation is not supported.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>(&gt;=0) number of available representor range entries.</li>
</ul> <h3>int rte_eth_rx_metadata_negotiate (uint16_t port_id, uint64_t * features)</h3>
<p>Negotiate the NIC's ability to deliver specific kinds of metadata to the PMD.</p>

<p>Invoke this API before the first <b>rte_eth_dev_configure()</b> invocation to let the PMD make preparations that are inconvenient to do later.</p>

<p>The negotiation process is as follows:</p>

<ul> <li>the application requests features intending to use at least some of them;</li> <li>the PMD responds with the guaranteed subset of the requested feature set;</li> <li>the application can retry negotiation with another set of features;</li> <li>the application can pass zero to clear the negotiation result;</li> <li>the last negotiated result takes effect upon the ethdev configure and start.</li>
</ul>
<p><b>Note</b></p>
<p>The PMD is supposed to first consider enabling the requested feature set in its entirety. Only if it fails to do so, does it have the right to respond with a smaller set of the originally requested features.</p>
<p>Return code (-ENOTSUP) does not necessarily mean that the requested features are unsupported. In this case, the application should just assume that these features can be used without prior negotiations.</p> <p><b>Parameters</b></p>
<p><i>port_id</i> Port (ethdev) identifier
<br/>
<i>features</i> Feature selection buffer</p>
<p><b>Returns</b></p> <ul> <li>(-EBUSY) if the port can't handle this in its current state;</li> <li>(-ENOTSUP) if the method itself is not supported by the PMD;</li> <li>(-ENODEV) if <i>port_id</i> is invalid;</li> <li>(-EINVAL) if <i>features</i> is NULL;</li> <li>(-EIO) if the device is removed;</li> <li>(0) on success</li>
</ul> <h3>__rte_experimental int rte_eth_ip_reassembly_capability_get (uint16_t port_id, struct <b>rte_eth_ip_reassembly_params</b> * capa)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Get IP reassembly capabilities supported by the PMD. This is the first API to be called for enabling the IP reassembly offload feature. PMD will return the maximum values of parameters that PMD can support and user can call <b>rte_eth_ip_reassembly_conf_set()</b> with param values lower than capability.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the device.
<br/>
<i>capa</i> A pointer to <b>rte_eth_ip_reassembly_params</b> structure.</p>
<p><b>Returns</b></p> <ul> <li>(-ENOTSUP) if offload configuration is not supported by device.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-EINVAL) if device is not configured or <i>capa</i> passed is NULL.</li> <li>(0) on success.</li>
</ul> <h3>__rte_experimental int rte_eth_ip_reassembly_conf_get (uint16_t port_id, struct <b>rte_eth_ip_reassembly_params</b> * conf)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Get IP reassembly configuration parameters currently set in PMD. The API will return error if the configuration is not already set using <b>rte_eth_ip_reassembly_conf_set()</b> before calling this API or if the device is not configured.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the device.
<br/>
<i>conf</i> A pointer to <b>rte_eth_ip_reassembly_params</b> structure.</p>
<p><b>Returns</b></p> <ul> <li>(-ENOTSUP) if offload configuration is not supported by device.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-EINVAL) if device is not configured or if <i>conf</i> passed is NULL or if configuration is not set using <b>rte_eth_ip_reassembly_conf_set()</b>.</li> <li>(0) on success.</li>
</ul> <h3>__rte_experimental int rte_eth_ip_reassembly_conf_set (uint16_t port_id, const struct <b>rte_eth_ip_reassembly_params</b> * conf)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Set IP reassembly configuration parameters if the PMD supports IP reassembly offload. User should first call <b>rte_eth_ip_reassembly_capability_get()</b> to check the maximum values supported by the PMD before setting the configuration. The use of this API is mandatory to enable this feature and should be called before <b>rte_eth_dev_start()</b>.</p>

<p>In datapath, PMD cannot guarantee that IP reassembly is always successful. Hence, PMD shall register mbuf dynamic field and dynamic flag using rte_eth_ip_reassembly_dynfield_register() to denote incomplete IP reassembly. If dynfield is not successfully registered, error will be returned and IP reassembly offload cannot be used.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the device.
<br/>
<i>conf</i> A pointer to <b>rte_eth_ip_reassembly_params</b> structure.</p>
<p><b>Returns</b></p> <ul> <li>(-ENOTSUP) if offload configuration is not supported by device.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EIO) if device is removed.</li> <li>(-EINVAL) if device is not configured or if device is already started or if <i>conf</i> passed is NULL or if mbuf dynfield is not registered successfully by the PMD.</li> <li>(0) on success.</li>
</ul> <h3>__rte_experimental int rte_eth_dev_priv_dump (uint16_t port_id, FILE * file)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Dump private info from device to a file. Provided data and the order depends on the PMD.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>file</i> A pointer to a file for output.</p>
<p><b>Returns</b></p> <ul> <li>(0) on success.</li> <li>(-ENODEV) if <i>port_id</i> is invalid.</li> <li>(-EINVAL) if null file.</li> <li>(-ENOTSUP) if the device does not support this function.</li> <li>(-EIO) if device is removed.</li>
</ul> <h3>__rte_experimental int rte_eth_rx_descriptor_dump (uint16_t port_id, uint16_t queue_id, uint16_t offset, uint16_t num, FILE * file)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Dump ethdev Rx descriptor info to a file.</p>

<p>This API is used for debugging, not a dataplane API.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> A Rx queue identifier on this port.
<br/>
<i>offset</i> The offset of the descriptor starting from tail. (0 is the next packet to be received by the driver).
<br/>
<i>num</i> The number of the descriptors to dump.
<br/>
<i>file</i> A pointer to a file for output.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>__rte_experimental int rte_eth_tx_descriptor_dump (uint16_t port_id, uint16_t queue_id, uint16_t offset, uint16_t num, FILE * file)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Dump ethdev Tx descriptor info to a file.</p>

<p>This API is used for debugging, not a dataplane API.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> A Tx queue identifier on this port.
<br/>
<i>offset</i> The offset of the descriptor starting from tail. (0 is the place where the next packet will be send).
<br/>
<i>num</i> The number of the descriptors to dump.
<br/>
<i>file</i> A pointer to a file for output.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>__rte_experimental int rte_eth_cman_info_get (uint16_t port_id, struct <b>rte_eth_cman_info</b> * info)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Retrieve the information for ethdev congestion management</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>info</i> A pointer to a structure of type <i></i><b>rte_eth_cman_info</b><i></i><b> to be filled with the information about congestion management.</b></p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if support for cman_info_get does not exist.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>__rte_experimental int rte_eth_cman_config_init (uint16_t port_id, struct <b>rte_eth_cman_config</b> * config)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Initialize the ethdev congestion management configuration structure with default values.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>config</i> A pointer to a structure of type <i></i><b>rte_eth_cman_config</b><i></i><b> to be initialized with default value.</b></p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if support for cman_config_init does not exist.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>__rte_experimental int rte_eth_cman_config_set (uint16_t port_id, const struct <b>rte_eth_cman_config</b> * config)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Configure ethdev congestion management</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>config</i> A pointer to a structure of type <i></i><b>rte_eth_cman_config</b><i></i><b> to be configured.</b></p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if support for cman_config_set does not exist.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>__rte_experimental int rte_eth_cman_config_get (uint16_t port_id, struct <b>rte_eth_cman_config</b> * config)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Retrieve the applied ethdev congestion management parameters for the given port.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>config</i> A pointer to a structure of type <i></i><b>rte_eth_cman_config</b><i></i><b> to retrieve congestion management parameters for the given object. Application must fill all parameters except mode_param parameter in struct </b><b>rte_eth_cman_config</b><b>.</b></p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if support for cman_config_get does not exist.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>uint16_t rte_eth_rx_burst (uint16_t port_id, uint16_t queue_id, struct <b>rte_mbuf</b> ** rx_pkts, const uint16_t nb_pkts) [inline], [static]</h3>
<p>Retrieve a burst of input packets from a receive queue of an Ethernet device. The retrieved packets are stored in <i></i><b>rte_mbuf</b><i></i><b> structures whose pointers are supplied in the </b><i>rx_pkts</i><b> array.</b></p>

<p>The <b>rte_eth_rx_burst()</b> function loops, parsing the Rx ring of the receive queue, up to <i>nb_pkts</i> packets, and for each completed Rx descriptor in the ring, it performs the following operations:</p>

<ul> <li>Initialize the <i></i><b>rte_mbuf</b><i></i><b> data structure associated with the Rx descriptor according to the information provided by the NIC into that Rx descriptor.</b></li> <li>Store the <i></i><b>rte_mbuf</b><i></i><b> data structure into the next entry of the </b><i>rx_pkts</i><b> array.</b></li> <li>Replenish the Rx descriptor with a new <i></i><b>rte_mbuf</b><i></i><b> buffer allocated from the memory pool associated with the receive queue at initialization time.</b></li>
</ul>
<p>When retrieving an input packet that was scattered by the controller into multiple receive descriptors, the <b>rte_eth_rx_burst()</b> function appends the associated <i></i><b>rte_mbuf</b><i></i><b> buffers to the first buffer of the packet.</b></p>

<p>The <b>rte_eth_rx_burst()</b> function returns the number of packets actually retrieved, which is the number of <i></i><b>rte_mbuf</b><i></i><b> data structures effectively supplied into the </b><i>rx_pkts</i><b> array. A return value equal to </b><i>nb_pkts</i><b> indicates that the Rx queue contained at least </b><i>rx_pkts</i><b> packets, and this is likely to signify that other received packets remain in the input queue. Applications implementing a &quot;retrieve as much received packets as possible&quot; policy can check this specific case and keep invoking the </b><b>rte_eth_rx_burst()</b><b> function until a value less than </b><i>nb_pkts</i><b> is returned.</b></p>

<p>This receive method has the following advantages:</p>

<ul> <li>It allows a run-to-completion network stack engine to retrieve and to immediately process received packets in a fast burst-oriented approach, avoiding the overhead of unnecessary intermediate packet queue/dequeue operations.</li> <li>Conversely, it also allows an asynchronous-oriented processing method to retrieve bursts of received packets and to immediately queue them for further parallel processing by another logical core, for instance. However, instead of having received packets being individually queued by the driver, this approach allows the caller of the <b>rte_eth_rx_burst()</b> function to queue a burst of retrieved packets at a time and therefore dramatically reduce the cost of enqueue/dequeue operations per packet.</li> <li>It allows the <b>rte_eth_rx_burst()</b> function of the driver to take advantage of burst-oriented hardware features (CPU cache, prefetch instructions, and so on) to minimize the number of CPU cycles per packet.</li>
</ul>
<p>To summarize, the proposed receive API enables many burst-oriented optimizations in both synchronous and asynchronous packet processing environments with no overhead in both cases.</p>

<p><b>Note</b></p>
<p>Some drivers using vector instructions require that <i>nb_pkts</i> is divisible by 4 or 8, depending on the driver implementation.</p>
<p>The <b>rte_eth_rx_burst()</b> function does not provide any error notification to avoid the corresponding overhead. As a hint, the upper-level application might check the status of the device link once being systematically returned a 0 value for a given number of tries.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The index of the receive queue from which to retrieve input packets. The value must be in the range [0, nb_rx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>rx_pkts</i> The address of an array of pointers to <i></i><b>rte_mbuf</b><i></i><b> structures that must be large enough to store </b><i>nb_pkts</i><b> pointers in it.</b>
<br/>
<i>nb_pkts</i> The maximum number of packets to retrieve. The value must be divisible by 8 in order to work with any driver.</p>
<p><b>Returns</b></p>
<p>The number of packets actually retrieved, which is the number of pointers to <i></i><b>rte_mbuf</b><i></i><b> structures effectively supplied to the </b><i>rx_pkts</i><b> array.</b></p>
<p>Definition at line <b>6348</b> of file <b>rte_ethdev.h</b>.</p> <h3>int rte_eth_rx_queue_count (uint16_t port_id, uint16_t queue_id) [inline], [static]</h3>
<p>Get the number of used descriptors of a Rx queue</p>

<p>Since it's a dataplane function, no check is performed on port_id and queue_id. The caller must therefore ensure that the port is enabled and the queue is configured and running.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The queue ID on the specific port.</p>
<p><b>Returns</b></p>
<p>The number of used descriptors in the specific queue, or:</p><ul> <li>(-ENODEV) if <i>port_id</i> is invalid.</li> <li>(-EINVAL) if <i>queue_id</i> is invalid</li> <li>(-ENOTSUP) if the device does not support this function</li>
</ul> <p>Definition at line <b>6426</b> of file <b>rte_ethdev.h</b>.</p> <h3>int rte_eth_rx_descriptor_status (uint16_t port_id, uint16_t queue_id, uint16_t offset) [inline], [static]</h3>
<p>Check the status of a Rx descriptor in the queue</p>

<p>It should be called in a similar context than the Rx function:</p>
<ul> <li>on a dataplane core</li> <li>not concurrently on the same queue</li>
</ul>
<p>Since it's a dataplane function, no check is performed on port_id and queue_id. The caller must therefore ensure that the port is enabled and the queue is configured and running.</p>

<p>Note: accessing to a random descriptor in the ring may trigger cache misses and have a performance impact.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> A valid port identifier of the Ethernet device which.
<br/>
<i>queue_id</i> A valid Rx queue identifier on this port.
<br/>
<i>offset</i> The offset of the descriptor starting from tail (0 is the next packet to be received by the driver).</p>
<p><b>Returns</b></p> <ul> <li>(RTE_ETH_RX_DESC_AVAIL): Descriptor is available for the hardware to receive a packet.</li> <li>(RTE_ETH_RX_DESC_DONE): Descriptor is done, it is filled by hw, but not yet processed by the driver (i.e. in the receive queue).</li> <li>(RTE_ETH_RX_DESC_UNAVAIL): Descriptor is unavailable, either hold by the driver and not yet returned to hw, or reserved by the hw.</li> <li>(-EINVAL) bad descriptor offset.</li> <li>(-ENOTSUP) if the device does not support this function.</li> <li>(-ENODEV) bad port or queue (only if compiled with debug).</li>
</ul> <p>Definition at line <b>6496</b> of file <b>rte_ethdev.h</b>.</p> <h3>int rte_eth_tx_descriptor_status (uint16_t port_id, uint16_t queue_id, uint16_t offset) [inline], [static]</h3>
<p>Check the status of a Tx descriptor in the queue.</p>

<p>It should be called in a similar context than the Tx function:</p>
<ul> <li>on a dataplane core</li> <li>not concurrently on the same queue</li>
</ul>
<p>Since it's a dataplane function, no check is performed on port_id and queue_id. The caller must therefore ensure that the port is enabled and the queue is configured and running.</p>

<p>Note: accessing to a random descriptor in the ring may trigger cache misses and have a performance impact.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> A valid port identifier of the Ethernet device which.
<br/>
<i>queue_id</i> A valid Tx queue identifier on this port.
<br/>
<i>offset</i> The offset of the descriptor starting from tail (0 is the place where the next packet will be send).</p>
<p><b>Returns</b></p> <ul> <li>(RTE_ETH_TX_DESC_FULL) Descriptor is being processed by the hw, i.e. in the transmit queue.</li> <li>(RTE_ETH_TX_DESC_DONE) Hardware is done with this descriptor, it can be reused by the driver.</li> <li>(RTE_ETH_TX_DESC_UNAVAIL): Descriptor is unavailable, reserved by the driver or the hardware.</li> <li>(-EINVAL) bad descriptor offset.</li> <li>(-ENOTSUP) if the device does not support this function.</li> <li>(-ENODEV) bad port or queue (only if compiled with debug).</li>
</ul> <p>Definition at line <b>6565</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t rte_eth_tx_burst (uint16_t port_id, uint16_t queue_id, struct <b>rte_mbuf</b> ** tx_pkts, uint16_t nb_pkts) [inline], [static]</h3>
<p>Send a burst of output packets on a transmit queue of an Ethernet device.</p>

<p>The <b>rte_eth_tx_burst()</b> function is invoked to transmit output packets on the output queue <i>queue_id</i> of the Ethernet device designated by its <i>port_id</i>. The <i>nb_pkts</i> parameter is the number of packets to send which are supplied in the <i>tx_pkts</i> array of <i></i><b>rte_mbuf</b><i></i><b> structures, each of them allocated from a pool created with </b><b>rte_pktmbuf_pool_create()</b><b>. The </b><b>rte_eth_tx_burst()</b><b> function loops, sending </b><i>nb_pkts</i><b> packets, up to the number of transmit descriptors available in the Tx ring of the transmit queue. For each packet to send, the </b><b>rte_eth_tx_burst()</b><b> function performs the following operations:</b></p>

<ul> <li>Pick up the next available descriptor in the transmit ring.</li> <li>Free the network buffer previously sent with that descriptor, if any.</li> <li>Initialize the transmit descriptor with the information provided in the *rte_mbuf data structure.</li>
</ul>
<p>In the case of a segmented packet composed of a list of <i></i><b>rte_mbuf</b><i></i><b> buffers, the </b><b>rte_eth_tx_burst()</b><b> function uses several transmit descriptors of the ring.</b></p>

<p>The <b>rte_eth_tx_burst()</b> function returns the number of packets it actually sent. A return value equal to <i>nb_pkts</i> means that all packets have been sent, and this is likely to signify that other output packets could be immediately transmitted again. Applications that implement a &quot;send as many packets to transmit as possible&quot; policy can check this specific case and keep invoking the <b>rte_eth_tx_burst()</b> function until a value less than <i>nb_pkts</i> is returned.</p>

<p>It is the responsibility of the <b>rte_eth_tx_burst()</b> function to transparently free the memory buffers of packets previously sent. This feature is driven by the <i>tx_free_thresh</i> value supplied to the <b>rte_eth_dev_configure()</b> function at device configuration time. When the number of free Tx descriptors drops below this threshold, the <b>rte_eth_tx_burst()</b> function must [attempt to] free the <i></i><b>rte_mbuf</b><i></i><b> buffers of those packets whose transmission was effectively completed.</b></p>

<p>If the PMD is RTE_ETH_TX_OFFLOAD_MT_LOCKFREE capable, multiple threads can invoke this function concurrently on the same Tx queue without SW lock.</p>
<p><b>See also</b></p>
<p><b>rte_eth_dev_info_get</b>, struct <b>rte_eth_txconf::offloads</b></p>
<p><b>rte_eth_tx_prepare</b> to perform some prior checks or adjustments for offloads.</p> <p><b>Note</b></p>
<p>This function must not modify mbufs (including packets data) unless the refcnt is 1. An exception is the bonding PMD, which does not have &quot;Tx prepare&quot; support, in this case, mbufs may be modified.</p>
<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The index of the transmit queue through which output packets must be sent. The value must be in the range [0, nb_tx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>tx_pkts</i> The address of an array of <i>nb_pkts</i> pointers to <i></i><b>rte_mbuf</b><i></i><b> structures which contain the output packets.</b>
<br/>
<i>nb_pkts</i> The maximum number of packets to transmit.</p>
<p><b>Returns</b></p>
<p>The number of output packets actually stored in transmit descriptors of the transmit ring. The return value can be less than the value of the <i>tx_pkts</i> parameter when the transmit ring is full or has been filled up.</p>
<p>Definition at line <b>6687</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t rte_eth_tx_prepare (uint16_t port_id, uint16_t queue_id, struct <b>rte_mbuf</b> ** tx_pkts, uint16_t nb_pkts) [inline], [static]</h3>
<p>Process a burst of output packets on a transmit queue of an Ethernet device.</p>

<p>The <b>rte_eth_tx_prepare()</b> function is invoked to prepare output packets to be transmitted on the output queue <i>queue_id</i> of the Ethernet device designated by its <i>port_id</i>. The <i>nb_pkts</i> parameter is the number of packets to be prepared which are supplied in the <i>tx_pkts</i> array of <i></i><b>rte_mbuf</b><i></i><b> structures, each of them allocated from a pool created with </b><b>rte_pktmbuf_pool_create()</b><b>. For each packet to send, the </b><b>rte_eth_tx_prepare()</b><b> function performs the following operations:</b></p>

<ul> <li>Check if packet meets devices requirements for Tx offloads.</li> <li>Check limitations about number of segments.</li> <li>Check additional requirements when debug is enabled.</li> <li>Update and/or reset required checksums when Tx offload is set for packet.</li>
</ul>
<p>Since this function can modify packet data, provided mbufs must be safely writable (e.g. modified data cannot be in shared segment).</p>

<p>The <b>rte_eth_tx_prepare()</b> function returns the number of packets ready to be sent. A return value equal to <i>nb_pkts</i> means that all packets are valid and ready to be sent, otherwise stops processing on the first invalid packet and leaves the rest packets untouched.</p>

<p>When this functionality is not implemented in the driver, all packets are are returned untouched.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device. The value must be a valid port ID.
<br/>
<i>queue_id</i> The index of the transmit queue through which output packets must be sent. The value must be in the range [0, nb_tx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>tx_pkts</i> The address of an array of <i>nb_pkts</i> pointers to <i></i><b>rte_mbuf</b><i></i><b> structures which contain the output packets.</b>
<br/>
<i>nb_pkts</i> The maximum number of packets to process.</p>
<p><b>Returns</b></p>
<p>The number of packets correct and ready to be sent. The return value can be less than the value of the <i>tx_pkts</i> parameter when some packet doesn't meet devices requirements with rte_errno set appropriately:</p><ul> <li>EINVAL: offload flags are not correctly set</li> <li>ENOTSUP: the offload feature is not supported by the hardware</li> <li>ENODEV: if <i>port_id</i> is invalid (with debug enabled only)</li>
</ul> <p>Definition at line <b>6804</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t rte_eth_tx_buffer_flush (uint16_t port_id, uint16_t queue_id, struct <b>rte_eth_dev_tx_buffer</b> * buffer) [inline], [static]</h3>
<p>Send any packets queued up for transmission on a port and HW queue</p>

<p>This causes an explicit flush of packets previously buffered via the <b>rte_eth_tx_buffer()</b> function. It returns the number of packets successfully sent to the NIC, and calls the error callback for any unsent packets. Unless explicitly set up otherwise, the default callback simply frees the unsent packets back to the owning mempool.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The index of the transmit queue through which output packets must be sent. The value must be in the range [0, nb_tx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>buffer</i> Buffer of packets to be transmit.</p>
<p><b>Returns</b></p>
<p>The number of packets successfully sent to the Ethernet device. The error callback is called for any packets which could not be sent.</p>
<p>Definition at line <b>6888</b> of file <b>rte_ethdev.h</b>.</p> <h3><b>__rte_always_inline</b> uint16_t rte_eth_tx_buffer (uint16_t port_id, uint16_t queue_id, struct <b>rte_eth_dev_tx_buffer</b> * buffer, struct <b>rte_mbuf</b> * tx_pkt) [static]</h3>
<p>Buffer a single packet for future transmission on a port and queue</p>

<p>This function takes a single mbuf/packet and buffers it for later transmission on the particular port and queue specified. Once the buffer is full of packets, an attempt will be made to transmit all the buffered packets. In case of error, where not all packets can be transmitted, a callback is called with the unsent packets as a parameter. If no callback is explicitly set up, the unsent packets are just freed back to the owning mempool. The function returns the number of packets actually sent i.e. 0 if no buffer flush occurred, otherwise the number of packets successfully flushed</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> The index of the transmit queue through which output packets must be sent. The value must be in the range [0, nb_tx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>buffer</i> Buffer used to collect packets to be sent.
<br/>
<i>tx_pkt</i> Pointer to the packet mbuf to be sent.</p>
<p><b>Returns</b></p>
<p>0 = packet has been buffered for later transmission N &gt; 0 = packet has been buffered, and the buffer was subsequently flushed, causing N packets to be sent, and the error callback to be called for the rest.</p>
<p>Definition at line <b>6941</b> of file <b>rte_ethdev.h</b>.</p> <h3>__rte_experimental uint16_t rte_eth_recycle_mbufs (uint16_t rx_port_id, uint16_t rx_queue_id, uint16_t tx_port_id, uint16_t tx_queue_id, struct <b>rte_eth_recycle_rxq_info</b> * recycle_rxq_info) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Recycle used mbufs from a transmit queue of an Ethernet device, and move these mbufs into a mbuf ring for a receive queue of an Ethernet device. This can bypass mempool path to save CPU cycles.</p>

<p>The <b>rte_eth_recycle_mbufs()</b> function loops, with <b>rte_eth_rx_burst()</b> and <b>rte_eth_tx_burst()</b> functions, freeing Tx used mbufs and replenishing Rx descriptors. The number of recycling mbufs depends on the request of Rx mbuf ring, with the constraint of enough used mbufs from Tx mbuf ring.</p>

<p>For each recycling mbufs, the <b>rte_eth_recycle_mbufs()</b> function performs the following operations:</p>

<ul> <li>Copy used <i></i><b>rte_mbuf</b><i></i><b> buffer pointers from Tx mbuf ring into Rx mbuf ring.</b></li> <li>Replenish the Rx descriptors with the recycling <i></i><b>rte_mbuf</b><i></i><b> mbufs freed from the Tx mbuf ring.</b></li>
</ul>
<p>This function spilts Rx and Tx path with different callback functions. The callback function recycle_tx_mbufs_reuse is for Tx driver. The callback function recycle_rx_descriptors_refill is for Rx driver. <b>rte_eth_recycle_mbufs()</b> can support the case that Rx Ethernet device is different from Tx Ethernet device.</p>

<p>It is the responsibility of users to select the Rx/Tx queue pair to recycle mbufs. Before call this function, users must call rte_eth_recycle_rxq_info_get function to retrieve selected Rx queue information.</p>
<p><b>See also</b></p>
<p>rte_eth_recycle_rxq_info_get, struct <b>rte_eth_recycle_rxq_info</b></p>
<p>Currently, the <b>rte_eth_recycle_mbufs()</b> function can support to feed 1 Rx queue from 2 Tx queues in the same thread. Do not pair the Rx queue and Tx queue in different threads, in order to avoid memory error rewriting.</p>

<p><b>Parameters</b></p>
<p><i>rx_port_id</i> Port identifying the receive side.
<br/>
<i>rx_queue_id</i> The index of the receive queue identifying the receive side. The value must be in the range [0, nb_rx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>tx_port_id</i> Port identifying the transmit side.
<br/>
<i>tx_queue_id</i> The index of the transmit queue identifying the transmit side. The value must be in the range [0, nb_tx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.
<br/>
<i>recycle_rxq_info</i> A pointer to a structure of type <i></i><b>rte_eth_recycle_rxq_info</b><i></i><b> which contains the information of the Rx queue mbuf ring.</b></p>
<p><b>Returns</b></p>
<p>The number of recycling mbufs.</p>
<p>Definition at line <b>7006</b> of file <b>rte_ethdev.h</b>.</p> <h3>__rte_experimental int rte_eth_buffer_split_get_supported_hdr_ptypes (uint16_t port_id, uint32_t * ptypes, int num)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Get supported header protocols to split on Rx.</p>

<p>When a packet type is announced to be split, it <i>must</i> be supported by the PMD. For instance, if eth-ipv4, eth-ipv4-udp is announced, the PMD must return the following packet types for these packets:</p>
<ul> <li>Ether/IPv4 -&gt; RTE_PTYPE_L2_ETHER | RTE_PTYPE_L3_IPV4</li> <li>Ether/IPv4/UDP -&gt; RTE_PTYPE_L2_ETHER | RTE_PTYPE_L3_IPV4 | RTE_PTYPE_L4_UDP</li>
</ul>
<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the device.
<br/>
<i>ptypes</i> An array pointer to store supported protocol headers, allocated by caller. These ptypes are composed with RTE_PTYPE_*.
<br/>
<i>num</i> Size of the array pointed by param ptypes.</p>
<p><b>Returns</b></p> <ul> <li>(&gt;=0) Number of supported ptypes. If the number of types exceeds num, only num entries will be filled into the ptypes array, but the full count of supported ptypes will be returned.</li> <li>(-ENOTSUP) if header protocol is not supported by device.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>__rte_experimental int rte_eth_tx_queue_count (uint16_t port_id, uint16_t queue_id) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice.</p>
<p>Get the number of used descriptors of a Tx queue.</p>

<p>This function retrieves the number of used descriptors of a transmit queue. Applications can use this API in the fast path to inspect Tx queue occupancy and take appropriate actions based on the available free descriptors. An example action could be implementing Random Early Discard (RED).</p>

<p>Since it's a fast-path function, no check is performed on port_id and queue_id. The caller must therefore ensure that the port is enabled and the queue is configured and running.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the device.
<br/>
<i>queue_id</i> The index of the transmit queue. The value must be in the range [0, nb_tx_queue - 1] previously supplied to <b>rte_eth_dev_configure()</b>.</p>
<p><b>Returns</b></p>
<p>The number of used descriptors in the specific queue, or:</p><ul> <li>(-ENODEV) if <i>port_id</i> is invalid. Enabled only when RTE_ETHDEV_DEBUG_TX is enabled.</li> <li>(-EINVAL) if <i>queue_id</i> is invalid. Enabled only when RTE_ETHDEV_DEBUG_TX is enabled.</li> <li>(-ENOTSUP) if the device does not support this function.</li>
</ul> <p><b>Note</b></p>
<p>This function is designed for fast-path use.</p>
<p>There is no requirement to call this function before <b>rte_eth_tx_burst()</b> invocation.</p>

<p>Utilize this function exclusively when the caller needs to determine the used queue count across all descriptors of a Tx queue. If the use case only involves checking the status of a specific descriptor slot, opt for <b>rte_eth_tx_descriptor_status()</b> instead.</p> <p>Definition at line <b>7146</b> of file <b>rte_ethdev.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_flow_template_table_resize_complete(3)"
name: "rte_flow_template_table_resize_complete"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_template_table_resize_complete/"
description: "rte_flow.h"
---

<p>rte_flow.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_ether.h&gt;
#include &lt;rte_arp.h&gt;
#include &lt;rte_icmp.h&gt;
#include &lt;rte_ip.h&gt;
#include &lt;rte_sctp.h&gt;
#include &lt;rte_tcp.h&gt;
#include &lt;rte_udp.h&gt;
#include &lt;rte_vxlan.h&gt;
#include &lt;rte_esp.h&gt;
#include &lt;rte_higig.h&gt;
#include &lt;rte_ecpri.h&gt;
#include &lt;rte_bitops.h&gt;
#include &lt;rte_mbuf_dyn.h&gt;
#include &lt;rte_meter.h&gt;
#include &lt;rte_gtp.h&gt;
#include &lt;rte_l2tpv2.h&gt;
#include &lt;rte_ppp.h&gt;
#include &lt;rte_gre.h&gt;
#include &lt;rte_macsec.h&gt;
#include &lt;rte_ib.h&gt;
#include 'rte_ethdev.h'</code></pre><h3>Data Structures</h3><p>struct rte_flow_attr struct rte_flow_item_quota struct rte_flow_item_higig2_hdr struct rte_flow_item_any struct rte_flow_item_port_id struct rte_flow_item_raw struct rte_flow_item_eth struct rte_flow_item_vlan struct rte_flow_item_ipv4 struct rte_flow_item_ipv6 struct rte_flow_item_ipv6_routing_ext struct rte_flow_item_icmp struct rte_flow_item_udp struct rte_flow_item_tcp struct rte_flow_item_sctp struct rte_flow_item_vxlan struct rte_flow_item_e_tag struct rte_flow_item_nvgre struct rte_flow_item_mpls struct rte_flow_item_gre struct rte_flow_item_gre_opt struct rte_flow_item_macsec struct rte_flow_item_fuzzy struct rte_flow_item_gtp struct rte_flow_item_esp struct rte_flow_item_geneve struct rte_flow_item_vxlan_gpe struct rte_flow_item_arp_eth_ipv4 struct rte_flow_item_ipv6_ext struct rte_flow_item_ipv6_frag_ext struct rte_flow_item_icmp6 struct rte_flow_item_icmp6_echo struct rte_flow_item_icmp6_nd_ns struct rte_flow_item_icmp6_nd_na struct rte_flow_item_icmp6_nd_opt struct rte_flow_item_icmp6_nd_opt_sla_eth struct rte_flow_item_icmp6_nd_opt_tla_eth struct rte_flow_item_meta struct rte_flow_item_gtp_psc struct rte_flow_item_pppoe struct rte_flow_item_pppoe_proto_id struct rte_flow_item_tag struct rte_flow_item_l2tpv3oip struct rte_flow_item_mark struct rte_flow_item_nsh struct rte_flow_item_igmp struct rte_flow_item_ah struct rte_flow_item_pfcp struct rte_flow_item_ecpri struct rte_flow_item_geneve_opt struct rte_flow_item_integrity struct rte_flow_item_conntrack struct rte_flow_item_ethdev struct rte_flow_item_l2tpv2 struct rte_flow_item_ppp struct rte_flow_item_ib_bth struct rte_flow_item_random struct rte_flow_item struct rte_flow_item_flex struct rte_flow_item_flex_field struct rte_flow_item_flex_link struct rte_flow_item_flex_conf struct rte_flow_item_meter_color struct rte_flow_item_aggr_affinity struct rte_flow_item_tx_queue struct rte_flow_item_ptype struct rte_flow_field_data struct rte_flow_item_compare struct rte_flow_action_quota struct rte_flow_query_quota struct rte_flow_update_quota struct rte_flow_action_mark struct rte_flow_action_jump struct rte_flow_action_queue struct rte_flow_action_age struct rte_flow_query_age struct rte_flow_update_age struct rte_flow_action_count struct rte_flow_query_count struct rte_flow_action_rss struct rte_flow_action_vf struct rte_flow_action_port_id struct rte_flow_action_meter struct rte_flow_action_security struct rte_flow_action_nat64 struct rte_flow_action_of_push_vlan struct rte_flow_action_of_set_vlan_vid struct rte_flow_action_of_set_vlan_pcp struct rte_flow_action_of_pop_mpls struct rte_flow_action_of_push_mpls struct rte_flow_action_vxlan_encap struct rte_flow_action_nvgre_encap struct rte_flow_action_raw_encap struct rte_flow_action_raw_decap struct rte_flow_action_set_ipv4 struct rte_flow_action_set_ipv6 struct rte_flow_action_ipv6_ext_push struct rte_flow_action_ipv6_ext_remove struct rte_flow_action_set_tp struct rte_flow_action_set_ttl struct rte_flow_action_set_mac struct rte_flow_action_set_tag struct rte_flow_action_set_meta struct rte_flow_action_set_dscp struct rte_flow_tcp_dir_param struct rte_flow_action_conntrack struct rte_flow_modify_conntrack struct rte_flow_action_meter_color struct rte_flow_action_ethdev struct rte_flow_action_modify_field struct rte_flow_action_meter_mark struct rte_flow_update_meter_mark struct rte_flow_indirect_update_flow_meter_mark struct rte_flow_action_prog_argument struct rte_flow_action_prog struct rte_flow_action_jump_to_table_index struct rte_flow_action struct rte_flow_action_sample struct rte_flow_error struct rte_flow_conv_rule struct rte_flow_desc struct rte_flow_indir_action_conf struct rte_flow_restore_info struct rte_flow_port_info struct rte_flow_queue_info struct rte_flow_port_attr struct rte_flow_queue_attr struct rte_flow_pattern_template_attr struct rte_flow_actions_template_attr struct rte_flow_template_table_attr struct rte_flow_op_attr struct rte_flow_op_result struct rte_flow_action_indirect_list</p><h3>Macros</h3><pre><code>#define RTE_FLOW_CONNTRACK_PKT_STATE_VALID RTE_BIT32(0)
#define RTE_FLOW_CONNTRACK_PKT_STATE_CHANGED RTE_BIT32(1)
#define RTE_FLOW_CONNTRACK_PKT_STATE_INVALID RTE_BIT32(2)
#define RTE_FLOW_CONNTRACK_PKT_STATE_DISABLED RTE_BIT32(3)
#define RTE_FLOW_CONNTRACK_PKT_STATE_BAD RTE_BIT32(4)
#define RTE_FLOW_RESTORE_INFO_TUNNEL RTE_BIT64(0)
#define RTE_FLOW_RESTORE_INFO_ENCAPSULATED RTE_BIT64(1)
#define RTE_FLOW_RESTORE_INFO_GROUP_ID RTE_BIT64(2)
#define RTE_FLOW_PORT_FLAG_STRICT_QUEUE RTE_BIT32(0)
#define RTE_FLOW_PORT_FLAG_SHARE_INDIRECT RTE_BIT32(1)</code></pre><p>Flags for template table attribute. Each bit is an optional hint for table specialization, offering a potential optimization at driver layer. The driver can ignore the hints silently. The hints do not replace any matching criteria.</p><pre><code>#define RTE_FLOW_TABLE_SPECIALIZE_TRANSFER_WIRE_ORIG RTE_BIT32(0)
#define RTE_FLOW_TABLE_SPECIALIZE_TRANSFER_VPORT_ORIG RTE_BIT32(1)
#define RTE_FLOW_TABLE_SPECIALIZE_RESIZABLE RTE_BIT32(2)</code></pre><h3>Enumerations</h3><p>enum rte_flow_item_type { RTE_FLOW_ITEM_TYPE_END, RTE_FLOW_ITEM_TYPE_VOID, RTE_FLOW_ITEM_TYPE_INVERT, RTE_FLOW_ITEM_TYPE_ANY, RTE_FLOW_ITEM_TYPE_PORT_ID, RTE_FLOW_ITEM_TYPE_RAW, RTE_FLOW_ITEM_TYPE_ETH, RTE_FLOW_ITEM_TYPE_VLAN, RTE_FLOW_ITEM_TYPE_IPV4, RTE_FLOW_ITEM_TYPE_IPV6, RTE_FLOW_ITEM_TYPE_ICMP, RTE_FLOW_ITEM_TYPE_UDP, RTE_FLOW_ITEM_TYPE_TCP, RTE_FLOW_ITEM_TYPE_SCTP, RTE_FLOW_ITEM_TYPE_VXLAN, RTE_FLOW_ITEM_TYPE_E_TAG, RTE_FLOW_ITEM_TYPE_NVGRE, RTE_FLOW_ITEM_TYPE_MPLS, RTE_FLOW_ITEM_TYPE_GRE, RTE_FLOW_ITEM_TYPE_FUZZY, RTE_FLOW_ITEM_TYPE_GTP, RTE_FLOW_ITEM_TYPE_GTPC, RTE_FLOW_ITEM_TYPE_GTPU, RTE_FLOW_ITEM_TYPE_ESP, RTE_FLOW_ITEM_TYPE_GENEVE, RTE_FLOW_ITEM_TYPE_VXLAN_GPE, RTE_FLOW_ITEM_TYPE_ARP_ETH_IPV4, RTE_FLOW_ITEM_TYPE_IPV6_EXT, RTE_FLOW_ITEM_TYPE_ICMP6, RTE_FLOW_ITEM_TYPE_ICMP6_ND_NS, RTE_FLOW_ITEM_TYPE_ICMP6_ND_NA, RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT, RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT_SLA_ETH, RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT_TLA_ETH, RTE_FLOW_ITEM_TYPE_MARK, RTE_FLOW_ITEM_TYPE_META, RTE_FLOW_ITEM_TYPE_GRE_KEY, RTE_FLOW_ITEM_TYPE_GTP_PSC, RTE_FLOW_ITEM_TYPE_PPPOES, RTE_FLOW_ITEM_TYPE_PPPOED, RTE_FLOW_ITEM_TYPE_PPPOE_PROTO_ID, RTE_FLOW_ITEM_TYPE_NSH, RTE_FLOW_ITEM_TYPE_IGMP, RTE_FLOW_ITEM_TYPE_AH, RTE_FLOW_ITEM_TYPE_HIGIG2, RTE_FLOW_ITEM_TYPE_TAG, RTE_FLOW_ITEM_TYPE_L2TPV3OIP, RTE_FLOW_ITEM_TYPE_PFCP, RTE_FLOW_ITEM_TYPE_ECPRI, RTE_FLOW_ITEM_TYPE_IPV6_FRAG_EXT, RTE_FLOW_ITEM_TYPE_GENEVE_OPT, RTE_FLOW_ITEM_TYPE_INTEGRITY, RTE_FLOW_ITEM_TYPE_CONNTRACK, RTE_FLOW_ITEM_TYPE_PORT_REPRESENTOR, RTE_FLOW_ITEM_TYPE_REPRESENTED_PORT, RTE_FLOW_ITEM_TYPE_FLEX, RTE_FLOW_ITEM_TYPE_L2TPV2, RTE_FLOW_ITEM_TYPE_PPP, RTE_FLOW_ITEM_TYPE_GRE_OPTION, RTE_FLOW_ITEM_TYPE_MACSEC, RTE_FLOW_ITEM_TYPE_METER_COLOR, RTE_FLOW_ITEM_TYPE_IPV6_ROUTING_EXT, RTE_FLOW_ITEM_TYPE_ICMP6_ECHO_REQUEST, RTE_FLOW_ITEM_TYPE_ICMP6_ECHO_REPLY, RTE_FLOW_ITEM_TYPE_QUOTA, RTE_FLOW_ITEM_TYPE_AGGR_AFFINITY, RTE_FLOW_ITEM_TYPE_TX_QUEUE, RTE_FLOW_ITEM_TYPE_IB_BTH, RTE_FLOW_ITEM_TYPE_PTYPE, RTE_FLOW_ITEM_TYPE_RANDOM, RTE_FLOW_ITEM_TYPE_COMPARE } enum rte_flow_quota_state { RTE_FLOW_QUOTA_STATE_PASS, RTE_FLOW_QUOTA_STATE_BLOCK } enum rte_flow_item_flex_field_mode { FIELD_MODE_DUMMY = 0, FIELD_MODE_FIXED, FIELD_MODE_OFFSET, FIELD_MODE_BITMASK } enum rte_flow_item_flex_tunnel_mode { FLEX_TUNNEL_MODE_SINGLE = 0, FLEX_TUNNEL_MODE_OUTER, FLEX_TUNNEL_MODE_INNER, FLEX_TUNNEL_MODE_MULTI, FLEX_TUNNEL_MODE_TUNNEL } enum rte_flow_field_id { RTE_FLOW_FIELD_START = 0, RTE_FLOW_FIELD_MAC_DST, RTE_FLOW_FIELD_MAC_SRC, RTE_FLOW_FIELD_VLAN_TYPE, RTE_FLOW_FIELD_VLAN_ID, RTE_FLOW_FIELD_MAC_TYPE, RTE_FLOW_FIELD_IPV4_DSCP, RTE_FLOW_FIELD_IPV4_TTL, RTE_FLOW_FIELD_IPV4_SRC, RTE_FLOW_FIELD_IPV4_DST, RTE_FLOW_FIELD_IPV6_DSCP, RTE_FLOW_FIELD_IPV6_HOPLIMIT, RTE_FLOW_FIELD_IPV6_SRC, RTE_FLOW_FIELD_IPV6_DST, RTE_FLOW_FIELD_TCP_PORT_SRC, RTE_FLOW_FIELD_TCP_PORT_DST, RTE_FLOW_FIELD_TCP_SEQ_NUM, RTE_FLOW_FIELD_TCP_ACK_NUM, RTE_FLOW_FIELD_TCP_FLAGS, RTE_FLOW_FIELD_UDP_PORT_SRC, RTE_FLOW_FIELD_UDP_PORT_DST, RTE_FLOW_FIELD_VXLAN_VNI, RTE_FLOW_FIELD_GENEVE_VNI, RTE_FLOW_FIELD_GTP_TEID, RTE_FLOW_FIELD_TAG, RTE_FLOW_FIELD_MARK, RTE_FLOW_FIELD_META, RTE_FLOW_FIELD_POINTER, RTE_FLOW_FIELD_VALUE, RTE_FLOW_FIELD_IPV4_ECN, RTE_FLOW_FIELD_IPV6_ECN, RTE_FLOW_FIELD_GTP_PSC_QFI, RTE_FLOW_FIELD_METER_COLOR, RTE_FLOW_FIELD_IPV6_PROTO, RTE_FLOW_FIELD_FLEX_ITEM, RTE_FLOW_FIELD_HASH_RESULT, RTE_FLOW_FIELD_GENEVE_OPT_TYPE, RTE_FLOW_FIELD_GENEVE_OPT_CLASS, RTE_FLOW_FIELD_GENEVE_OPT_DATA, RTE_FLOW_FIELD_MPLS, RTE_FLOW_FIELD_TCP_DATA_OFFSET, RTE_FLOW_FIELD_IPV4_IHL, RTE_FLOW_FIELD_IPV4_TOTAL_LEN, RTE_FLOW_FIELD_IPV6_PAYLOAD_LEN, RTE_FLOW_FIELD_IPV4_PROTO, RTE_FLOW_FIELD_IPV6_FLOW_LABEL, RTE_FLOW_FIELD_IPV6_TRAFFIC_CLASS, RTE_FLOW_FIELD_ESP_SPI, RTE_FLOW_FIELD_ESP_SEQ_NUM, RTE_FLOW_FIELD_ESP_PROTO, RTE_FLOW_FIELD_RANDOM, RTE_FLOW_FIELD_VXLAN_LAST_RSVD } enum rte_flow_item_compare_op enum rte_flow_action_type { RTE_FLOW_ACTION_TYPE_END, RTE_FLOW_ACTION_TYPE_VOID, RTE_FLOW_ACTION_TYPE_PASSTHRU, RTE_FLOW_ACTION_TYPE_JUMP, RTE_FLOW_ACTION_TYPE_MARK, RTE_FLOW_ACTION_TYPE_FLAG, RTE_FLOW_ACTION_TYPE_QUEUE, RTE_FLOW_ACTION_TYPE_DROP, RTE_FLOW_ACTION_TYPE_COUNT, RTE_FLOW_ACTION_TYPE_RSS, RTE_FLOW_ACTION_TYPE_PF, RTE_FLOW_ACTION_TYPE_VF, RTE_FLOW_ACTION_TYPE_PORT_ID, RTE_FLOW_ACTION_TYPE_METER, RTE_FLOW_ACTION_TYPE_SECURITY, RTE_FLOW_ACTION_TYPE_OF_DEC_NW_TTL, RTE_FLOW_ACTION_TYPE_OF_POP_VLAN, RTE_FLOW_ACTION_TYPE_OF_PUSH_VLAN, RTE_FLOW_ACTION_TYPE_OF_SET_VLAN_VID, RTE_FLOW_ACTION_TYPE_OF_SET_VLAN_PCP, RTE_FLOW_ACTION_TYPE_OF_POP_MPLS, RTE_FLOW_ACTION_TYPE_OF_PUSH_MPLS, RTE_FLOW_ACTION_TYPE_VXLAN_ENCAP, RTE_FLOW_ACTION_TYPE_VXLAN_DECAP, RTE_FLOW_ACTION_TYPE_NVGRE_ENCAP, RTE_FLOW_ACTION_TYPE_NVGRE_DECAP, RTE_FLOW_ACTION_TYPE_RAW_ENCAP, RTE_FLOW_ACTION_TYPE_RAW_DECAP, RTE_FLOW_ACTION_TYPE_SET_IPV4_SRC, RTE_FLOW_ACTION_TYPE_SET_IPV4_DST, RTE_FLOW_ACTION_TYPE_SET_IPV6_SRC, RTE_FLOW_ACTION_TYPE_SET_IPV6_DST, RTE_FLOW_ACTION_TYPE_SET_TP_SRC, RTE_FLOW_ACTION_TYPE_SET_TP_DST, RTE_FLOW_ACTION_TYPE_MAC_SWAP, RTE_FLOW_ACTION_TYPE_DEC_TTL, RTE_FLOW_ACTION_TYPE_SET_TTL, RTE_FLOW_ACTION_TYPE_SET_MAC_SRC, RTE_FLOW_ACTION_TYPE_SET_MAC_DST, RTE_FLOW_ACTION_TYPE_INC_TCP_SEQ, RTE_FLOW_ACTION_TYPE_DEC_TCP_SEQ, RTE_FLOW_ACTION_TYPE_INC_TCP_ACK, RTE_FLOW_ACTION_TYPE_DEC_TCP_ACK, RTE_FLOW_ACTION_TYPE_SET_TAG, RTE_FLOW_ACTION_TYPE_SET_META, RTE_FLOW_ACTION_TYPE_SET_IPV4_DSCP, RTE_FLOW_ACTION_TYPE_SET_IPV6_DSCP, RTE_FLOW_ACTION_TYPE_AGE, RTE_FLOW_ACTION_TYPE_SAMPLE, RTE_FLOW_ACTION_TYPE_SHARED, RTE_FLOW_ACTION_TYPE_MODIFY_FIELD, RTE_FLOW_ACTION_TYPE_INDIRECT, RTE_FLOW_ACTION_TYPE_CONNTRACK, RTE_FLOW_ACTION_TYPE_METER_COLOR, RTE_FLOW_ACTION_TYPE_PORT_REPRESENTOR, RTE_FLOW_ACTION_TYPE_REPRESENTED_PORT, RTE_FLOW_ACTION_TYPE_METER_MARK, RTE_FLOW_ACTION_TYPE_SEND_TO_KERNEL, RTE_FLOW_ACTION_TYPE_QUOTA, RTE_FLOW_ACTION_TYPE_SKIP_CMAN, RTE_FLOW_ACTION_TYPE_IPV6_EXT_PUSH, RTE_FLOW_ACTION_TYPE_IPV6_EXT_REMOVE, RTE_FLOW_ACTION_TYPE_INDIRECT_LIST, RTE_FLOW_ACTION_TYPE_PROG, RTE_FLOW_ACTION_TYPE_NAT64, RTE_FLOW_ACTION_TYPE_JUMP_TO_TABLE_INDEX } enum rte_flow_quota_mode { RTE_FLOW_QUOTA_MODE_PACKET = 1, RTE_FLOW_QUOTA_MODE_L2 = 2, RTE_FLOW_QUOTA_MODE_L3 = 3 } enum rte_flow_update_quota_op { RTE_FLOW_UPDATE_QUOTA_SET, RTE_FLOW_UPDATE_QUOTA_ADD } enum rte_flow_nat64_type { RTE_FLOW_NAT64_6TO4 = 0, RTE_FLOW_NAT64_4TO6 = 1 } enum rte_flow_conntrack_state { RTE_FLOW_CONNTRACK_STATE_SYN_RECV, RTE_FLOW_CONNTRACK_STATE_ESTABLISHED, RTE_FLOW_CONNTRACK_STATE_FIN_WAIT, RTE_FLOW_CONNTRACK_STATE_CLOSE_WAIT, RTE_FLOW_CONNTRACK_STATE_LAST_ACK, RTE_FLOW_CONNTRACK_STATE_TIME_WAIT } enum rte_flow_conntrack_tcp_last_index { RTE_FLOW_CONNTRACK_FLAG_NONE = 0, RTE_FLOW_CONNTRACK_FLAG_SYN = RTE_BIT32(0), RTE_FLOW_CONNTRACK_FLAG_SYNACK = RTE_BIT32(1), RTE_FLOW_CONNTRACK_FLAG_FIN = RTE_BIT32(2), RTE_FLOW_CONNTRACK_FLAG_ACK = <a href="/docs/linux/man/3-rte_bit32/">RTE_BIT32</a>(3), RTE_FLOW_CONNTRACK_FLAG_RST = RTE_BIT32(4) } enum rte_flow_modify_op { RTE_FLOW_MODIFY_SET = 0, RTE_FLOW_MODIFY_ADD, RTE_FLOW_MODIFY_SUB } enum rte_flow_error_type { RTE_FLOW_ERROR_TYPE_NONE, RTE_FLOW_ERROR_TYPE_UNSPECIFIED, RTE_FLOW_ERROR_TYPE_HANDLE, RTE_FLOW_ERROR_TYPE_ATTR_GROUP, RTE_FLOW_ERROR_TYPE_ATTR_PRIORITY, RTE_FLOW_ERROR_TYPE_ATTR_INGRESS, RTE_FLOW_ERROR_TYPE_ATTR_EGRESS, RTE_FLOW_ERROR_TYPE_ATTR_TRANSFER, RTE_FLOW_ERROR_TYPE_ATTR, RTE_FLOW_ERROR_TYPE_ITEM_NUM, RTE_FLOW_ERROR_TYPE_ITEM_SPEC, RTE_FLOW_ERROR_TYPE_ITEM_LAST, RTE_FLOW_ERROR_TYPE_ITEM_MASK, RTE_FLOW_ERROR_TYPE_ITEM, RTE_FLOW_ERROR_TYPE_ACTION_NUM, RTE_FLOW_ERROR_TYPE_ACTION_CONF, RTE_FLOW_ERROR_TYPE_ACTION, RTE_FLOW_ERROR_TYPE_STATE } enum rte_flow_conv_op { RTE_FLOW_CONV_OP_NONE, RTE_FLOW_CONV_OP_ATTR, RTE_FLOW_CONV_OP_ITEM, RTE_FLOW_CONV_OP_ITEM_MASK, RTE_FLOW_CONV_OP_ACTION, RTE_FLOW_CONV_OP_PATTERN, RTE_FLOW_CONV_OP_ACTIONS, RTE_FLOW_CONV_OP_RULE, RTE_FLOW_CONV_OP_ITEM_NAME, RTE_FLOW_CONV_OP_ACTION_NAME, RTE_FLOW_CONV_OP_ITEM_NAME_PTR, RTE_FLOW_CONV_OP_ACTION_NAME_PTR } enum rte_flow_table_insertion_type { RTE_FLOW_TABLE_INSERTION_TYPE_PATTERN, RTE_FLOW_TABLE_INSERTION_TYPE_INDEX, RTE_FLOW_TABLE_INSERTION_TYPE_INDEX_WITH_PATTERN } enum rte_flow_table_hash_func { RTE_FLOW_TABLE_HASH_FUNC_DEFAULT, RTE_FLOW_TABLE_HASH_FUNC_LINEAR, RTE_FLOW_TABLE_HASH_FUNC_CRC32, RTE_FLOW_TABLE_HASH_FUNC_CRC16 } enum rte_flow_op_status { RTE_FLOW_OP_SUCCESS, RTE_FLOW_OP_ERROR } enum rte_flow_query_update_mode { RTE_FLOW_QU_QUERY_FIRST = 1, RTE_FLOW_QU_UPDATE_FIRST } enum rte_flow_encap_hash_field { RTE_FLOW_ENCAP_HASH_FIELD_SRC_PORT, RTE_FLOW_ENCAP_HASH_FIELD_NVGRE_FLOW_ID }</p><h3>Functions</h3><pre><code>__rte_experimental int rte_flow_dev_dump (uint16_t port_id, struct rte_flow *flow, FILE *file, struct rte_flow_error *error)
static __rte_experimental int rte_flow_dynf_metadata_avail (void)
__rte_experimental int rte_flow_dynf_metadata_register (void)
int rte_flow_validate (uint16_t port_id, const struct rte_flow_attr *attr, const struct rte_flow_item pattern[], const struct rte_flow_action actions[], struct rte_flow_error *error)
struct rte_flow * rte_flow_create (uint16_t port_id, const struct rte_flow_attr *attr, const struct rte_flow_item pattern[], const struct rte_flow_action actions[], struct rte_flow_error *error)
int rte_flow_destroy (uint16_t port_id, struct rte_flow *flow, struct rte_flow_error *error)
__rte_experimental int rte_flow_actions_update (uint16_t port_id, struct rte_flow *flow, const struct rte_flow_action actions[], struct rte_flow_error *error)
int rte_flow_flush (uint16_t port_id, struct rte_flow_error *error)
int rte_flow_query (uint16_t port_id, struct rte_flow *flow, const struct rte_flow_action *action, void *data, struct rte_flow_error *error)
int rte_flow_isolate (uint16_t port_id, int set, struct rte_flow_error *error)
int rte_flow_error_set (struct rte_flow_error *error, int code, enum rte_flow_error_type type, const void *cause, const char *message)
__rte_deprecated size_t rte_flow_copy (struct rte_flow_desc *fd, size_t len, const struct rte_flow_attr *attr, const struct rte_flow_item *items, const struct rte_flow_action *actions)
__rte_experimental int rte_flow_conv (enum rte_flow_conv_op op, void *dst, size_t size, const void *src, struct rte_flow_error *error)
__rte_experimental int rte_flow_get_aged_flows (uint16_t port_id, void **contexts, uint32_t nb_contexts, struct rte_flow_error *error)
__rte_experimental int rte_flow_get_q_aged_flows (uint16_t port_id, uint32_t queue_id, void **contexts, uint32_t nb_contexts, struct rte_flow_error *error)
__rte_experimental struct rte_flow_action_handle * rte_flow_action_handle_create (uint16_t port_id, const struct rte_flow_indir_action_conf *conf, const struct rte_flow_action *action, struct rte_flow_error *error)
__rte_experimental int rte_flow_action_handle_destroy (uint16_t port_id, struct rte_flow_action_handle *handle, struct rte_flow_error *error)
__rte_experimental int rte_flow_action_handle_update (uint16_t port_id, struct rte_flow_action_handle *handle, const void *update, struct rte_flow_error *error)
__rte_experimental int rte_flow_action_handle_query (uint16_t port_id, const struct rte_flow_action_handle *handle, void *data, struct rte_flow_error *error)
__rte_experimental int rte_flow_tunnel_decap_set (uint16_t port_id, struct rte_flow_tunnel *tunnel, struct rte_flow_action **actions, uint32_t *num_of_actions, struct rte_flow_error *error)
__rte_experimental int rte_flow_tunnel_match (uint16_t port_id, struct rte_flow_tunnel *tunnel, struct rte_flow_item **items, uint32_t *num_of_items, struct rte_flow_error *error)
__rte_experimental uint64_t rte_flow_restore_info_dynflag (void)
__rte_experimental int rte_flow_get_restore_info (uint16_t port_id, struct rte_mbuf *m, struct rte_flow_restore_info *info, struct rte_flow_error *error)
__rte_experimental int rte_flow_tunnel_action_decap_release (uint16_t port_id, struct rte_flow_action *actions, uint32_t num_of_actions, struct rte_flow_error *error)
__rte_experimental int rte_flow_tunnel_item_release (uint16_t port_id, struct rte_flow_item *items, uint32_t num_of_items, struct rte_flow_error *error)
int rte_flow_pick_transfer_proxy (uint16_t port_id, uint16_t *proxy_port_id, struct rte_flow_error *error)
__rte_experimental struct rte_flow_item_flex_handle * rte_flow_flex_item_create (uint16_t port_id, const struct rte_flow_item_flex_conf *conf, struct rte_flow_error *error)
__rte_experimental int rte_flow_flex_item_release (uint16_t port_id, const struct rte_flow_item_flex_handle *handle, struct rte_flow_error *error)
__rte_experimental int rte_flow_info_get (uint16_t port_id, struct rte_flow_port_info *port_info, struct rte_flow_queue_info *queue_info, struct rte_flow_error *error)
__rte_experimental int rte_flow_configure (uint16_t port_id, const struct rte_flow_port_attr *port_attr, uint16_t nb_queue, const struct rte_flow_queue_attr *queue_attr[], struct rte_flow_error *error)
__rte_experimental struct rte_flow_pattern_template * rte_flow_pattern_template_create (uint16_t port_id, const struct rte_flow_pattern_template_attr *template_attr, const struct rte_flow_item pattern[], struct rte_flow_error *error)
__rte_experimental int rte_flow_pattern_template_destroy (uint16_t port_id, struct rte_flow_pattern_template *pattern_template, struct rte_flow_error *error)
__rte_experimental struct rte_flow_actions_template * rte_flow_actions_template_create (uint16_t port_id, const struct rte_flow_actions_template_attr *template_attr, const struct rte_flow_action actions[], const struct rte_flow_action masks[], struct rte_flow_error *error)
__rte_experimental int rte_flow_actions_template_destroy (uint16_t port_id, struct rte_flow_actions_template *actions_template, struct rte_flow_error *error)
__rte_experimental bool rte_flow_template_table_resizable (__rte_unused uint16_t port_id, const struct rte_flow_template_table_attr *tbl_attr)
__rte_experimental struct rte_flow_template_table * rte_flow_template_table_create (uint16_t port_id, const struct rte_flow_template_table_attr *table_attr, struct rte_flow_pattern_template *pattern_templates[], uint8_t nb_pattern_templates, struct rte_flow_actions_template *actions_templates[], uint8_t nb_actions_templates, struct rte_flow_error *error)
__rte_experimental int rte_flow_template_table_destroy (uint16_t port_id, struct rte_flow_template_table *template_table, struct rte_flow_error *error)
__rte_experimental int rte_flow_group_set_miss_actions (uint16_t port_id, uint32_t group_id, const struct rte_flow_group_attr *attr, const struct rte_flow_action actions[], struct rte_flow_error *error)
__rte_experimental struct rte_flow * rte_flow_async_create (uint16_t port_id, uint32_t queue_id, const struct rte_flow_op_attr *op_attr, struct rte_flow_template_table *template_table, const struct rte_flow_item pattern[], uint8_t pattern_template_index, const struct rte_flow_action actions[], uint8_t actions_template_index, void *user_data, struct rte_flow_error *error)
__rte_experimental struct rte_flow * rte_flow_async_create_by_index (uint16_t port_id, uint32_t queue_id, const struct rte_flow_op_attr *op_attr, struct rte_flow_template_table *template_table, uint32_t rule_index, const struct rte_flow_action actions[], uint8_t actions_template_index, void *user_data, struct rte_flow_error *error)
__rte_experimental struct rte_flow * rte_flow_async_create_by_index_with_pattern (uint16_t port_id, uint32_t queue_id, const struct rte_flow_op_attr *op_attr, struct rte_flow_template_table *template_table, uint32_t rule_index, const struct rte_flow_item pattern[], uint8_t pattern_template_index, const struct rte_flow_action actions[], uint8_t actions_template_index, void *user_data, struct rte_flow_error *error)
__rte_experimental int rte_flow_async_destroy (uint16_t port_id, uint32_t queue_id, const struct rte_flow_op_attr *op_attr, struct rte_flow *flow, void *user_data, struct rte_flow_error *error)
__rte_experimental int rte_flow_async_actions_update (uint16_t port_id, uint32_t queue_id, const struct rte_flow_op_attr *op_attr, struct rte_flow *flow, const struct rte_flow_action actions[], uint8_t actions_template_index, void *user_data, struct rte_flow_error *error)
__rte_experimental int rte_flow_push (uint16_t port_id, uint32_t queue_id, struct rte_flow_error *error)
__rte_experimental int rte_flow_pull (uint16_t port_id, uint32_t queue_id, struct rte_flow_op_result res[], uint16_t n_res, struct rte_flow_error *error)
__rte_experimental struct rte_flow_action_handle * rte_flow_async_action_handle_create (uint16_t port_id, uint32_t queue_id, const struct rte_flow_op_attr *op_attr, const struct rte_flow_indir_action_conf *indir_action_conf, const struct rte_flow_action *action, void *user_data, struct rte_flow_error *error)
__rte_experimental int rte_flow_async_action_handle_destroy (uint16_t port_id, uint32_t queue_id, const struct rte_flow_op_attr *op_attr, struct rte_flow_action_handle *action_handle, void *user_data, struct rte_flow_error *error)
__rte_experimental int rte_flow_async_action_handle_update (uint16_t port_id, uint32_t queue_id, const struct rte_flow_op_attr *op_attr, struct rte_flow_action_handle *action_handle, const void *update, void *user_data, struct rte_flow_error *error)
__rte_experimental int rte_flow_async_action_handle_query (uint16_t port_id, uint32_t queue_id, const struct rte_flow_op_attr *op_attr, const struct rte_flow_action_handle *action_handle, void *data, void *user_data, struct rte_flow_error *error)
__rte_experimental int rte_flow_action_handle_query_update (uint16_t port_id, struct rte_flow_action_handle *handle, const void *update, void *query, enum rte_flow_query_update_mode mode, struct rte_flow_error *error)
__rte_experimental int rte_flow_async_action_handle_query_update (uint16_t port_id, uint32_t queue_id, const struct rte_flow_op_attr *attr, struct rte_flow_action_handle *handle, const void *update, void *query, enum rte_flow_query_update_mode mode, void *user_data, struct rte_flow_error *error)
__rte_experimental struct rte_flow_action_list_handle * rte_flow_action_list_handle_create (uint16_t port_id, const struct rte_flow_indir_action_conf *conf, const struct rte_flow_action *actions, struct rte_flow_error *error)
__rte_experimental struct rte_flow_action_list_handle * rte_flow_async_action_list_handle_create (uint16_t port_id, uint32_t queue_id, const struct rte_flow_op_attr *attr, const struct rte_flow_indir_action_conf *conf, const struct rte_flow_action *actions, void *user_data, struct rte_flow_error *error)
__rte_experimental int rte_flow_action_list_handle_destroy (uint16_t port_id, struct rte_flow_action_list_handle *handle, struct rte_flow_error *error)
__rte_experimental int rte_flow_async_action_list_handle_destroy (uint16_t port_id, uint32_t queue_id, const struct rte_flow_op_attr *op_attr, struct rte_flow_action_list_handle *handle, void *user_data, struct rte_flow_error *error)
__rte_experimental int rte_flow_action_list_handle_query_update (uint16_t port_id, const struct rte_flow_action_list_handle *handle, const void **update, void **query, enum rte_flow_query_update_mode mode, struct rte_flow_error *error)
__rte_experimental int rte_flow_async_action_list_handle_query_update (uint16_t port_id, uint32_t queue_id, const struct rte_flow_op_attr *attr, const struct rte_flow_action_list_handle *handle, const void **update, void **query, enum rte_flow_query_update_mode mode, void *user_data, struct rte_flow_error *error)
__rte_experimental int rte_flow_calc_table_hash (uint16_t port_id, const struct rte_flow_template_table *table, const struct rte_flow_item pattern[], uint8_t pattern_template_index, uint32_t *hash, struct rte_flow_error *error)
__rte_experimental int rte_flow_calc_encap_hash (uint16_t port_id, const struct rte_flow_item pattern[], enum rte_flow_encap_hash_field dest_field, uint8_t hash_len, uint8_t *hash, struct rte_flow_error *error)
__rte_experimental int rte_flow_template_table_resize (uint16_t port_id, struct rte_flow_template_table *table, uint32_t nb_rules, struct rte_flow_error *error)
__rte_experimental int rte_flow_async_update_resized (uint16_t port_id, uint32_t queue, const struct rte_flow_op_attr *attr, struct rte_flow *rule, void *user_data, struct rte_flow_error *error)
__rte_experimental int rte_flow_template_table_resize_complete (uint16_t port_id, struct rte_flow_template_table *table, struct rte_flow_error *error)</code></pre><h3>Variables</h3><p>static const struct rte_flow_item_quota rte_flow_item_quota_mask static const struct rte_flow_item_higig2_hdr rte_flow_item_higig2_hdr_mask static const struct rte_flow_item_any rte_flow_item_any_mask static const struct rte_flow_item_port_id rte_flow_item_port_id_mask static const struct rte_flow_item_raw rte_flow_item_raw_mask static const struct rte_flow_item_eth rte_flow_item_eth_mask static const struct rte_flow_item_vlan rte_flow_item_vlan_mask static const struct rte_flow_item_ipv4 rte_flow_item_ipv4_mask static const struct rte_flow_item_ipv6 rte_flow_item_ipv6_mask static const struct rte_flow_item_icmp rte_flow_item_icmp_mask static const struct rte_flow_item_udp rte_flow_item_udp_mask static const struct rte_flow_item_tcp rte_flow_item_tcp_mask static const struct rte_flow_item_sctp rte_flow_item_sctp_mask static const struct rte_flow_item_vxlan rte_flow_item_vxlan_mask static const struct rte_flow_item_e_tag rte_flow_item_e_tag_mask static const struct rte_flow_item_nvgre rte_flow_item_nvgre_mask static const struct rte_flow_item_mpls rte_flow_item_mpls_mask static const struct rte_flow_item_gre rte_flow_item_gre_mask static const struct rte_flow_item_fuzzy rte_flow_item_fuzzy_mask static const struct rte_flow_item_gtp rte_flow_item_gtp_mask static const struct rte_flow_item_esp rte_flow_item_esp_mask static const struct rte_flow_item_geneve rte_flow_item_geneve_mask static const struct rte_flow_item_vxlan_gpe rte_flow_item_vxlan_gpe_mask static const struct rte_flow_item_arp_eth_ipv4 rte_flow_item_arp_eth_ipv4_mask static const struct rte_flow_item_ipv6_ext rte_flow_item_ipv6_ext_mask static const struct rte_flow_item_icmp6 rte_flow_item_icmp6_mask static const struct rte_flow_item_icmp6_nd_ns rte_flow_item_icmp6_nd_ns_mask static const struct rte_flow_item_icmp6_nd_na rte_flow_item_icmp6_nd_na_mask static const struct rte_flow_item_icmp6_nd_opt rte_flow_item_icmp6_nd_opt_mask static const struct rte_flow_item_icmp6_nd_opt_sla_eth rte_flow_item_icmp6_nd_opt_sla_eth_mask static const struct rte_flow_item_icmp6_nd_opt_tla_eth rte_flow_item_icmp6_nd_opt_tla_eth_mask static const struct rte_flow_item_meta rte_flow_item_meta_mask static const struct rte_flow_item_gtp_psc rte_flow_item_gtp_psc_mask static const struct rte_flow_item_pppoe_proto_id rte_flow_item_pppoe_proto_id_mask static const struct rte_flow_item_tag rte_flow_item_tag_mask static const struct rte_flow_item_l2tpv3oip rte_flow_item_l2tpv3oip_mask static const struct rte_flow_item_mark rte_flow_item_mark_mask static const struct rte_flow_item_nsh rte_flow_item_nsh_mask static const struct rte_flow_item_igmp rte_flow_item_igmp_mask static const struct rte_flow_item_ah rte_flow_item_ah_mask static const struct rte_flow_item_pfcp rte_flow_item_pfcp_mask static const struct rte_flow_item_ecpri rte_flow_item_ecpri_mask static const struct rte_flow_item_geneve_opt rte_flow_item_geneve_opt_mask static const struct rte_flow_item_conntrack rte_flow_item_conntrack_mask static const struct rte_flow_item_ethdev rte_flow_item_ethdev_mask static const struct rte_flow_item_l2tpv2 rte_flow_item_l2tpv2_mask static const struct rte_flow_item_ppp rte_flow_item_ppp_mask static const struct rte_flow_item_ib_bth rte_flow_item_ib_bth_mask static const struct rte_flow_item_random rte_flow_item_random_mask static const struct rte_flow_item_meter_color rte_flow_item_meter_color_mask static const struct rte_flow_item_aggr_affinity rte_flow_item_aggr_affinity_mask static const struct rte_flow_item_tx_queue rte_flow_item_tx_queue_mask static const struct rte_flow_item_ptype rte_flow_item_ptype_mask</p><h2>Detailed Description</h2>
<p>RTE generic flow API</p>

<p>This interface provides the ability to program packet matching and associated actions in hardware through flow rules.</p>
<p>Definition in file <b>rte_flow.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_FLOW_CONNTRACK_PKT_STATE_VALID <b>RTE_BIT32</b>(0)</h3>
<p>The packet is valid after conntrack checking.</p>
<p>Definition at line <b>1947</b> of file <b>rte_flow.h</b>.</p> <h3>#define RTE_FLOW_CONNTRACK_PKT_STATE_CHANGED <b>RTE_BIT32</b>(1)</h3>
<p>The state of the connection is changed.</p>
<p>Definition at line <b>1951</b> of file <b>rte_flow.h</b>.</p> <h3>#define RTE_FLOW_CONNTRACK_PKT_STATE_INVALID <b>RTE_BIT32</b>(2)</h3>
<p>Error is detected on this packet for this connection and an invalid state is set.</p>
<p>Definition at line <b>1956</b> of file <b>rte_flow.h</b>.</p> <h3>#define RTE_FLOW_CONNTRACK_PKT_STATE_DISABLED <b><a href="/docs/linux/man/3-rte_bit32/">RTE_BIT32</a></b>(3)</h3>
<p>The HW connection tracking module is disabled. It can be due to application command or an invalid state.</p>
<p>Definition at line <b>1961</b> of file <b>rte_flow.h</b>.</p> <h3>#define RTE_FLOW_CONNTRACK_PKT_STATE_BAD <b>RTE_BIT32</b>(4)</h3>
<p>The packet contains some bad field(s) and cannot continue with the conntrack module checking.</p>
<p>Definition at line <b>1966</b> of file <b>rte_flow.h</b>.</p> <h3>#define RTE_FLOW_RESTORE_INFO_TUNNEL <b>RTE_BIT64</b>(0)</h3>
<p>Indicate that the packet has a tunnel.</p>
<p>Definition at line <b>5233</b> of file <b>rte_flow.h</b>.</p> <h3>#define RTE_FLOW_RESTORE_INFO_ENCAPSULATED <b>RTE_BIT64</b>(1)</h3>
<p>Indicate that the packet has a non decapsulated tunnel header.</p>
<p>Definition at line <b>5238</b> of file <b>rte_flow.h</b>.</p> <h3>#define RTE_FLOW_RESTORE_INFO_GROUP_ID <b>RTE_BIT64</b>(2)</h3>
<p>Indicate that the packet has a group_id.</p>
<p>Definition at line <b>5243</b> of file <b>rte_flow.h</b>.</p> <h3>#define RTE_FLOW_PORT_FLAG_STRICT_QUEUE <b>RTE_BIT32</b>(0)</h3>
<p>Indicate all operations for a given flow rule will <i>strictly</i> happen on the same queue (create/destroy/query/update).</p>
<p>Definition at line <b>5488</b> of file <b>rte_flow.h</b>.</p> <h3>#define RTE_FLOW_PORT_FLAG_SHARE_INDIRECT <b>RTE_BIT32</b>(1)</h3>
<p>Indicate all steering objects should be created on contexts of the host port, providing indirect object sharing between ports.</p>
<p>Definition at line <b>5495</b> of file <b>rte_flow.h</b>.</p> <h3>#define RTE_FLOW_TABLE_SPECIALIZE_TRANSFER_WIRE_ORIG <b>RTE_BIT32</b>(0)</h3>
<p>Specialize table for transfer flows which come only from wire. It allows PMD not to allocate resources for non-wire originated traffic. This bit is not a matching criteria, just an optimization hint. Flow rules which match non-wire originated traffic will be missed if the hint is supported.</p>
<p>Definition at line <b>5886</b> of file <b>rte_flow.h</b>.</p> <h3>#define RTE_FLOW_TABLE_SPECIALIZE_TRANSFER_VPORT_ORIG <b>RTE_BIT32</b>(1)</h3>
<p>Specialize table for transfer flows which come only from vport (e.g. VF, SF). It allows PMD not to allocate resources for non-vport originated traffic. This bit is not a matching criteria, just an optimization hint. Flow rules which match non-vport originated traffic will be missed if the hint is supported.</p>
<p>Definition at line <b>5894</b> of file <b>rte_flow.h</b>.</p> <h3>#define RTE_FLOW_TABLE_SPECIALIZE_RESIZABLE <b>RTE_BIT32</b>(2)</h3>
<p>Specialize table for resize.</p>
<p>Definition at line <b>5898</b> of file <b>rte_flow.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_flow_item_type</b></h3>
<p>Matching pattern item types.</p>

<p>Pattern items fall in two categories:</p>

<ul> <li>Matching protocol headers and packet data, usually associated with a specification structure. These must be stacked in the same order as the protocol layers to match inside packets, starting from the lowest.</li> <li>Matching meta-data or affecting pattern processing, often without a specification structure. Since they do not match packet contents, their position in the list is usually not relevant.</li>
</ul>
<p>See the description of individual types for more information. Those marked with [META] fall into the second category.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_END </i></b></dt> 
<dd>[META]  </dd>
</dl>
<p>End marker for item lists. Prevents further processing of items, thereby ending the pattern.</p>

<p>No associated specification structure.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_VOID </i></b></dt> 
<dd>[META]  </dd>
</dl>
<p>Used as a placeholder for convenience. It is ignored and simply discarded by PMDs.</p>

<p>No associated specification structure.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_INVERT </i></b></dt> 
<dd>[META]  </dd>
</dl>
<p>Inverted matching, i.e. process packets that do not match the pattern.</p>

<p>No associated specification structure.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ANY </i></b></dt> 
<dd>Matches any protocol in place of the current layer, a single ANY may also stand for several protocol layers.  </dd>
</dl>
<p>See struct <b>rte_flow_item_any</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_PORT_ID </i></b></dt> 

</dl>
<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>RTE_FLOW_ITEM_TYPE_PORT_REPRESENTOR</b></p>
<p><b>RTE_FLOW_ITEM_TYPE_REPRESENTED_PORT</b></p> <p>[META]</p>

<p>Matches traffic originating from (ingress) or going to (egress) a given DPDK port ID.</p>

<p>See struct <b>rte_flow_item_port_id</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_RAW </i></b></dt> 
<dd>Matches a byte string of a given length at a given offset.  </dd>
</dl>
<p>See struct <b>rte_flow_item_raw</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ETH </i></b></dt> 
<dd>Matches an Ethernet header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_eth</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_VLAN </i></b></dt> 
<dd>Matches an 802.1Q/ad VLAN tag.  </dd>
</dl>
<p>See struct <b>rte_flow_item_vlan</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_IPV4 </i></b></dt> 
<dd>Matches an IPv4 header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_ipv4</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_IPV6 </i></b></dt> 
<dd>Matches an IPv6 header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_ipv6</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ICMP </i></b></dt> 
<dd>Matches an ICMP header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_icmp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_UDP </i></b></dt> 
<dd>Matches a UDP header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_udp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_TCP </i></b></dt> 
<dd>Matches a TCP header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_tcp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_SCTP </i></b></dt> 
<dd>Matches a SCTP header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_sctp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_VXLAN </i></b></dt> 
<dd>Matches a VXLAN header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_vxlan</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_E_TAG </i></b></dt> 
<dd>Matches a E_TAG header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_e_tag</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_NVGRE </i></b></dt> 
<dd>Matches a NVGRE header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_nvgre</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_MPLS </i></b></dt> 
<dd>Matches a MPLS header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_mpls</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_GRE </i></b></dt> 
<dd>Matches a GRE header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_gre</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_FUZZY </i></b></dt> 
<dd>[META]  </dd>
</dl>
<p>Fuzzy pattern match, expect faster than default.</p>

<p>This is for device that support fuzzy matching option. Usually a fuzzy matching is fast but the cost is accuracy.</p>

<p>See struct <b>rte_flow_item_fuzzy</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_GTP </i></b></dt> 
<dd>Matches a GTP header.  </dd>
</dl>
<p>Configure flow for GTP packets.</p>

<p>See struct <b>rte_flow_item_gtp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_GTPC </i></b></dt> 
<dd>Matches a GTP header.  </dd>
</dl>
<p>Configure flow for GTP-C packets.</p>

<p>See struct <b>rte_flow_item_gtp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_GTPU </i></b></dt> 
<dd>Matches a GTP header.  </dd>
</dl>
<p>Configure flow for GTP-U packets.</p>

<p>See struct <b>rte_flow_item_gtp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ESP </i></b></dt> 
<dd>Matches a ESP header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_esp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_GENEVE </i></b></dt> 
<dd>Matches a GENEVE header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_geneve</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_VXLAN_GPE </i></b></dt> 

</dl>
<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>RTE_FLOW_ITEM_TYPE_VXLAN</b></p>
<p>Matches a VXLAN-GPE header.</p>

<p>See struct <b>rte_flow_item_vxlan_gpe</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ARP_ETH_IPV4 </i></b></dt> 
<dd>Matches an ARP header for Ethernet/IPv4.  </dd>
</dl>
<p>See struct <b>rte_flow_item_arp_eth_ipv4</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_IPV6_EXT </i></b></dt> 
<dd>Matches the presence of any IPv6 extension header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_ipv6_ext</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ICMP6 </i></b></dt> 
<dd>Matches any ICMPv6 header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_icmp6</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ICMP6_ND_NS </i></b></dt> 
<dd>Matches an ICMPv6 neighbor discovery solicitation.  </dd>
</dl>
<p>See struct <b>rte_flow_item_icmp6_nd_ns</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ICMP6_ND_NA </i></b></dt> 
<dd>Matches an ICMPv6 neighbor discovery advertisement.  </dd>
</dl>
<p>See struct <b>rte_flow_item_icmp6_nd_na</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT </i></b></dt> 
<dd>Matches the presence of any ICMPv6 neighbor discovery option.  </dd>
</dl>
<p>See struct <b>rte_flow_item_icmp6_nd_opt</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT_SLA_ETH </i></b></dt> 
<dd>Matches an ICMPv6 neighbor discovery source Ethernet link-layer address option.  </dd>
</dl>
<p>See struct <b>rte_flow_item_icmp6_nd_opt_sla_eth</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT_TLA_ETH </i></b></dt> 
<dd>Matches an ICMPv6 neighbor discovery target Ethernet link-layer address option.  </dd>
</dl>
<p>See struct <b>rte_flow_item_icmp6_nd_opt_tla_eth</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_MARK </i></b></dt> 
<dd>Matches specified mark field.  </dd>
</dl>
<p>See struct <b>rte_flow_item_mark</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_META </i></b></dt> 
<dd>[META]  </dd>
</dl>
<p>Matches a metadata value.</p>

<p>See struct <b>rte_flow_item_meta</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_GRE_KEY </i></b></dt> 
<dd>Matches a GRE optional key field.  </dd>
</dl>
<p>The value should a big-endian 32bit integer.</p>

<p>When this item present the K bit is implicitly matched as &quot;1&quot; in the default mask.</p>

<p>spec/mask type:</p>

<pre>rte_be32_t * 
</pre>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_GTP_PSC </i></b></dt> 
<dd>Matches a GTP extension header: PDU session container.  </dd>
</dl>
<p>Configure flow for GTP packets with extension header type 0x85.</p>

<p>See struct <b>rte_flow_item_gtp_psc</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_PPPOES </i></b></dt> 
<dd>Matches a PPPoE header.  </dd>
</dl>
<p>Configure flow for PPPoE session packets.</p>

<p>See struct <b>rte_flow_item_pppoe</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_PPPOED </i></b></dt> 
<dd>Matches a PPPoE header.  </dd>
</dl>
<p>Configure flow for PPPoE discovery packets.</p>

<p>See struct <b>rte_flow_item_pppoe</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_PPPOE_PROTO_ID </i></b></dt> 
<dd>Matches a PPPoE optional proto_id field.  </dd>
</dl>
<p>It only applies to PPPoE session packets.</p>

<p>See struct <b>rte_flow_item_pppoe_proto_id</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_NSH </i></b></dt> 
<dd>Matches Network service header (NSH). See struct <b>rte_flow_item_nsh</b>.</dd> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_IGMP </i></b></dt> 
<dd>Matches Internet Group Management Protocol (IGMP). See struct <b>rte_flow_item_igmp</b>.</dd> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_AH </i></b></dt> 
<dd>Matches IP Authentication Header (AH). See struct <b>rte_flow_item_ah</b>.</dd> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_HIGIG2 </i></b></dt> 
<dd>Matches a HIGIG header. see struct <b>rte_flow_item_higig2_hdr</b>.</dd> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_TAG </i></b></dt> 
<dd>[META]  </dd>
</dl>
<p>Matches a tag value.</p>

<p>See struct <b>rte_flow_item_tag</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_L2TPV3OIP </i></b></dt> 
<dd>Matches a L2TPv3 over IP header.  </dd>
</dl>
<p>Configure flow for L2TPv3 over IP packets.</p>

<p>See struct <b>rte_flow_item_l2tpv3oip</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_PFCP </i></b></dt> 
<dd>Matches PFCP Header. See struct <b>rte_flow_item_pfcp</b>.</dd> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ECPRI </i></b></dt> 
<dd>Matches eCPRI Header.  </dd>
</dl>
<p>Configure flow for eCPRI over ETH or UDP packets.</p>

<p>See struct <b>rte_flow_item_ecpri</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_IPV6_FRAG_EXT </i></b></dt> 
<dd>Matches the presence of IPv6 fragment extension header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_ipv6_frag_ext</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_GENEVE_OPT </i></b></dt> 
<dd>Matches Geneve Variable Length Option  </dd>
</dl>
<p>See struct <b>rte_flow_item_geneve_opt</b></p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_INTEGRITY </i></b></dt> 
<dd>[META]  </dd>
</dl>
<p>Matches on packet integrity. For some devices application needs to enable integration checks in HW before using this item.</p>

<p><b>See also</b></p>
<p>struct <b>rte_flow_item_integrity</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_CONNTRACK </i></b></dt> 
<dd>[META]  </dd>
</dl>
<p>Matches conntrack state.</p>

<p><b>See also</b></p>
<p>struct <b>rte_flow_item_conntrack</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_PORT_REPRESENTOR </i></b></dt> 
<dd>[META]  </dd>
</dl>
<p>Matches traffic entering the embedded switch from the given ethdev.</p>

<p><b>See also</b></p>
<p>struct <b>rte_flow_item_ethdev</b></p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_REPRESENTED_PORT </i></b></dt> 
<dd>[META]  </dd>
</dl>
<p>Matches traffic entering the embedded switch from the entity represented by the given ethdev.</p>

<p><b>See also</b></p>
<p>struct <b>rte_flow_item_ethdev</b></p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_FLEX </i></b></dt> 
<dd>Matches a configured set of fields at runtime calculated offsets over the generic network header with variable length and flexible pattern  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_item_flex</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_L2TPV2 </i></b></dt> 
<dd>Matches L2TPv2 Header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_l2tpv2</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_PPP </i></b></dt> 
<dd>Matches PPP Header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_ppp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_GRE_OPTION </i></b></dt> 
<dd>Matches GRE optional fields.  </dd>
</dl>
<p>See struct <b>rte_flow_item_gre_opt</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_MACSEC </i></b></dt> 
<dd>Matches MACsec Ethernet Header.  </dd>
</dl>
<p>See struct <b>rte_flow_item_macsec</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_METER_COLOR </i></b></dt> 
<dd>Matches Meter Color Marker.  </dd>
</dl>
<p>See struct <b>rte_flow_item_meter_color</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_IPV6_ROUTING_EXT </i></b></dt> 
<dd>Matches the presence of IPv6 routing extension header.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_item_ipv6_routing_ext</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ICMP6_ECHO_REQUEST </i></b></dt> 
<dd>Matches an ICMPv6 echo request.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_item_icmp6_echo</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_ICMP6_ECHO_REPLY </i></b></dt> 
<dd>Matches an ICMPv6 echo reply.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_item_icmp6_echo</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_QUOTA </i></b></dt> 
<dd>Match Quota state  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_item_quota</b></p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_AGGR_AFFINITY </i></b></dt> 
<dd>Matches on the aggregated port of the received packet. Used in case multiple ports are aggregated to the a DPDK port. First port is number 1.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_item_aggr_affinity</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_TX_QUEUE </i></b></dt> 
<dd>Match Tx queue number. This is valid only for egress rules.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_item_tx_queue</b></p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_IB_BTH </i></b></dt> 
<dd>Matches an InfiniBand base transport header in RoCE packet.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_item_ib_bth</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_PTYPE </i></b></dt> 
<dd>Matches the packet type as defined in rte_mbuf_ptype.  </dd>
</dl>
<p>See struct <b>rte_flow_item_ptype</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_RANDOM </i></b></dt> 
<dd>[META]  </dd>
</dl>
<p>Matches a random value.</p>

<p>This value is not based on the packet data/headers. The application shouldn't assume that this value is kept during the lifetime of the packet.</p>

<p><b>See also</b></p>
<p>struct <b>rte_flow_item_random</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ITEM_TYPE_COMPARE </i></b></dt> 
<dd>Match packet with various comparison types.  </dd>
</dl>
<p>See struct <b>rte_flow_item_compare</b>.</p>
<p>Definition at line <b>153</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_quota_state</b></h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>QUOTA state.</p>

<p><b>See also</b></p>
<p>struct <b>rte_flow_item_quota</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_QUOTA_STATE_PASS </i></b></dt> 
<dd>PASS quota state</dd> 
<dt><b><i>RTE_FLOW_QUOTA_STATE_BLOCK </i></b></dt> 
<dd>BLOCK quota state</dd>
</dl>
<p>Definition at line <b>737</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_item_flex_field_mode</b></h3>
<p>Field bit offset calculation mode.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>FIELD_MODE_DUMMY </i></b></dt> 
<dd>Dummy field, used for byte boundary alignment in pattern. Pattern mask and data are ignored in the match. All configuration parameters besides field size are ignored.</dd> 
<dt><b><i>FIELD_MODE_FIXED </i></b></dt> 
<dd>Fixed offset field. The bit offset from header beginning is permanent and defined by field_base parameter.</dd> 
<dt><b><i>FIELD_MODE_OFFSET </i></b></dt> 
<dd>The field bit offset is extracted from other header field (indirect offset field). The resulting field offset to match is calculated as:  </dd>
</dl>
<p>field_base + (*offset_base &amp; offset_mask) &lt;&lt; offset_shift</p>
<dl> 
<dt><b><i>FIELD_MODE_BITMASK </i></b></dt> 
<dd>The field bit offset is extracted from other header field (indirect offset field), the latter is considered as bitmask containing some number of one bits, the resulting field offset to match is calculated as:  </dd>
</dl>
<p>field_base + bitcount(*offset_base &amp; offset_mask) &lt;&lt; offset_shift</p>
<p>Definition at line <b>2158</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_item_flex_tunnel_mode</b></h3>
<p>Flex item field tunnel mode</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>FLEX_TUNNEL_MODE_SINGLE </i></b></dt> 
<dd>The protocol header can be present in the packet only once. No multiple flex item flow inclusions (for inner/outer) are allowed. No any relations with tunnel protocols are imposed. The drivers can optimize hardware resource usage to handle match on single flex item of specific type.</dd> 
<dt><b><i>FLEX_TUNNEL_MODE_OUTER </i></b></dt> 
<dd>Flex item presents outer header only.</dd> 
<dt><b><i>FLEX_TUNNEL_MODE_INNER </i></b></dt> 
<dd>Flex item presents inner header only.</dd> 
<dt><b><i>FLEX_TUNNEL_MODE_MULTI </i></b></dt> 
<dd>Flex item presents either inner or outer header. The driver handles as many multiple inners as hardware supports.</dd> 
<dt><b><i>FLEX_TUNNEL_MODE_TUNNEL </i></b></dt> 
<dd>Flex item presents tunnel protocol header.</dd>
</dl>
<p>Definition at line <b>2191</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_field_id</b></h3>
<p>Packet header field IDs, used by RTE_FLOW_ACTION_TYPE_MODIFY_FIELD and RTE_FLOW_ITEM_TYPE_COMPARE.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_FIELD_START </i></b></dt> 
<dd>Start of a packet.</dd> 
<dt><b><i>RTE_FLOW_FIELD_MAC_DST </i></b></dt> 
<dd>Destination MAC Address.</dd> 
<dt><b><i>RTE_FLOW_FIELD_MAC_SRC </i></b></dt> 
<dd>Source MAC Address.</dd> 
<dt><b><i>RTE_FLOW_FIELD_VLAN_TYPE </i></b></dt> 
<dd>VLAN Tag Identifier.</dd> 
<dt><b><i>RTE_FLOW_FIELD_VLAN_ID </i></b></dt> 
<dd>VLAN Identifier.</dd> 
<dt><b><i>RTE_FLOW_FIELD_MAC_TYPE </i></b></dt> 
<dd>EtherType.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV4_DSCP </i></b></dt> 
<dd>IPv4 DSCP.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV4_TTL </i></b></dt> 
<dd>IPv4 Time To Live.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV4_SRC </i></b></dt> 
<dd>IPv4 Source Address.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV4_DST </i></b></dt> 
<dd>IPv4 Destination Address.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV6_DSCP </i></b></dt> 
<dd>IPv6 DSCP.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV6_HOPLIMIT </i></b></dt> 
<dd>IPv6 Hop Limit.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV6_SRC </i></b></dt> 
<dd>IPv6 Source Address.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV6_DST </i></b></dt> 
<dd>IPv6 Destination Address.</dd> 
<dt><b><i>RTE_FLOW_FIELD_TCP_PORT_SRC </i></b></dt> 
<dd>TCP Source Port Number.</dd> 
<dt><b><i>RTE_FLOW_FIELD_TCP_PORT_DST </i></b></dt> 
<dd>TCP Destination Port Number.</dd> 
<dt><b><i>RTE_FLOW_FIELD_TCP_SEQ_NUM </i></b></dt> 
<dd>TCP Sequence Number.</dd> 
<dt><b><i>RTE_FLOW_FIELD_TCP_ACK_NUM </i></b></dt> 
<dd>TCP Acknowledgment Number.</dd> 
<dt><b><i>RTE_FLOW_FIELD_TCP_FLAGS </i></b></dt> 
<dd>TCP Flags.</dd> 
<dt><b><i>RTE_FLOW_FIELD_UDP_PORT_SRC </i></b></dt> 
<dd>UDP Source Port Number.</dd> 
<dt><b><i>RTE_FLOW_FIELD_UDP_PORT_DST </i></b></dt> 
<dd>UDP Destination Port Number.</dd> 
<dt><b><i>RTE_FLOW_FIELD_VXLAN_VNI </i></b></dt> 
<dd>VXLAN Network Identifier.</dd> 
<dt><b><i>RTE_FLOW_FIELD_GENEVE_VNI </i></b></dt> 
<dd>GENEVE Network Identifier.</dd> 
<dt><b><i>RTE_FLOW_FIELD_GTP_TEID </i></b></dt> 
<dd>GTP Tunnel Endpoint Identifier.</dd> 
<dt><b><i>RTE_FLOW_FIELD_TAG </i></b></dt> 
<dd>Tag value.</dd> 
<dt><b><i>RTE_FLOW_FIELD_MARK </i></b></dt> 
<dd>Mark value.</dd> 
<dt><b><i>RTE_FLOW_FIELD_META </i></b></dt> 
<dd>Metadata value.</dd> 
<dt><b><i>RTE_FLOW_FIELD_POINTER </i></b></dt> 
<dd>Memory pointer.</dd> 
<dt><b><i>RTE_FLOW_FIELD_VALUE </i></b></dt> 
<dd>Immediate value.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV4_ECN </i></b></dt> 
<dd>IPv4 ECN.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV6_ECN </i></b></dt> 
<dd>IPv6 ECN.</dd> 
<dt><b><i>RTE_FLOW_FIELD_GTP_PSC_QFI </i></b></dt> 
<dd>GTP QFI.</dd> 
<dt><b><i>RTE_FLOW_FIELD_METER_COLOR </i></b></dt> 
<dd>Meter color marker.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV6_PROTO </i></b></dt> 
<dd>IPv6 next header.</dd> 
<dt><b><i>RTE_FLOW_FIELD_FLEX_ITEM </i></b></dt> 
<dd>Flex item.</dd> 
<dt><b><i>RTE_FLOW_FIELD_HASH_RESULT </i></b></dt> 
<dd>Hash result.</dd> 
<dt><b><i>RTE_FLOW_FIELD_GENEVE_OPT_TYPE </i></b></dt> 
<dd>GENEVE option type.</dd> 
<dt><b><i>RTE_FLOW_FIELD_GENEVE_OPT_CLASS </i></b></dt> 
<dd>GENEVE option class.</dd> 
<dt><b><i>RTE_FLOW_FIELD_GENEVE_OPT_DATA </i></b></dt> 
<dd>GENEVE option data.</dd> 
<dt><b><i>RTE_FLOW_FIELD_MPLS </i></b></dt> 
<dd>MPLS header.</dd> 
<dt><b><i>RTE_FLOW_FIELD_TCP_DATA_OFFSET </i></b></dt> 
<dd>TCP data offset.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV4_IHL </i></b></dt> 
<dd>IPv4 IHL.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV4_TOTAL_LEN </i></b></dt> 
<dd>IPv4 total length.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV6_PAYLOAD_LEN </i></b></dt> 
<dd>IPv6 payload length.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV4_PROTO </i></b></dt> 
<dd>IPv4 next protocol.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV6_FLOW_LABEL </i></b></dt> 
<dd>IPv6 flow label.</dd> 
<dt><b><i>RTE_FLOW_FIELD_IPV6_TRAFFIC_CLASS </i></b></dt> 
<dd>IPv6 traffic class.</dd> 
<dt><b><i>RTE_FLOW_FIELD_ESP_SPI </i></b></dt> 
<dd>ESP SPI.</dd> 
<dt><b><i>RTE_FLOW_FIELD_ESP_SEQ_NUM </i></b></dt> 
<dd>ESP Sequence Number.</dd> 
<dt><b><i>RTE_FLOW_FIELD_ESP_PROTO </i></b></dt> 
<dd>ESP next protocol value.</dd> 
<dt><b><i>RTE_FLOW_FIELD_RANDOM </i></b></dt> 
<dd>Random value.</dd> 
<dt><b><i>RTE_FLOW_FIELD_VXLAN_LAST_RSVD </i></b></dt> 
<dd>VXLAN last reserved byte.</dd>
</dl>
<p>Definition at line <b>2387</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_item_compare_op</b></h3>
<p>Expected operation types for compare item.</p>
<p>Definition at line <b>2540</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_action_type</b></h3>
<p>Action types.</p>

<p>Each possible action is represented by a type. An action can have an associated configuration object. Several actions combined in a list can be assigned to a flow rule and are performed in order.</p>

<p>They fall in three categories:</p>

<ul> <li>Actions that modify the fate of matching traffic, for instance by dropping or assigning it a specific destination.</li> <li>Actions that modify matching traffic contents or its properties. This includes adding/removing encapsulation, encryption, compression and marks.</li> <li>Actions related to the flow rule itself, such as updating counters or making it non-terminating.</li>
</ul>
<p>Flow rules being terminating by default, not specifying any action of the fate kind results in undefined behavior. This applies to both ingress and egress.</p>

<p>PASSTHRU, when supported, makes a flow rule non-terminating.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_END </i></b></dt> 
<dd>End marker for action lists. Prevents further processing of actions, thereby ending the list.  </dd>
</dl>
<p>No associated configuration structure.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_VOID </i></b></dt> 
<dd>Used as a placeholder for convenience. It is ignored and simply discarded by PMDs.  </dd>
</dl>
<p>No associated configuration structure.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_PASSTHRU </i></b></dt> 
<dd>Leaves traffic up for additional processing by subsequent flow rules; makes a flow rule non-terminating.  </dd>
</dl>
<p>No associated configuration structure.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_JUMP </i></b></dt> 
<dd>RTE_FLOW_ACTION_TYPE_JUMP  </dd>
</dl>
<p>Redirects packets to a group on the current device.</p>

<p>See struct <b>rte_flow_action_jump</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_MARK </i></b></dt> 
<dd>Attaches an integer value to packets and sets RTE_MBUF_F_RX_FDIR and RTE_MBUF_F_RX_FDIR_ID mbuf flags.  </dd>
</dl>
<p>See struct <b>rte_flow_action_mark</b>.</p>

<p>One should negotiate mark delivery from the NIC to the PMD.</p>
<p><b>See also</b></p>
<p><b>rte_eth_rx_metadata_negotiate()</b></p>
<p><b>RTE_ETH_RX_METADATA_USER_MARK</b></p> <dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_FLAG </i></b></dt> 
<dd>Flags packets. Similar to MARK without a specific value; only sets the RTE_MBUF_F_RX_FDIR mbuf flag.  </dd>
</dl>
<p>No associated configuration structure.</p>

<p>One should negotiate flag delivery from the NIC to the PMD.</p>
<p><b>See also</b></p>
<p><b>rte_eth_rx_metadata_negotiate()</b></p>
<p><b>RTE_ETH_RX_METADATA_USER_FLAG</b></p> <dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_QUEUE </i></b></dt> 
<dd>Assigns packets to a given queue index.  </dd>
</dl>
<p>See struct <b>rte_flow_action_queue</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_DROP </i></b></dt> 
<dd>Drops packets.  </dd>
</dl>
<p>PASSTHRU overrides this action if both are specified.</p>

<p>No associated configuration structure.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_COUNT </i></b></dt> 
<dd>Enables counters for this flow rule.  </dd>
</dl>
<p>These counters can be retrieved and reset through <b>rte_flow_query()</b> or <b>rte_flow_action_handle_query()</b> if the action provided via handle, see struct <b>rte_flow_query_count</b>.</p>

<p>See struct <b>rte_flow_action_count</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_RSS </i></b></dt> 
<dd>Similar to QUEUE, except RSS is additionally performed on packets to spread them among several queues according to the provided parameters.  </dd>
</dl>
<p>See struct <b>rte_flow_action_rss</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_PF </i></b></dt> 

</dl>
<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_PORT_REPRESENTOR</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_REPRESENTED_PORT</b></p> <p>Directs matching traffic to the physical function (PF) of the current device.</p>

<p>No associated configuration structure.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_VF </i></b></dt> 

</dl>
<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_PORT_REPRESENTOR</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_REPRESENTED_PORT</b></p> <p>Directs matching traffic to a given virtual function of the current device.</p>

<p>See struct <b>rte_flow_action_vf</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_PORT_ID </i></b></dt> 

</dl>
<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_PORT_REPRESENTOR</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_REPRESENTED_PORT</b></p> <p>Directs matching traffic to a given DPDK port ID.</p>

<p>See struct <b>rte_flow_action_port_id</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_METER </i></b></dt> 
<dd>Traffic metering and policing (MTR).  </dd>
</dl>
<p>See struct <b>rte_flow_action_meter</b>. See file <b>rte_mtr.h</b> for MTR object configuration.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SECURITY </i></b></dt> 
<dd>Redirects packets to security engine of current device for security processing as specified by security session.  </dd>
</dl>
<p>See struct <b>rte_flow_action_security</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_OF_DEC_NW_TTL </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Implements OFPAT_DEC_NW_TTL (&quot;decrement IP TTL&quot;) as defined by the OpenFlow Switch Specification.</p>

<p>No associated configuration structure.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_OF_POP_VLAN </i></b></dt> 
<dd>Implements OFPAT_POP_VLAN (&quot;pop the outer VLAN tag&quot;) as defined by the OpenFlow Switch Specification.  </dd>
</dl>
<p>No associated configuration structure.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_OF_PUSH_VLAN </i></b></dt> 
<dd>Implements OFPAT_PUSH_VLAN (&quot;push a new VLAN tag&quot;) as defined by the OpenFlow Switch Specification.  </dd>
</dl>
<p>See struct <b>rte_flow_action_of_push_vlan</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_OF_SET_VLAN_VID </i></b></dt> 
<dd>Implements OFPAT_SET_VLAN_VID (&quot;set the 802.1q VLAN ID&quot;) as defined by the OpenFlow Switch Specification.  </dd>
</dl>
<p>See struct <b>rte_flow_action_of_set_vlan_vid</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_OF_SET_VLAN_PCP </i></b></dt> 
<dd>Implements OFPAT_SET_LAN_PCP (&quot;set the 802.1q priority&quot;) as defined by the OpenFlow Switch Specification.  </dd>
</dl>
<p>See struct <b>rte_flow_action_of_set_vlan_pcp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_OF_POP_MPLS </i></b></dt> 
<dd>Implements OFPAT_POP_MPLS (&quot;pop the outer MPLS tag&quot;) as defined by the OpenFlow Switch Specification.  </dd>
</dl>
<p>See struct <b>rte_flow_action_of_pop_mpls</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_OF_PUSH_MPLS </i></b></dt> 
<dd>Implements OFPAT_PUSH_MPLS (&quot;push a new MPLS tag&quot;) as defined by the OpenFlow Switch Specification.  </dd>
</dl>
<p>See struct <b>rte_flow_action_of_push_mpls</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_VXLAN_ENCAP </i></b></dt> 
<dd>Encapsulate flow in VXLAN tunnel as defined in <b>rte_flow_action_vxlan_encap</b> action structure.  </dd>
</dl>
<p>See struct <b>rte_flow_action_vxlan_encap</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_VXLAN_DECAP </i></b></dt> 
<dd>Decapsulate outer most VXLAN tunnel from matched flow.  </dd>
</dl>
<p>If flow pattern does not define a valid VXLAN tunnel (as specified by RFC7348) then the PMD should return a RTE_FLOW_ERROR_TYPE_ACTION error.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_NVGRE_ENCAP </i></b></dt> 
<dd>Encapsulate flow in NVGRE tunnel defined in the <b>rte_flow_action_nvgre_encap</b> action structure.  </dd>
</dl>
<p>See struct <b>rte_flow_action_nvgre_encap</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_NVGRE_DECAP </i></b></dt> 
<dd>Decapsulate outer most NVGRE tunnel from matched flow.  </dd>
</dl>
<p>If flow pattern does not define a valid NVGRE tunnel (as specified by RFC7637) then the PMD should return a RTE_FLOW_ERROR_TYPE_ACTION error.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_RAW_ENCAP </i></b></dt> 
<dd>Add outer header whose template is provided in its data buffer  </dd>
</dl>
<p>See struct <b>rte_flow_action_raw_encap</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_RAW_DECAP </i></b></dt> 
<dd>Remove outer header whose template is provided in its data buffer.  </dd>
</dl>
<p>See struct <b>rte_flow_action_raw_decap</b></p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SET_IPV4_SRC </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Modify IPv4 source address in the outermost IPv4 header.</p>

<p>If flow pattern does not define a valid RTE_FLOW_ITEM_TYPE_IPV4, then the PMD should return a RTE_FLOW_ERROR_TYPE_ACTION error.</p>

<p>See struct <b>rte_flow_action_set_ipv4</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SET_IPV4_DST </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Modify IPv4 destination address in the outermost IPv4 header.</p>

<p>If flow pattern does not define a valid RTE_FLOW_ITEM_TYPE_IPV4, then the PMD should return a RTE_FLOW_ERROR_TYPE_ACTION error.</p>

<p>See struct <b>rte_flow_action_set_ipv4</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SET_IPV6_SRC </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Modify IPv6 source address in the outermost IPv6 header.</p>

<p>If flow pattern does not define a valid RTE_FLOW_ITEM_TYPE_IPV6, then the PMD should return a RTE_FLOW_ERROR_TYPE_ACTION error.</p>

<p>See struct <b>rte_flow_action_set_ipv6</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SET_IPV6_DST </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Modify IPv6 destination address in the outermost IPv6 header.</p>

<p>If flow pattern does not define a valid RTE_FLOW_ITEM_TYPE_IPV6, then the PMD should return a RTE_FLOW_ERROR_TYPE_ACTION error.</p>

<p>See struct <b>rte_flow_action_set_ipv6</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SET_TP_SRC </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Modify source port number in the outermost TCP/UDP header.</p>

<p>If flow pattern does not define a valid RTE_FLOW_ITEM_TYPE_TCP or RTE_FLOW_ITEM_TYPE_UDP, then the PMD should return a RTE_FLOW_ERROR_TYPE_ACTION error.</p>

<p>See struct <b>rte_flow_action_set_tp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SET_TP_DST </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Modify destination port number in the outermost TCP/UDP header.</p>

<p>If flow pattern does not define a valid RTE_FLOW_ITEM_TYPE_TCP or RTE_FLOW_ITEM_TYPE_UDP, then the PMD should return a RTE_FLOW_ERROR_TYPE_ACTION error.</p>

<p>See struct <b>rte_flow_action_set_tp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_MAC_SWAP </i></b></dt> 
<dd>Swap the source and destination MAC addresses in the outermost Ethernet header.  </dd>
</dl>
<p>If flow pattern does not define a valid RTE_FLOW_ITEM_TYPE_ETH, then the PMD should return a RTE_FLOW_ERROR_TYPE_ACTION error.</p>

<p>No associated configuration structure.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_DEC_TTL </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Decrease TTL value directly</p>

<p>No associated configuration structure.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SET_TTL </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Set TTL value</p>

<p>See struct <b>rte_flow_action_set_ttl</b></p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SET_MAC_SRC </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Set source MAC address from matched flow.</p>

<p>If flow pattern does not define a valid RTE_FLOW_ITEM_TYPE_ETH, the PMD should return a RTE_FLOW_ERROR_TYPE_ACTION error.</p>

<p>See struct <b>rte_flow_action_set_mac</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SET_MAC_DST </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Set destination MAC address from matched flow.</p>

<p>If flow pattern does not define a valid RTE_FLOW_ITEM_TYPE_ETH, the PMD should return a RTE_FLOW_ERROR_TYPE_ACTION error.</p>

<p>See struct <b>rte_flow_action_set_mac</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_INC_TCP_SEQ </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Increase sequence number in the outermost TCP header.</p>

<p>Action configuration specifies the value to increase TCP sequence number as a big-endian 32 bit integer.</p>

<p>conf type:</p>

<pre>rte_be32_t * 
</pre>
<p>Using this action on non-matching traffic will result in undefined behavior.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_DEC_TCP_SEQ </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Decrease sequence number in the outermost TCP header.</p>

<p>Action configuration specifies the value to decrease TCP sequence number as a big-endian 32 bit integer.</p>

<p>conf type:</p>

<pre>rte_be32_t * 
</pre>
<p>Using this action on non-matching traffic will result in undefined behavior.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_INC_TCP_ACK </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Increase acknowledgment number in the outermost TCP header.</p>

<p>Action configuration specifies the value to increase TCP acknowledgment number as a big-endian 32 bit integer.</p>

<p>conf type:</p>

<pre>rte_be32_t * 
</pre>
<p>Using this action on non-matching traffic will result in undefined behavior.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_DEC_TCP_ACK </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Decrease acknowledgment number in the outermost TCP header.</p>

<p>Action configuration specifies the value to decrease TCP acknowledgment number as a big-endian 32 bit integer.</p>

<p>conf type:</p>

<pre>rte_be32_t * 
</pre>
<p>Using this action on non-matching traffic will result in undefined behavior.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SET_TAG </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Set Tag.</p>

<p>Tag is for internal flow usage only and is not delivered to the application.</p>

<p>See struct <b>rte_flow_action_set_tag</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SET_META </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Set metadata on ingress or egress path.</p>

<p>See struct <b>rte_flow_action_set_meta</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SET_IPV4_DSCP </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Modify IPv4 DSCP in the outermost IP header.</p>

<p>If flow pattern does not define a valid RTE_FLOW_ITEM_TYPE_IPV4, then the PMD should return a RTE_FLOW_ERROR_TYPE_ACTION error.</p>

<p>See struct <b>rte_flow_action_set_dscp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SET_IPV6_DSCP </i></b></dt> 

</dl>
<p><b>Warning</b></p>
<p>This is a legacy action.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD</b></p>
<p>Modify IPv6 DSCP in the outermost IP header.</p>

<p>If flow pattern does not define a valid RTE_FLOW_ITEM_TYPE_IPV6, then the PMD should return a RTE_FLOW_ERROR_TYPE_ACTION error.</p>

<p>See struct <b>rte_flow_action_set_dscp</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_AGE </i></b></dt> 
<dd>Report as aged flow if timeout passed without any matching on the flow.  </dd>
</dl>
<p>See struct <b>rte_flow_action_age</b>. See function rte_flow_get_q_aged_flows See function rte_flow_get_aged_flows see enum RTE_ETH_EVENT_FLOW_AGED See struct <b>rte_flow_query_age</b> See struct <b>rte_flow_update_age</b></p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SAMPLE </i></b></dt> 
<dd>The matching packets will be duplicated with specified ratio and applied with own set of actions with a fate action.  </dd>
</dl>
<p>See struct <b>rte_flow_action_sample</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SHARED </i></b></dt> 

</dl>
<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_INDIRECT</b></p>
<p>Describe action shared across multiple flow rules.</p>

<p>Allow multiple rules reference the same action by handle (see struct rte_flow_shared_action).</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_MODIFY_FIELD </i></b></dt> 
<dd>Modify a packet header field, tag, mark or metadata.  </dd>
</dl>
<p>Allow the modification of an arbitrary header field via set, add and sub operations or copying its content into tag, meta or mark for future processing.</p>

<p>See struct <b>rte_flow_action_modify_field</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_INDIRECT </i></b></dt> 
<dd>An action handle is referenced in a rule through an indirect action.  </dd>
</dl>
<p>The same action handle may be used in multiple rules for the same or different ethdev ports.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_CONNTRACK </i></b></dt> 
<dd>[META]  </dd>
</dl>
<p>Enable tracking a TCP connection state.</p>

<p><b>See also</b></p>
<p>struct <b>rte_flow_action_conntrack</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_METER_COLOR </i></b></dt> 
<dd>Color the packet to reflect the meter color result. Set the meter color in the mbuf to the selected color.  </dd>
</dl>
<p>See struct <b>rte_flow_action_meter_color</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_PORT_REPRESENTOR </i></b></dt> 
<dd>At embedded switch level, sends matching traffic to the given ethdev.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_action_ethdev</b></p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_REPRESENTED_PORT </i></b></dt> 
<dd>At embedded switch level, send matching traffic to the entity represented by the given ethdev.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_action_ethdev</b></p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_METER_MARK </i></b></dt> 
<dd>Traffic metering and marking (MTR).  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_action_meter_mark</b> See file <b>rte_mtr.h</b> for MTR profile object configuration.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SEND_TO_KERNEL </i></b></dt> 
<dd>Send packets to the kernel, without going to userspace at all. The packets will be received by the kernel driver sharing the same device as the DPDK port on which this action is configured. This action mostly suits bifurcated driver model.  </dd>
</dl>
<p>No associated configuration structure.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_QUOTA </i></b></dt> 
<dd>Apply the quota verdict (PASS or BLOCK) to a flow.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_action_quota</b></p>
<p>struct <b>rte_flow_query_quota</b></p>

<p>struct <b>rte_flow_update_quota</b></p> <dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_SKIP_CMAN </i></b></dt> 
<dd>Skip congestion management configuration.  </dd>
</dl>
<p>Using <b>rte_eth_cman_config_set()</b>, the application can configure ethdev Rx queue's congestion mechanism. This flow action allows to skip the congestion configuration applied to the given ethdev Rx queue.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_IPV6_EXT_PUSH </i></b></dt> 
<dd>RTE_FLOW_ACTION_TYPE_IPV6_EXT_PUSH  </dd>
</dl>
<p>Push IPv6 extension into IPv6 packet.</p>

<p><b>See also</b></p>
<p>struct <b>rte_flow_action_ipv6_ext_push</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_IPV6_EXT_REMOVE </i></b></dt> 
<dd>RTE_FLOW_ACTION_TYPE_IPV6_EXT_REMOVE  </dd>
</dl>
<p>Remove IPv6 extension from IPv6 packet whose type is provided in its configuration buffer.</p>

<p><b>See also</b></p>
<p>struct <b>rte_flow_action_ipv6_ext_remove</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_INDIRECT_LIST </i></b></dt> 
<dd>Action handle to reference flow actions list.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_action_indirect_list</b></p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_PROG </i></b></dt> 
<dd>Program action. These actions are defined by the program currently loaded on the device. For example, these actions are applicable to devices that can be programmed through the P4 language.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_action_prog</b>.</p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_NAT64 </i></b></dt> 
<dd>NAT64 translation of IPv4/IPv6 headers.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_flow_action_nat64</b></p>
<dl> 
<dt><b><i>RTE_FLOW_ACTION_TYPE_JUMP_TO_TABLE_INDEX </i></b></dt> 
<dd>RTE_FLOW_ACTION_TYPE_JUMP_TO_TABLE_INDEX,  </dd>
</dl>
<p>Redirects packets to a particular index in a flow table.</p>

<p><b>See also</b></p>
<p>struct <b>rte_flow_action_jump_to_table_index</b>.</p>
<p>Definition at line <b>2590</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_quota_mode</b></h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>QUOTA operational mode.</p>

<p><b>See also</b></p>
<p>struct <b>rte_flow_action_quota</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_QUOTA_MODE_PACKET </i></b></dt> 
<dd>Count packets.</dd> 
<dt><b><i>RTE_FLOW_QUOTA_MODE_L2 </i></b></dt> 
<dd>Count packet bytes starting from L2.</dd> 
<dt><b><i>RTE_FLOW_QUOTA_MODE_L3 </i></b></dt> 
<dd>Count packet bytes starting from L3.</dd>
</dl>
<p>Definition at line <b>3276</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_update_quota_op</b></h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Indirect QUOTA update operations.</p>

<p><b>See also</b></p>
<p>struct <b>rte_flow_update_quota</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_UPDATE_QUOTA_SET </i></b></dt> 
<dd>Set new quota value.</dd> 
<dt><b><i>RTE_FLOW_UPDATE_QUOTA_ADD </i></b></dt> 
<dd>Increase quota value.</dd>
</dl>
<p>Definition at line <b>3315</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_nat64_type</b></h3>
<p>NAT64 translation type for IP headers.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_NAT64_6TO4 </i></b></dt> 
<dd>IPv6 to IPv4 headers translation.</dd> 
<dt><b><i>RTE_FLOW_NAT64_4TO6 </i></b></dt> 
<dd>IPv4 to IPv6 headers translation.</dd>
</dl>
<p>Definition at line <b>3607</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_conntrack_state</b></h3>
<p>The state of a TCP connection.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_CONNTRACK_STATE_SYN_RECV </i></b></dt> 
<dd>SYN-ACK packet was seen.</dd> 
<dt><b><i>RTE_FLOW_CONNTRACK_STATE_ESTABLISHED </i></b></dt> 
<dd>3-way handshake was done.</dd> 
<dt><b><i>RTE_FLOW_CONNTRACK_STATE_FIN_WAIT </i></b></dt> 
<dd>First FIN packet was received to close the connection.</dd> 
<dt><b><i>RTE_FLOW_CONNTRACK_STATE_CLOSE_WAIT </i></b></dt> 
<dd>First FIN was ACKed.</dd> 
<dt><b><i>RTE_FLOW_CONNTRACK_STATE_LAST_ACK </i></b></dt> 
<dd>Second FIN was received, waiting for the last ACK.</dd> 
<dt><b><i>RTE_FLOW_CONNTRACK_STATE_TIME_WAIT </i></b></dt> 
<dd>Second FIN was ACKed, connection was closed.</dd>
</dl>
<p>Definition at line <b>3953</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_conntrack_tcp_last_index</b></h3>
<p>The last passed TCP packet flags of a connection.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_CONNTRACK_FLAG_NONE </i></b></dt> 
<dd>No Flag.</dd> 
<dt><b><i>RTE_FLOW_CONNTRACK_FLAG_SYN </i></b></dt> 
<dd>With SYN flag.</dd> 
<dt><b><i>RTE_FLOW_CONNTRACK_FLAG_SYNACK </i></b></dt> 
<dd>With SYNACK flag.</dd> 
<dt><b><i>RTE_FLOW_CONNTRACK_FLAG_FIN </i></b></dt> 
<dd>With FIN flag.</dd> 
<dt><b><i>RTE_FLOW_CONNTRACK_FLAG_ACK </i></b></dt> 
<dd>With ACK flag.</dd> 
<dt><b><i>RTE_FLOW_CONNTRACK_FLAG_RST </i></b></dt> 
<dd>With RST flag.</dd>
</dl>
<p>Definition at line <b>3971</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_modify_op</b></h3>
<p>Operation types for MODIFY_FIELD action.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_MODIFY_SET </i></b></dt> 
<dd>Set a new value.</dd> 
<dt><b><i>RTE_FLOW_MODIFY_ADD </i></b></dt> 
<dd>Add a value to a field.</dd> 
<dt><b><i>RTE_FLOW_MODIFY_SUB </i></b></dt> 
<dd>Subtract a value from a field.</dd>
</dl>
<p>Definition at line <b>4123</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_error_type</b></h3>
<p>Verbose error types.</p>

<p>Most of them provide the type of the object referenced by struct <b>rte_flow_error.cause</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_NONE </i></b></dt> 
<dd>No error.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_UNSPECIFIED </i></b></dt> 
<dd>Cause unspecified.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_HANDLE </i></b></dt> 
<dd>Flow rule (handle).</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ATTR_GROUP </i></b></dt> 
<dd>Group field.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ATTR_PRIORITY </i></b></dt> 
<dd>Priority field.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ATTR_INGRESS </i></b></dt> 
<dd>Ingress field.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ATTR_EGRESS </i></b></dt> 
<dd>Egress field.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ATTR_TRANSFER </i></b></dt> 
<dd>Transfer field.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ATTR </i></b></dt> 
<dd>Attributes structure.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ITEM_NUM </i></b></dt> 
<dd>Pattern length.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ITEM_SPEC </i></b></dt> 
<dd>Item specification.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ITEM_LAST </i></b></dt> 
<dd>Item specification range.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ITEM_MASK </i></b></dt> 
<dd>Item specification mask.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ITEM </i></b></dt> 
<dd>Specific pattern item.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ACTION_NUM </i></b></dt> 
<dd>Number of actions.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ACTION_CONF </i></b></dt> 
<dd>Action configuration.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_ACTION </i></b></dt> 
<dd>Specific action.</dd> 
<dt><b><i>RTE_FLOW_ERROR_TYPE_STATE </i></b></dt> 
<dd>Current device state.</dd>
</dl>
<p>Definition at line <b>4346</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_conv_op</b></h3>
<p>Conversion operations for flow API objects.</p>

<p><b>See also</b></p>
<p><b>rte_flow_conv()</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_CONV_OP_NONE </i></b></dt> 
<dd>No operation to perform.  </dd>
</dl>
<p><b>rte_flow_conv()</b> simply returns 0.</p>
<dl> 
<dt><b><i>RTE_FLOW_CONV_OP_ATTR </i></b></dt> 
<dd>Convert attributes structure.  </dd>
</dl>
<p>This is a basic copy of an attributes structure.</p>

<dl> 
<dt>•</dt> 
<dd>src type:</dd>
</dl>

<pre>const struct rte_flow_attr * 
</pre>
<dl> 
<dt>•</dt> 
<dd>dst type:</dd>
</dl>

<pre>struct rte_flow_attr * 
</pre>
<dl> 
<dt><b><i>RTE_FLOW_CONV_OP_ITEM </i></b></dt> 
<dd>Convert a single item.  </dd>
</dl>
<p>Duplicates spec, last and mask but not outside objects.</p>

<dl> 
<dt>•</dt> 
<dd>src type:</dd>
</dl>

<pre>const struct rte_flow_item * 
</pre>
<dl> 
<dt>•</dt> 
<dd>dst type:</dd>
</dl>

<pre>struct rte_flow_item * 
</pre>
<dl> 
<dt><b><i>RTE_FLOW_CONV_OP_ITEM_MASK </i></b></dt> 
<dd>Convert a single item mask.  </dd>
</dl>
<p>Duplicates only mask.</p>

<dl> 
<dt>•</dt> 
<dd>src type:</dd>
</dl>

<pre>const struct rte_flow_item * 
</pre>
<dl> 
<dt>•</dt> 
<dd>dst type:</dd>
</dl>

<pre>struct rte_flow_item * 
</pre>
<dl> 
<dt><b><i>RTE_FLOW_CONV_OP_ACTION </i></b></dt> 
<dd>Convert a single action.  </dd>
</dl>
<p>Duplicates conf but not outside objects.</p>

<dl> 
<dt>•</dt> 
<dd>src type:</dd>
</dl>

<pre>const struct rte_flow_action * 
</pre>
<dl> 
<dt>•</dt> 
<dd>dst type:</dd>
</dl>

<pre>struct rte_flow_action * 
</pre>
<dl> 
<dt><b><i>RTE_FLOW_CONV_OP_PATTERN </i></b></dt> 
<dd>Convert an entire pattern.  </dd>
</dl>
<p>Duplicates all pattern items at once with the same constraints as RTE_FLOW_CONV_OP_ITEM.</p>

<dl> 
<dt>•</dt> 
<dd>src type:</dd>
</dl>

<pre>const struct rte_flow_item * 
</pre>
<dl> 
<dt>•</dt> 
<dd>dst type:</dd>
</dl>

<pre>struct rte_flow_item * 
</pre>
<dl> 
<dt><b><i>RTE_FLOW_CONV_OP_ACTIONS </i></b></dt> 
<dd>Convert a list of actions.  </dd>
</dl>
<p>Duplicates the entire list of actions at once with the same constraints as RTE_FLOW_CONV_OP_ACTION.</p>

<dl> 
<dt>•</dt> 
<dd>src type:</dd>
</dl>

<pre>const struct rte_flow_action * 
</pre>
<dl> 
<dt>•</dt> 
<dd>dst type:</dd>
</dl>

<pre>struct rte_flow_action * 
</pre>
<dl> 
<dt><b><i>RTE_FLOW_CONV_OP_RULE </i></b></dt> 
<dd>Convert a complete flow rule description.  </dd>
</dl>
<p>Comprises attributes, pattern and actions together at once with the usual constraints.</p>

<dl> 
<dt>•</dt> 
<dd>src type:</dd>
</dl>

<pre>const struct rte_flow_conv_rule * 
</pre>
<dl> 
<dt>•</dt> 
<dd>dst type:</dd>
</dl>

<pre>struct rte_flow_conv_rule * 
</pre>
<dl> 
<dt><b><i>RTE_FLOW_CONV_OP_ITEM_NAME </i></b></dt> 
<dd>Convert item type to its name string.  </dd>
</dl>
<p>Writes a NUL-terminated string to dst. Like snprintf(), the returned value excludes the terminator which is always written nonetheless.</p>

<dl> 
<dt>•</dt> 
<dd>src type:</dd>
</dl>

<pre>(const void *)enum rte_flow_item_type 
</pre>
<dl> 
<dt>•</dt> 
<dd>dst type:</dd>
</dl>

<pre>char * 
</pre>
<dl> 
<dt><b><i>RTE_FLOW_CONV_OP_ACTION_NAME </i></b></dt> 
<dd>Convert action type to its name string.  </dd>
</dl>
<p>Writes a NUL-terminated string to dst. Like snprintf(), the returned value excludes the terminator which is always written nonetheless.</p>

<dl> 
<dt>•</dt> 
<dd>src type:</dd>
</dl>

<pre>(const void *)enum rte_flow_action_type 
</pre>
<dl> 
<dt>•</dt> 
<dd>dst type:</dd>
</dl>

<pre>char * 
</pre>
<dl> 
<dt><b><i>RTE_FLOW_CONV_OP_ITEM_NAME_PTR </i></b></dt> 
<dd>Convert item type to pointer to item name.  </dd>
</dl>
<p>Retrieves item name pointer from its type. The string itself is not copied; instead, a unique pointer to an internal static constant storage is written to dst.</p>

<dl> 
<dt>•</dt> 
<dd>src type:</dd>
</dl>

<pre>(const void *)enum rte_flow_item_type 
</pre>
<dl> 
<dt>•</dt> 
<dd>dst type:</dd>
</dl>

<pre>const char ** 
</pre>
<dl> 
<dt><b><i>RTE_FLOW_CONV_OP_ACTION_NAME_PTR </i></b></dt> 
<dd>Convert action type to pointer to action name.  </dd>
</dl>
<p>Retrieves action name pointer from its type. The string itself is not copied; instead, a unique pointer to an internal static constant storage is written to dst.</p>

<dl> 
<dt>•</dt> 
<dd>src type:</dd>
</dl>

<pre>(const void *)enum rte_flow_action_type 
</pre>
<dl> 
<dt>•</dt> 
<dd>dst type:</dd>
</dl>

<pre>const char ** 
</pre>
<p>Definition at line <b>4412</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_table_insertion_type</b></h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Template table flow rules insertion type.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_TABLE_INSERTION_TYPE_PATTERN </i></b></dt> 
<dd>Pattern-based insertion.</dd> 
<dt><b><i>RTE_FLOW_TABLE_INSERTION_TYPE_INDEX </i></b></dt> 
<dd>Index-based insertion.</dd> 
<dt><b><i>RTE_FLOW_TABLE_INSERTION_TYPE_INDEX_WITH_PATTERN </i></b></dt> 
<dd>Index-based insertion with pattern.</dd>
</dl>
<p>Definition at line <b>5907</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_table_hash_func</b></h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Template table hash index calculation function.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_TABLE_HASH_FUNC_DEFAULT </i></b></dt> 
<dd>Default hash calculation.</dd> 
<dt><b><i>RTE_FLOW_TABLE_HASH_FUNC_LINEAR </i></b></dt> 
<dd>Linear hash calculation.</dd> 
<dt><b><i>RTE_FLOW_TABLE_HASH_FUNC_CRC32 </i></b></dt> 
<dd>32-bit checksum hash calculation.</dd> 
<dt><b><i>RTE_FLOW_TABLE_HASH_FUNC_CRC16 </i></b></dt> 
<dd>16-bit checksum hash calculation.</dd>
</dl>
<p>Definition at line <b>5928</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_op_status</b></h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Asynchronous operation status.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_OP_SUCCESS </i></b></dt> 
<dd>The operation was completed successfully.</dd> 
<dt><b><i>RTE_FLOW_OP_ERROR </i></b></dt> 
<dd>The operation was not completed successfully.</dd>
</dl>
<p>Definition at line <b>6368</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_query_update_mode</b></h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Query and update operational mode.</p>

<p><b>See also</b></p>
<p><b>rte_flow_action_handle_query_update()</b></p>
<p><b>rte_flow_async_action_handle_query_update()</b></p> <p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_QU_QUERY_FIRST </i></b></dt> 
<dd>Query before update.</dd> 
<dt><b><i>RTE_FLOW_QU_UPDATE_FIRST </i></b></dt> 
<dd>Query after update.</dd>
</dl>
<p>Definition at line <b>6593</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_encap_hash_field</b></h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Destination field type for the hash calculation, when encap action is used. The encap field implies the size, meaning XXX_SRC_PORT hash len is 2 bytes, while XXX_NVGRE_FLOW_ID hash len is 1 byte.</p>

<p><b>See also</b></p>
<p>function <b>rte_flow_calc_encap_hash</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FLOW_ENCAP_HASH_FIELD_SRC_PORT </i></b></dt> 
<dd>Calculate hash placed in UDP source port field.</dd> 
<dt><b><i>RTE_FLOW_ENCAP_HASH_FIELD_NVGRE_FLOW_ID </i></b></dt> 
<dd>Calculate hash placed in NVGRE flow ID field.</dd>
</dl>
<p>Definition at line <b>6990</b> of file <b>rte_flow.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_flow_dev_dump (uint16_t port_id, struct rte_flow * flow, FILE * file, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Dump hardware internal representation information of rte flow to file.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>flow</i> The pointer of flow rule to dump. Dump all rules if NULL.
<br/>
<i>file</i> A pointer to a file for output.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative value otherwise.</p> <h3>__rte_experimental int rte_flow_dynf_metadata_avail (void ) [inline], [static]</h3>
<p>Check if mbuf dynamic field for metadata is registered.</p>

<p><b>Returns</b></p>
<p>True if registered, false otherwise.</p>
<p>Definition at line <b>4596</b> of file <b>rte_flow.h</b>.</p> <h3>__rte_experimental int rte_flow_dynf_metadata_register (void )</h3>
<p>Register mbuf dynamic field and flag for metadata.</p>

<p>This function must be called prior to use SET_META action in order to register the dynamic mbuf field. Otherwise, the data cannot be delivered to application.</p>

<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>int rte_flow_validate (uint16_t port_id, const struct <b>rte_flow_attr</b> * attr, const struct <b>rte_flow_item</b> pattern[], const struct <b>rte_flow_action</b> actions[], struct <b>rte_flow_error</b> * error)</h3>
<p>Check whether a flow rule can be created on a given port.</p>

<p>The flow rule is validated for correctness and whether it could be accepted by the device given sufficient resources. The rule is checked against the current device mode and queue configuration. The flow rule may also optionally be validated against existing flow rules and device resources. This function has no effect on the target device.</p>

<p>The returned value is guaranteed to remain valid only as long as no successful calls to <b>rte_flow_create()</b> or <b>rte_flow_destroy()</b> are made in the meantime and no device parameter affecting flow rules in any way are modified, due to possible collisions or resource limitations (although in such cases EINVAL should not be returned).</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>attr</i> Flow rule attributes.
<br/>
<i>pattern</i> Pattern specification (list terminated by the END pattern item).
<br/>
<i>actions</i> Associated actions (list terminated by the END action).
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 if flow rule is valid and can be created. A negative errno value otherwise (rte_errno is also set), the following errors are defined:</p>
<p>-ENOSYS: underlying device does not support this functionality.</p>

<p>-EIO: underlying device is removed.</p>

<p>-EINVAL: unknown or invalid rule specification.</p>

<p>-ENOTSUP: valid but unsupported rule specification (e.g. partial bit-masks are unsupported).</p>

<p>-EEXIST: collision with an existing rule. Only returned if device supports flow rule collision checking and there was a flow rule collision. Not receiving this return code is no guarantee that creating the rule will not fail due to a collision.</p>

<p>-ENOMEM: not enough memory to execute the function, or if the device supports resource validation, resource limitation on the device.</p>

<p>-EBUSY: action cannot be performed due to busy device resources, may succeed if the affected queues or even the entire port are in a stopped state (see <b>rte_eth_dev_rx_queue_stop()</b> and <b>rte_eth_dev_stop()</b>).</p> <h3>struct rte_flow * rte_flow_create (uint16_t port_id, const struct <b>rte_flow_attr</b> * attr, const struct <b>rte_flow_item</b> pattern[], const struct <b>rte_flow_action</b> actions[], struct <b>rte_flow_error</b> * error)</h3>
<p>Create a flow rule on a given port.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>attr</i> Flow rule attributes.
<br/>
<i>pattern</i> Pattern specification (list terminated by the END pattern item).
<br/>
<i>actions</i> Associated actions (list terminated by the END action).
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>A valid handle in case of success, NULL otherwise and rte_errno is set to the positive version of one of the error codes defined for <b>rte_flow_validate()</b>.</p> <h3>int rte_flow_destroy (uint16_t port_id, struct rte_flow * flow, struct <b>rte_flow_error</b> * error)</h3>
<p>Destroy a flow rule on a given port.</p>

<p>Failure to destroy a flow rule handle may occur when other flow rules depend on it, and destroying it would result in an inconsistent state.</p>

<p>This function is only guaranteed to succeed if handles are destroyed in reverse order of their creation.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>flow</i> Flow rule handle to destroy.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_actions_update (uint16_t port_id, struct rte_flow * flow, const struct <b>rte_flow_action</b> actions[], struct <b>rte_flow_error</b> * error)</h3>
<p>Update a flow rule with new actions on a given port.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>flow</i> Flow rule handle to update.
<br/>
<i>actions</i> Associated actions (list terminated by the END action).
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>int rte_flow_flush (uint16_t port_id, struct <b>rte_flow_error</b> * error)</h3>
<p>Destroy all flow rules associated with a port.</p>

<p>In the unlikely event of failure, handles are still considered destroyed and no longer valid but the port must be assumed to be in an inconsistent state.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>int rte_flow_query (uint16_t port_id, struct rte_flow * flow, const struct <b>rte_flow_action</b> * action, void * data, struct <b>rte_flow_error</b> * error)</h3>
<p>Query an existing flow rule.</p>

<p>This function allows retrieving flow-specific data such as counters. Data is gathered by special actions which must be present in the flow rule definition.</p>

<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_COUNT</b></p>
<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>flow</i> Flow rule handle to query.
<br/>
<i>action</i> Action definition as defined in original flow rule.
<br/>
<i>data</i> Pointer to storage for the associated query data type.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>int rte_flow_isolate (uint16_t port_id, int set, struct <b>rte_flow_error</b> * error)</h3>
<p>Restrict ingress traffic to the defined flow rules.</p>

<p>Isolated mode guarantees that all ingress traffic comes from defined flow rules only (current and future). When enabled with a bifurcated driver, non-matched packets are routed to the kernel driver interface. When disabled (the default), there may be some default rules routing traffic to the DPDK port.</p>

<p>Besides making ingress more deterministic, it allows PMDs to safely reuse resources otherwise assigned to handle the remaining traffic, such as global RSS configuration settings, VLAN filters, MAC address entries, legacy filter API rules and so on in order to expand the set of possible flow rule types.</p>

<p>Calling this function as soon as possible after device initialization, ideally before the first call to <b>rte_eth_dev_configure()</b>, is recommended to avoid possible failures due to conflicting settings.</p>

<p>Once effective, leaving isolated mode may not be possible depending on PMD implementation.</p>

<p>Additionally, the following functionality has no effect on the underlying port and may return errors such as ENOTSUP (&quot;not supported&quot;):</p>

<ul> <li>Toggling promiscuous mode.</li> <li>Toggling allmulticast mode.</li> <li>Configuring MAC addresses.</li> <li>Configuring multicast addresses.</li> <li>Configuring VLAN filters.</li> <li>Configuring Rx filters through the legacy API (e.g. FDIR).</li> <li>Configuring global RSS settings.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>set</i> Nonzero to enter isolated mode, attempt to leave it otherwise.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>int rte_flow_error_set (struct <b>rte_flow_error</b> * error, int code, enum <b>rte_flow_error_type</b> type, const void * cause, const char * message)</h3>
<p>Initialize flow error structure.</p>

<p><b>Parameters</b></p>
<p><i>error</i> Pointer to flow error structure (may be NULL).
<br/>
<i>code</i> Related error code (rte_errno).
<br/>
<i>type</i> Cause field and error types.
<br/>
<i>cause</i> Object responsible for the error.
<br/>
<i>message</i> Human-readable error message.</p>
<p><b>Returns</b></p>
<p>Negative error code (errno value) and rte_errno is set.</p> <h3>__rte_deprecated size_t rte_flow_copy (struct <b>rte_flow_desc</b> * fd, size_t len, const struct <b>rte_flow_attr</b> * attr, const struct <b>rte_flow_item</b> * items, const struct <b>rte_flow_action</b> * actions)</h3>
<p><b>Deprecated</b></p>
<p>Copy an rte_flow rule description.</p>
<p>This interface is kept for compatibility with older applications but is implemented as a wrapper to <b>rte_flow_conv()</b>. It is deprecated due to its lack of flexibility and reliance on a type unusable with C++ programs (struct <b>rte_flow_desc</b>).</p>

<p><b>Parameters</b></p>
<p><i>fd</i> Flow rule description.
<br/>
<i>len</i> Total size of allocated data for the flow description.
<br/>
<i>attr</i> Flow rule attributes.
<br/>
<i>items</i> Pattern specification (list terminated by the END pattern item).
<br/>
<i>actions</i> Associated actions (list terminated by the END action).</p>
<p><b>Returns</b></p>
<p>If len is greater or equal to the size of the flow, the total size of the flow description and its data. If len is lower than the size of the flow, the number of bytes that would have been written to desc had it been sufficient. Nothing is written.</p> <h3>__rte_experimental int rte_flow_conv (enum <b>rte_flow_conv_op</b> op, void * dst, size_t size, const void * src, struct <b>rte_flow_error</b> * error)</h3>
<p>Flow object conversion helper.</p>

<p>This function performs conversion of various flow API objects to a pre-allocated destination buffer. See enum <b>rte_flow_conv_op</b> for possible operations and details about each of them.</p>

<p>Since destination buffer must be large enough, it works in a manner reminiscent of snprintf():</p>

<ul> <li>If size is 0, dst may be a NULL pointer, otherwise dst must be non-NULL.</li> <li>If positive, the returned value represents the number of bytes needed to store the conversion of src to dst according to op regardless of the size parameter.</li> <li>Since no more than size bytes can be written to dst, output is truncated and may be inconsistent when the returned value is larger than that.</li> <li>In case of conversion error, a negative error code is returned and dst contents are unspecified.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>op</i> Operation to perform, related to the object type of dst.
<br/>
<i>dst</i> Destination buffer address. Must be suitably aligned by the caller.
<br/>
<i>size</i> Destination buffer size in bytes.
<br/>
<i>src</i> Source object to copy. Depending on op, its type may differ from that of dst.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. Initialized in case of error only.</p>
<p><b>Returns</b></p>
<p>The number of bytes required to convert src to dst on success, a negative errno value otherwise and rte_errno is set.</p>
<p><b>See also</b></p>
<p><b>rte_flow_conv_op</b></p> <h3>__rte_experimental int rte_flow_get_aged_flows (uint16_t port_id, void ** contexts, uint32_t nb_contexts, struct <b>rte_flow_error</b> * error)</h3>
<p>Get aged-out flows of a given port.</p>

<p>RTE_ETH_EVENT_FLOW_AGED event will be triggered when at least one new aged out flow was detected after the last call to rte_flow_get_aged_flows. This function can be called to get the aged flows asynchronously from the event callback or synchronously regardless the event. This is not safe to call rte_flow_get_aged_flows function with other flow functions from multiple threads simultaneously.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>contexts</i> The address of an array of pointers to the aged-out flows contexts.
<br/>
<i>nb_contexts</i> The length of context array pointers.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. Initialized in case of error only.</p>
<p><b>Returns</b></p>
<p>if nb_contexts is 0, return the amount of all aged contexts. if nb_contexts is not 0 , return the amount of aged flows reported in the context array, otherwise negative errno value.</p>
<p><b>See also</b></p>
<p><b>rte_flow_action_age</b></p>
<p><b>RTE_ETH_EVENT_FLOW_AGED</b></p> <h3>__rte_experimental int rte_flow_get_q_aged_flows (uint16_t port_id, uint32_t queue_id, void ** contexts, uint32_t nb_contexts, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Get aged-out flows of a given port on the given flow queue.</p>

<p>If application configure port attribute with RTE_FLOW_PORT_FLAG_STRICT_QUEUE, there is no RTE_ETH_EVENT_FLOW_AGED event and this function must be called to get the aged flows synchronously.</p>

<p>If application configure port attribute without RTE_FLOW_PORT_FLAG_STRICT_QUEUE, RTE_ETH_EVENT_FLOW_AGED event will be triggered at least one new aged out flow was detected on any flow queue after the last call to rte_flow_get_q_aged_flows. In addition, the queue_id will be ignored. This function can be called to get the aged flows asynchronously from the event callback or synchronously regardless the event.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue to query. Ignored when RTE_FLOW_PORT_FLAG_STRICT_QUEUE not set.
<br/>
<i>contexts</i> The address of an array of pointers to the aged-out flows contexts.
<br/>
<i>nb_contexts</i> The length of context array pointers.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. Initialized in case of error only.</p>
<p><b>Returns</b></p>
<p>if nb_contexts is 0, return the amount of all aged contexts. if nb_contexts is not 0 , return the amount of aged flows reported in the context array, otherwise negative errno value.</p>
<p><b>See also</b></p>
<p><b>rte_flow_action_age</b></p>
<p><b>RTE_ETH_EVENT_FLOW_AGED</b></p>

<p>rte_flow_port_flag</p> <h3>__rte_experimental struct rte_flow_action_handle * rte_flow_action_handle_create (uint16_t port_id, const struct <b>rte_flow_indir_action_conf</b> * conf, const struct <b>rte_flow_action</b> * action, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Create an indirect action object that can be used in flow rules via its handle. The created object handle has single state and configuration across all the flow rules using it.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>conf</i> Action configuration for the indirect action object creation.
<br/>
<i>action</i> Specific configuration of the indirect action object.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>A valid handle in case of success, NULL otherwise and rte_errno is set to one of the error codes defined:</p><ul> <li>(ENODEV) if <i>port_id</i> invalid.</li> <li>(ENOSYS) if underlying device does not support this functionality.</li> <li>(EIO) if underlying device is removed.</li> <li>(EINVAL) if <i>action</i> invalid.</li> <li>(ENOTSUP) if <i>action</i> valid but unsupported.</li>
</ul> <h3>__rte_experimental int rte_flow_action_handle_destroy (uint16_t port_id, struct rte_flow_action_handle * handle, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Destroy indirect action by handle.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>handle</i> Handle for the indirect action object to be destroyed.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p> <ul> <li>(0) if success.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOSYS) if underlying device does not support this functionality.</li> <li>(-EIO) if underlying device is removed.</li> <li>(-ENOENT) if action pointed by <i>action</i> handle was not found.</li> <li>(-EBUSY) if action pointed by <i>action</i> handle still used by some rules rte_errno is also set.</li>
</ul> <h3>__rte_experimental int rte_flow_action_handle_update (uint16_t port_id, struct rte_flow_action_handle * handle, const void * update, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Update in-place the action configuration and / or state pointed by action <i>handle</i> with the configuration provided as <i>update</i> argument. The update of the action configuration effects all flow rules reusing the action via <i>handle</i>. The update general pointer provides the ability of partial updating.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>handle</i> Handle for the indirect action object to be updated.
<br/>
<i>update</i> Update profile specification used to modify the action pointed by handle. <i>update</i> could be with the same type of the immediate action corresponding to the <i>handle</i> argument when creating, or a wrapper structure includes action configuration to be updated and bit fields to indicate the member of fields inside the action to update.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p> <ul> <li>(0) if success.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOSYS) if underlying device does not support this functionality.</li> <li>(-EIO) if underlying device is removed.</li> <li>(-EINVAL) if <i>update</i> invalid.</li> <li>(-ENOTSUP) if <i>update</i> valid but unsupported.</li> <li>(-ENOENT) if indirect action object pointed by <i>handle</i> was not found. rte_errno is also set.</li>
</ul> <h3>__rte_experimental int rte_flow_action_handle_query (uint16_t port_id, const struct rte_flow_action_handle * handle, void * data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Query the direct action by corresponding indirect action object handle.</p>

<p>Retrieve action-specific data such as counters. Data is gathered by special action which may be present/referenced in more than one flow rule definition.</p>

<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_COUNT</b></p>
<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>handle</i> Handle for the action object to query.
<br/>
<i>data</i> Pointer to storage for the associated query data type.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_tunnel_decap_set (uint16_t port_id, struct rte_flow_tunnel * tunnel, struct <b>rte_flow_action</b> ** actions, uint32_t * num_of_actions, struct <b>rte_flow_error</b> * error)</h3>
<p>Allocate an array of actions to be used in rte_flow_create, to implement tunnel-decap-set for the given tunnel. Sample usage: actions vxlan_decap / tunnel-decap-set(tunnel properties) / jump group 0 / end</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>tunnel</i> Tunnel properties.
<br/>
<i>actions</i> Array of actions to be allocated by the PMD. This array should be concatenated with the actions array provided to rte_flow_create.
<br/>
<i>num_of_actions</i> Number of actions allocated.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_tunnel_match (uint16_t port_id, struct rte_flow_tunnel * tunnel, struct <b>rte_flow_item</b> ** items, uint32_t * num_of_items, struct <b>rte_flow_error</b> * error)</h3>
<p>Allocate an array of items to be used in rte_flow_create, to implement tunnel-match for the given tunnel. Sample usage: pattern tunnel-match(tunnel properties) / outer-header-matches / inner-header-matches / end</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>tunnel</i> Tunnel properties.
<br/>
<i>items</i> Array of items to be allocated by the PMD. This array should be concatenated with the items array provided to rte_flow_create.
<br/>
<i>num_of_items</i> Number of items allocated.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental uint64_t rte_flow_restore_info_dynflag (void )</h3>
<p>On reception of a mbuf from HW, a call to <b>rte_flow_get_restore_info()</b> may be required to retrieve some metadata. This function returns the associated mbuf ol_flags.</p>

<p>Note: the dynamic flag is registered during a call to <b>rte_eth_rx_metadata_negotiate()</b> with RTE_ETH_RX_METADATA_TUNNEL_ID.</p>

<p><b>Returns</b></p>
<p>The offload flag indicating <b>rte_flow_get_restore_info()</b> must be called.</p> <h3>__rte_experimental int rte_flow_get_restore_info (uint16_t port_id, struct <b>rte_mbuf</b> * m, struct <b>rte_flow_restore_info</b> * info, struct <b>rte_flow_error</b> * error)</h3>
<p>If a mbuf contains the <b>rte_flow_restore_info_dynflag()</b> flag in ol_flags, populate the current packet processing state.</p>

<p>One should negotiate tunnel metadata delivery from the NIC to the HW.</p>
<p><b>See also</b></p>
<p><b>rte_eth_rx_metadata_negotiate()</b></p>
<p><b>RTE_ETH_RX_METADATA_TUNNEL_ID</b></p> <p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>m</i> Mbuf struct.
<br/>
<i>info</i> Restore information. Upon success contains the HW state.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_tunnel_action_decap_release (uint16_t port_id, struct <b>rte_flow_action</b> * actions, uint32_t num_of_actions, struct <b>rte_flow_error</b> * error)</h3>
<p>Release the action array as allocated by rte_flow_tunnel_decap_set.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>actions</i> Array of actions to be released.
<br/>
<i>num_of_actions</i> Number of elements in actions array.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_tunnel_item_release (uint16_t port_id, struct <b>rte_flow_item</b> * items, uint32_t num_of_items, struct <b>rte_flow_error</b> * error)</h3>
<p>Release the item array as allocated by rte_flow_tunnel_match.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>items</i> Array of items to be released.
<br/>
<i>num_of_items</i> Number of elements in item array.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>int rte_flow_pick_transfer_proxy (uint16_t port_id, uint16_t * proxy_port_id, struct <b>rte_flow_error</b> * error)</h3>
<p>Get a proxy port to manage &quot;transfer&quot; flows.</p>

<p>Managing &quot;transfer&quot; flows requires that the user communicate them via a port which has the privilege to control the embedded switch. For some vendors, all ports in a given switching domain have this privilege. For other vendors, it's only one port.</p>

<p>This API indicates such a privileged port (a &quot;proxy&quot;) for a given port in the same switching domain.</p>

<p><b>Note</b></p>
<p>If the PMD serving port_id doesn't have the corresponding method implemented, the API will return port_id via proxy_port_id.</p>
<p><b>Parameters</b></p>
<p><i>port_id</i> Indicates the port to get a &quot;proxy&quot; for
<br/>
<i>proxy_port_id</i> Indicates the &quot;proxy&quot; port
<br/>
<i>error</i> If not NULL, allows the PMD to provide verbose report in case of error</p>
<p><b>Returns</b></p>
<p>0 on success, a negative error code otherwise</p> <h3>__rte_experimental struct rte_flow_item_flex_handle * rte_flow_flex_item_create (uint16_t port_id, const struct <b>rte_flow_item_flex_conf</b> * conf, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Create the flex item with specified configuration over the Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>conf</i> Item configuration.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>Non-NULL opaque pointer on success, NULL otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_flex_item_release (uint16_t port_id, const struct rte_flow_item_flex_handle * handle, struct <b>rte_flow_error</b> * error)</h3>
<p>Release the flex item on the specified Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>handle</i> Handle of the item existing on the specified device.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_info_get (uint16_t port_id, struct <b>rte_flow_port_info</b> * port_info, struct <b>rte_flow_queue_info</b> * queue_info, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Get information about flow engine resources.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>port_info</i> A pointer to a structure of type <i></i><b>rte_flow_port_info</b><i></i><b> to be filled with the resources information of the port.</b>
<br/>
<i>queue_info</i> A pointer to a structure of type <i></i><b>rte_flow_queue_info</b><i></i><b> to be filled with the asynchronous queues information.</b>
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_configure (uint16_t port_id, const struct <b>rte_flow_port_attr</b> * port_attr, uint16_t nb_queue, const struct <b>rte_flow_queue_attr</b> * queue_attr[], struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Configure the port's flow API engine.</p>

<p>This API can only be invoked before the application starts using the rest of the flow library functions.</p>

<p>The API can be invoked multiple times to change the settings. The port, however, may reject changes and keep the old config.</p>

<p>Parameters in configuration attributes must not exceed numbers of resources returned by the rte_flow_info_get API.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>port_attr</i> Port configuration attributes.
<br/>
<i>nb_queue</i> Number of flow queues to be configured.
<br/>
<i>queue_attr</i> Array that holds attributes for each flow queue. Number of elements is set in port_attr.nb_queues.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental struct rte_flow_pattern_template * rte_flow_pattern_template_create (uint16_t port_id, const struct <b>rte_flow_pattern_template_attr</b> * template_attr, const struct <b>rte_flow_item</b> pattern[], struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Create flow pattern template.</p>

<p>The pattern template defines common matching fields without values. For example, matching on 5 tuple TCP flow, the template will be eth(null) + IPv4(source + dest) + TCP(s_port + d_port), while values for each rule will be set during the flow rule creation. The number and order of items in the template must be the same at the rule creation.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>template_attr</i> Pattern template attributes.
<br/>
<i>pattern</i> Pattern specification (list terminated by the END pattern item). The spec member of an item is not used unless the end member is used.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>Handle on success, NULL otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_pattern_template_destroy (uint16_t port_id, struct rte_flow_pattern_template * pattern_template, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Destroy flow pattern template.</p>

<p>This function may be called only when there are no more tables referencing this template.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>pattern_template</i> Handle of the template to be destroyed.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental struct rte_flow_actions_template * rte_flow_actions_template_create (uint16_t port_id, const struct <b>rte_flow_actions_template_attr</b> * template_attr, const struct <b>rte_flow_action</b> actions[], const struct <b>rte_flow_action</b> masks[], struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Create flow actions template.</p>

<p>The actions template holds a list of action types without values. For example, the template to change TCP ports is TCP(s_port + d_port), while values for each rule will be set during the flow rule creation. The number and order of actions in the template must be the same at the rule creation.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>template_attr</i> Template attributes.
<br/>
<i>actions</i> Associated actions (list terminated by the END action). The spec member is only used if masks spec is non-zero.
<br/>
<i>masks</i> List of actions that marks which of the action's member is constant. A mask has the same format as the corresponding action. If the action field in masks is not 0, the corresponding value in an action from actions will be the part of the template and used in all flow rules. The order of actions in masks is the same as in actions. In case of indirect actions present in actions, the actual action type should be present in mask.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>Handle on success, NULL otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_actions_template_destroy (uint16_t port_id, struct rte_flow_actions_template * actions_template, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Destroy flow actions template.</p>

<p>This function may be called only when there are no more tables referencing this template.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>actions_template</i> Handle to the template to be destroyed.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental bool rte_flow_template_table_resizable (<b>__rte_unused</b> uint16_t port_id, const struct <b>rte_flow_template_table_attr</b> * tbl_attr)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Query whether a table can be resized.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>tbl_attr</i> Template table.</p>
<p><b>Returns</b></p>
<p>True if the table can be resized.</p> <h3>__rte_experimental struct rte_flow_template_table * rte_flow_template_table_create (uint16_t port_id, const struct <b>rte_flow_template_table_attr</b> * table_attr, struct rte_flow_pattern_template * pattern_templates[], uint8_t nb_pattern_templates, struct rte_flow_actions_template * actions_templates[], uint8_t nb_actions_templates, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Create flow template table.</p>

<p>A template table consists of multiple pattern templates and actions templates associated with a single set of rule attributes (group ID, priority and traffic direction).</p>

<p>Each rule is free to use any combination of pattern and actions templates and specify particular values for items and actions it would like to change.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>table_attr</i> Template table attributes.
<br/>
<i>pattern_templates</i> Array of pattern templates to be used in this table.
<br/>
<i>nb_pattern_templates</i> The number of pattern templates in the pattern_templates array.
<br/>
<i>actions_templates</i> Array of actions templates to be used in this table.
<br/>
<i>nb_actions_templates</i> The number of actions templates in the actions_templates array.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>Handle on success, NULL otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_template_table_destroy (uint16_t port_id, struct rte_flow_template_table * template_table, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Destroy flow template table.</p>

<p>This function may be called only when there are no more flow rules referencing this table.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>template_table</i> Handle to the table to be destroyed.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_group_set_miss_actions (uint16_t port_id, uint32_t group_id, const struct rte_flow_group_attr * attr, const struct <b>rte_flow_action</b> actions[], struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Set group miss actions.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>group_id</i> Identifier of a group to set miss actions for.
<br/>
<i>attr</i> Group attributes.
<br/>
<i>actions</i> List of group miss actions.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental struct rte_flow * rte_flow_async_create (uint16_t port_id, uint32_t queue_id, const struct <b>rte_flow_op_attr</b> * op_attr, struct rte_flow_template_table * template_table, const struct <b>rte_flow_item</b> pattern[], uint8_t pattern_template_index, const struct <b>rte_flow_action</b> actions[], uint8_t actions_template_index, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue rule creation operation.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue used to insert the rule.
<br/>
<i>op_attr</i> Rule creation operation attributes.
<br/>
<i>template_table</i> Template table to select templates from.
<br/>
<i>pattern</i> List of pattern items to be used. The list order should match the order in the pattern template. The spec is the only relevant member of the item that is being used.
<br/>
<i>pattern_template_index</i> Pattern template index in the table.
<br/>
<i>actions</i> List of actions to be used. The list order should match the order in the actions template.
<br/>
<i>actions_template_index</i> Actions template index in the table.
<br/>
<i>user_data</i> The user data that will be returned on the completion events.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>Handle on success, NULL otherwise and rte_errno is set. The rule handle doesn't mean that the rule has been populated. Only completion result indicates that if there was success or failure.</p> <h3>__rte_experimental struct rte_flow * rte_flow_async_create_by_index (uint16_t port_id, uint32_t queue_id, const struct <b>rte_flow_op_attr</b> * op_attr, struct rte_flow_template_table * template_table, uint32_t rule_index, const struct <b>rte_flow_action</b> actions[], uint8_t actions_template_index, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue rule creation operation.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue used to insert the rule.
<br/>
<i>op_attr</i> Rule creation operation attributes.
<br/>
<i>template_table</i> Template table to select templates from.
<br/>
<i>rule_index</i> Rule index in the table.
<br/>
<i>actions</i> List of actions to be used. The list order should match the order in the actions template.
<br/>
<i>actions_template_index</i> Actions template index in the table.
<br/>
<i>user_data</i> The user data that will be returned on the completion events.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>Handle on success, NULL otherwise and rte_errno is set. The rule handle doesn't mean that the rule has been populated. Only completion result indicates that if there was success or failure.</p> <h3>__rte_experimental struct rte_flow * rte_flow_async_create_by_index_with_pattern (uint16_t port_id, uint32_t queue_id, const struct <b>rte_flow_op_attr</b> * op_attr, struct rte_flow_template_table * template_table, uint32_t rule_index, const struct <b>rte_flow_item</b> pattern[], uint8_t pattern_template_index, const struct <b>rte_flow_action</b> actions[], uint8_t actions_template_index, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue rule creation by index with pattern operation. Packets are only matched if there is a rule inserted at the index.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue used to insert the rule.
<br/>
<i>op_attr</i> Rule creation operation attributes.
<br/>
<i>template_table</i> Template table to select templates from.
<br/>
<i>rule_index</i> Rule index in the table. Inserting a rule to already occupied index results in undefined behavior.
<br/>
<i>pattern</i> List of pattern items to be used. The list order should match the order in the pattern template. The spec is the only relevant member of the item that is being used.
<br/>
<i>pattern_template_index</i> Pattern template index in the table.
<br/>
<i>actions</i> List of actions to be used. The list order should match the order in the actions template.
<br/>
<i>actions_template_index</i> Actions template index in the table.
<br/>
<i>user_data</i> The user data that will be returned on the completion events.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>Handle on success, NULL otherwise and rte_errno is set. The rule handle doesn't mean that the rule has been populated. Only completion result indicates that if there was success or failure.</p> <h3>__rte_experimental int rte_flow_async_destroy (uint16_t port_id, uint32_t queue_id, const struct <b>rte_flow_op_attr</b> * op_attr, struct rte_flow * flow, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue rule destruction operation.</p>

<p>This function enqueues a destruction operation on the queue. Application should assume that after calling this function the rule handle is not valid anymore. Completion indicates the full removal of the rule from the HW.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue which is used to destroy the rule. This must match the queue on which the rule was created.
<br/>
<i>op_attr</i> Rule destruction operation attributes.
<br/>
<i>flow</i> Flow handle to be destroyed.
<br/>
<i>user_data</i> The user data that will be returned on the completion events.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_async_actions_update (uint16_t port_id, uint32_t queue_id, const struct <b>rte_flow_op_attr</b> * op_attr, struct rte_flow * flow, const struct <b>rte_flow_action</b> actions[], uint8_t actions_template_index, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue rule update operation.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue used to insert the rule.
<br/>
<i>op_attr</i> Rule creation operation attributes.
<br/>
<i>flow</i> Flow rule to be updated.
<br/>
<i>actions</i> List of actions to be used. The list order should match the order in the actions template.
<br/>
<i>actions_template_index</i> Actions template index in the table.
<br/>
<i>user_data</i> The user data that will be returned on the completion events.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_push (uint16_t port_id, uint32_t queue_id, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Push all internally stored rules to the HW. Postponed rules are rules that were inserted with the postpone flag set. Can be used to notify the HW about batch of rules prepared by the SW to reduce the number of communications between the HW and SW.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue to be pushed.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_pull (uint16_t port_id, uint32_t queue_id, struct <b>rte_flow_op_result</b> res[], uint16_t n_res, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Pull a rte flow operation. The application must invoke this function in order to complete the flow rule offloading and to retrieve the flow rule operation status.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue which is used to pull the operation.
<br/>
<i>res</i> Array of results that will be set.
<br/>
<i>n_res</i> Maximum number of results that can be returned. This value is equal to the size of the res array.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>Number of results that were pulled, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental struct rte_flow_action_handle * rte_flow_async_action_handle_create (uint16_t port_id, uint32_t queue_id, const struct <b>rte_flow_op_attr</b> * op_attr, const struct <b>rte_flow_indir_action_conf</b> * indir_action_conf, const struct <b>rte_flow_action</b> * action, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue indirect action creation operation.</p>
<p><b>See also</b></p>
<p><b>rte_flow_action_handle_create</b></p>
<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue which is used to create the rule.
<br/>
<i>op_attr</i> Indirect action creation operation attributes.
<br/>
<i>indir_action_conf</i> Action configuration for the indirect action object creation.
<br/>
<i>action</i> Specific configuration of the indirect action object.
<br/>
<i>user_data</i> The user data that will be returned on the completion events.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>A valid handle in case of success, NULL otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_async_action_handle_destroy (uint16_t port_id, uint32_t queue_id, const struct <b>rte_flow_op_attr</b> * op_attr, struct rte_flow_action_handle * action_handle, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue indirect action destruction operation. The destroy queue must be the same as the queue on which the action was created.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue which is used to destroy the rule.
<br/>
<i>op_attr</i> Indirect action destruction operation attributes.
<br/>
<i>action_handle</i> Handle for the indirect action object to be destroyed.
<br/>
<i>user_data</i> The user data that will be returned on the completion events.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_async_action_handle_update (uint16_t port_id, uint32_t queue_id, const struct <b>rte_flow_op_attr</b> * op_attr, struct rte_flow_action_handle * action_handle, const void * update, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue indirect action update operation.</p>
<p><b>See also</b></p>
<p><b>rte_flow_action_handle_create</b></p>
<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue which is used to update the rule.
<br/>
<i>op_attr</i> Indirect action update operation attributes.
<br/>
<i>action_handle</i> Handle for the indirect action object to be updated.
<br/>
<i>update</i> Update profile specification used to modify the action pointed by handle. <i>update</i> could be with the same type of the immediate action corresponding to the <i>handle</i> argument when creating, or a wrapper structure includes action configuration to be updated and bit fields to indicate the member of fields inside the action to update.
<br/>
<i>user_data</i> The user data that will be returned on the completion events.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_async_action_handle_query (uint16_t port_id, uint32_t queue_id, const struct <b>rte_flow_op_attr</b> * op_attr, const struct rte_flow_action_handle * action_handle, void * data, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue indirect action query operation.</p>

<p>Retrieve action-specific data such as counters. Data is gathered by special action which may be present/referenced in more than one flow rule definition. Data will be available only when completion event returns.</p>

<p><b>See also</b></p>
<p><b>rte_flow_async_action_handle_query</b></p>
<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue which is used to query the action.
<br/>
<i>op_attr</i> Indirect action update operation attributes.
<br/>
<i>action_handle</i> Handle for the action object to query.
<br/>
<i>data</i> Pointer to storage for the associated query data type. The out data will be available only when completion event returns from rte_flow_pull.
<br/>
<i>user_data</i> The user data that will be returned on the completion events.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p> <h3>__rte_experimental int rte_flow_action_handle_query_update (uint16_t port_id, struct rte_flow_action_handle * handle, const void * update, void * query, enum <b>rte_flow_query_update_mode</b> mode, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Query and/or update indirect flow action. If both query and update not NULL, the function atomically queries and updates indirect action. Query and update are carried in order specified in the mode parameter. If ether query or update is NULL, the function executes complementing operation.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>handle</i> Handle for the indirect action object to be updated.
<br/>
<i>update</i> If not NULL, update profile specification used to modify the action pointed by handle.
<br/>
<i>query</i> If not NULL pointer to storage for the associated query data type.
<br/>
<i>mode</i> Operational mode.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p><ul> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOTSUP) if underlying device does not support this functionality.</li> <li>(-EINVAL) if <i>handle</i> or <i>mode</i> invalid or both <i>query</i> and <i>update</i> are NULL.</li>
</ul> <h3>__rte_experimental int rte_flow_async_action_handle_query_update (uint16_t port_id, uint32_t queue_id, const struct <b>rte_flow_op_attr</b> * attr, struct rte_flow_action_handle * handle, const void * update, void * query, enum <b>rte_flow_query_update_mode</b> mode, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue async indirect flow action query and/or update</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue which is used to update the rule.
<br/>
<i>attr</i> Indirect action update operation attributes.
<br/>
<i>handle</i> Handle for the indirect action object to be updated.
<br/>
<i>update</i> If not NULL, update profile specification used to modify the action pointed by handle.
<br/>
<i>query</i> If not NULL, pointer to storage for the associated query data type. Query result returned on async completion event.
<br/>
<i>mode</i> Operational mode.
<br/>
<i>user_data</i> The user data that will be returned on async completion event.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set.</p><ul> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOTSUP) if underlying device does not support this functionality.</li> <li>(-EINVAL) if <i>handle</i> or <i>mode</i> invalid or both <i>update</i> and <i>query</i> are NULL.</li>
</ul> <h3>__rte_experimental struct rte_flow_action_list_handle * rte_flow_action_list_handle_create (uint16_t port_id, const struct <b>rte_flow_indir_action_conf</b> * conf, const struct <b>rte_flow_action</b> * actions, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Create an indirect flow action object from flow actions list. The object is identified by a unique handle. The handle has single state and configuration across all the flow rules using it.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>conf</i> Action configuration for the indirect action list creation.
<br/>
<i>actions</i> Specific configuration of the indirect action lists.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>A valid handle in case of success, NULL otherwise and rte_errno is set to one of the error codes defined:</p><ul> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOSYS) if underlying device does not support this functionality.</li> <li>(-EIO) if underlying device is removed.</li> <li>(-EINVAL) if <i>actions</i> list invalid.</li> <li>(-ENOTSUP) if <i>action</i> list element valid but unsupported.</li>
</ul> <h3>__rte_experimental struct rte_flow_action_list_handle * rte_flow_async_action_list_handle_create (uint16_t port_id, uint32_t queue_id, const struct <b>rte_flow_op_attr</b> * attr, const struct <b>rte_flow_indir_action_conf</b> * conf, const struct <b>rte_flow_action</b> * actions, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Async function call to create an indirect flow action object from flow actions list. The object is identified by a unique handle. The handle has single state and configuration across all the flow rules using it.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>queue_id</i> Flow queue which is used to update the rule.
<br/>
<i>attr</i> Indirect action update operation attributes.
<br/>
<i>conf</i> Action configuration for the indirect action list creation.
<br/>
<i>actions</i> Specific configuration of the indirect action list.
<br/>
<i>user_data</i> The user data that will be returned on async completion event.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p>
<p>A valid handle in case of success, NULL otherwise and rte_errno is set to one of the error codes defined:</p><ul> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOSYS) if underlying device does not support this functionality.</li> <li>(-EIO) if underlying device is removed.</li> <li>(-EINVAL) if <i>actions</i> list invalid.</li> <li>(-ENOTSUP) if <i>action</i> list element valid but unsupported.</li>
</ul> <h3>__rte_experimental int rte_flow_action_list_handle_destroy (uint16_t port_id, struct rte_flow_action_list_handle * handle, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Destroy indirect actions list by handle.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>handle</i> Handle for the indirect actions list to be destroyed.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p> <ul> <li>(0) if success.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOSYS) if underlying device does not support this functionality.</li> <li>(-EIO) if underlying device is removed.</li> <li>(-ENOENT) if actions list pointed by <i>action</i> handle was not found.</li> <li>(-EBUSY) if actions list pointed by <i>action</i> handle still used</li>
</ul> <h3>__rte_experimental int rte_flow_async_action_list_handle_destroy (uint16_t port_id, uint32_t queue_id, const struct <b>rte_flow_op_attr</b> * op_attr, struct rte_flow_action_list_handle * handle, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue indirect action list destruction operation. The destroy queue must be the same as the queue on which the action was created.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue which is used to destroy the rule.
<br/>
<i>op_attr</i> Indirect action destruction operation attributes.
<br/>
<i>handle</i> Handle for the indirect action object to be destroyed.
<br/>
<i>user_data</i> The user data that will be returned on the completion events.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p> <ul> <li>(0) if success.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOSYS) if underlying device does not support this functionality.</li> <li>(-EIO) if underlying device is removed.</li> <li>(-ENOENT) if actions list pointed by <i>action</i> handle was not found.</li> <li>(-EBUSY) if actions list pointed by <i>action</i> handle still used</li>
</ul> <h3>__rte_experimental int rte_flow_action_list_handle_query_update (uint16_t port_id, const struct rte_flow_action_list_handle * handle, const void ** update, void ** query, enum <b>rte_flow_query_update_mode</b> mode, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Query and/or update indirect flow actions list. If both query and update not NULL, the function atomically queries and updates indirect action. Query and update are carried in order specified in the mode parameter. If ether query or update is NULL, the function executes complementing operation.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>handle</i> Handle for the indirect actions list object to be updated.
<br/>
<i>update</i> If the action list handle was created from n actions A1 / A2 ... An / END non-NULL update parameter is an array [U1, U2, ... Un] where Ui points to Ai update context or NULL if Ai should not be updated.
<br/>
<i>query</i> If the action list handle was created from n actions A1 / A2 ... An / END non-NULL query parameter is an array [Q1, Q2, ... Qn] where Qi points to Ai query context or NULL if Ai should not be queried.
<br/>
<i>mode</i> Operational mode.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>(0) if success.</dd>
</dl> <ul> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOTSUP) if underlying device does not support this functionality.</li> <li>(-EINVAL) if <i>handle</i> or <i>mode</i> invalid or both <i>query</i> and <i>update</i> are NULL.</li>
</ul> <h3>__rte_experimental int rte_flow_async_action_list_handle_query_update (uint16_t port_id, uint32_t queue_id, const struct <b>rte_flow_op_attr</b> * attr, const struct rte_flow_action_list_handle * handle, const void ** update, void ** query, enum <b>rte_flow_query_update_mode</b> mode, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue async indirect flow actions list query and/or update If both query and update not NULL, the function atomically queries and updates indirect action. Query and update are carried in order specified in the mode parameter. If ether query or update is NULL, the function executes complementing operation.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue_id</i> Flow queue which is used to update the rule.
<br/>
<i>attr</i> Indirect action update operation attributes.
<br/>
<i>handle</i> Handle for the indirect actions list object to be updated.
<br/>
<i>update</i> If the action list handle was created from n actions A1 / A2 ... An / END non-NULL update parameter is an array [U1, U2, ... Un] where Ui points to Ai update context or NULL if Ai should not be updated.
<br/>
<i>query</i> If the action list handle was created from n actions A1 / A2 ... An / END non-NULL query parameter is an array [Q1, Q2, ... Qn] where Qi points to Ai query context or NULL if Ai should not be queried. Query result returned on async completion event.
<br/>
<i>mode</i> Operational mode.
<br/>
<i>user_data</i> The user data that will be returned on async completion event.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>(0) if success.</dd>
</dl> <ul> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOTSUP) if underlying device does not support this functionality.</li> <li>(-EINVAL) if <i>handle</i> or <i>mode</i> invalid or both <i>update</i> and <i>query</i> are NULL.</li>
</ul> <h3>__rte_experimental int rte_flow_calc_table_hash (uint16_t port_id, const struct rte_flow_template_table * table, const struct <b>rte_flow_item</b> pattern[], uint8_t pattern_template_index, uint32_t * hash, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Calculate the hash for a given pattern in a given table as calculated by the HW.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>table</i> The table the SW wishes to simulate.
<br/>
<i>pattern</i> The values to be used in the hash calculation.
<br/>
<i>pattern_template_index</i> The pattern index in the table to be used for the calculation.
<br/>
<i>hash</i> Used to return the calculated hash.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p> <ul> <li>(0) if success.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOTSUP) if underlying device does not support this functionality.</li>
</ul> <h3>__rte_experimental int rte_flow_calc_encap_hash (uint16_t port_id, const struct <b>rte_flow_item</b> pattern[], enum <b>rte_flow_encap_hash_field</b> dest_field, uint8_t hash_len, uint8_t * hash, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Simulate HW hash calculation that is done when an encap action is being used. This hash can be stored in tunnel outer header to improve packet distribution.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>pattern</i> The values to be used in the hash calculation.
<br/>
<i>dest_field</i> Type of destination field for hash calculation.
<br/>
<i>hash_len</i> The length of the hash pointer in bytes. Should be according to dest_field.
<br/>
<i>hash</i> Used to return the calculated hash. It will be written in network order, so hash[0] is the MSB. The number of bytes is based on the destination field type.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p> <ul> <li>(0) if success.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOTSUP) if underlying device does not support this functionality.</li> <li>(-EINVAL) if <i>pattern</i> doesn't hold enough information to calculate the hash or the dest is not supported.</li>
</ul> <h3>__rte_experimental int rte_flow_template_table_resize (uint16_t port_id, struct rte_flow_template_table * table, uint32_t nb_rules, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Update template table for new flow rules capacity.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>table</i> Template table to modify.
<br/>
<i>nb_rules</i> New flow rules capacity.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p> <ul> <li>(0) if success.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOTSUP) if underlying device does not support this functionality.</li> <li>(-EINVAL) if <i>table</i> is not resizable or <i>table</i> resize to <i>nb_rules</i> is not supported or unrecoverable <i>table</i> error.</li>
</ul> <h3>__rte_experimental int rte_flow_async_update_resized (uint16_t port_id, uint32_t queue, const struct <b>rte_flow_op_attr</b> * attr, struct rte_flow * rule, void * user_data, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Update <i>rule</i> for the new <i>table</i> configuration after table resize. Must be called for each <i>rule</i> created before <i>table</i> resize. If called for <i>rule</i> created after <i>table</i> resize returns success.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>queue</i> Flow queue for async operation.
<br/>
<i>attr</i> Async operation attributes.
<br/>
<i>rule</i> Flow rule to update.
<br/>
<i>user_data</i> The user data that will be returned on async completion event.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p> <ul> <li>(0) if success.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOTSUP) if underlying device does not support this functionality.</li> <li>(-EINVAL) if <i>table</i> was not resized. If <i>rule</i> cannot be updated after <i>table</i> resize, unrecoverable <i>table</i> error.</li>
</ul> <h3>__rte_experimental int rte_flow_template_table_resize_complete (uint16_t port_id, struct rte_flow_template_table * table, struct <b>rte_flow_error</b> * error)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Resume normal operational mode after table was resized and table rules were updated for the new table configuration.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier of Ethernet device.
<br/>
<i>table</i> Template table that undergoing resize operation.
<br/>
<i>error</i> Perform verbose error reporting if not NULL. PMDs initialize this structure in case of error only.</p>
<p><b>Returns</b></p> <ul> <li>(0) if success.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOTSUP) if underlying device does not support this functionality.</li> <li>(-EBUSY) if not all <i>table</i> rules were updated.</li> <li>(-EINVAL) if <i>table</i> cannot complete table resize, unrecoverable error.</li>
</ul> <h2>Variable Documentation</h2> <h3>const struct <b>rte_flow_item_quota</b> rte_flow_item_quota_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .state = (enum rte_flow_quota_state)0xff
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_QUOTA</p>
<p>Definition at line <b>755</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_higig2_hdr</b> rte_flow_item_higig2_hdr_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr = {
        .ppt1 = {
            .classification = RTE_BE16(UINT16_MAX),
            .vid = RTE_BE16(0xfff),
        },
    },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_HIGIG2.</p>
<p>Definition at line <b>771</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_any</b> rte_flow_item_any_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .num = 0x00000000,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_ANY.</p>
<p>Definition at line <b>798</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_port_id</b> rte_flow_item_port_id_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .id = 0xffffffff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_PORT_ID.</p>
<p>Definition at line <b>823</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_raw</b> rte_flow_item_raw_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .relative = 1,
    .search = 1,
    .reserved = 0x3fffffff,
    .offset = 0xffffffff,
    .limit = 0xffff,
    .length = 0xffff,
    .pattern = NULL,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_RAW.</p>
<p>Definition at line <b>858</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_eth</b> rte_flow_item_eth_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr.dst_addr.addr_bytes = { 0xff, 0xff, 0xff, 0xff, 0xff, 0xff },
    .hdr.src_addr.addr_bytes = { 0xff, 0xff, 0xff, 0xff, 0xff, 0xff },
    .hdr.ether_type = RTE_BE16(0x0000),
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_ETH.</p>
<p>Definition at line <b>905</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_vlan</b> rte_flow_item_vlan_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr.vlan_tci = RTE_BE16(0x0fff),
    .hdr.eth_proto = RTE_BE16(0x0000),
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_VLAN.</p>
<p>Definition at line <b>946</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_ipv4</b> rte_flow_item_ipv4_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr = {
        .src_addr = RTE_BE32(0xffffffff),
        .dst_addr = RTE_BE32(0xffffffff),
    },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_IPV4.</p>
<p>Definition at line <b>965</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_ipv6</b> rte_flow_item_ipv6_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr = {
        .src_addr = RTE_IPV6_MASK_FULL,
        .dst_addr = RTE_IPV6_MASK_FULL,
    },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_IPV6.</p>
<p>Definition at line <b>1006</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_icmp</b> rte_flow_item_icmp_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr = {
        .icmp_type = 0xff,
        .icmp_code = 0xff,
    },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_ICMP.</p>
<p>Definition at line <b>1037</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_udp</b> rte_flow_item_udp_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr = {
        .src_port = RTE_BE16(0xffff),
        .dst_port = RTE_BE16(0xffff),
    },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_UDP.</p>
<p>Definition at line <b>1056</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_tcp</b> rte_flow_item_tcp_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr = {
        .src_port = RTE_BE16(0xffff),
        .dst_port = RTE_BE16(0xffff),
    },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_TCP.</p>
<p>Definition at line <b>1075</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_sctp</b> rte_flow_item_sctp_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr = {
        .src_port = RTE_BE16(0xffff),
        .dst_port = RTE_BE16(0xffff),
    },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_SCTP.</p>
<p>Definition at line <b>1094</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_vxlan</b> rte_flow_item_vxlan_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr.vni = { 0xff, 0xff, 0xff },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_VXLAN.</p>
<p>Definition at line <b>1130</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_e_tag</b> rte_flow_item_e_tag_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .rsvd_grp_ecid_b = RTE_BE16(0x3fff),
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_E_TAG.</p>
<p>Definition at line <b>1158</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_nvgre</b> rte_flow_item_nvgre_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .tni =  { 0xff, 0xff, 0xff },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_NVGRE.</p>
<p>Definition at line <b>1183</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_mpls</b> rte_flow_item_mpls_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .label_tc_s = { 0xff, 0xff, 0xf0 },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_MPLS.</p>
<p>Definition at line <b>1203</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_gre</b> rte_flow_item_gre_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .protocol = RTE_BE16(0xffff),
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_GRE.</p>
<p>Definition at line <b>1224</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_fuzzy</b> rte_flow_item_fuzzy_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .thresh = 0xffffffff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_FUZZY.</p>
<p>Definition at line <b>1272</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_gtp</b> rte_flow_item_gtp_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr.teid = RTE_BE32(UINT32_MAX),
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_GTP.</p>
<p>Definition at line <b>1306</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_esp</b> rte_flow_item_esp_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr = {
        .spi = RTE_BE32(0xffffffff),
    },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_ESP.</p>
<p>Definition at line <b>1322</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_geneve</b> rte_flow_item_geneve_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .vni =  { 0xff, 0xff, 0xff },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_GENEVE.</p>
<p>Definition at line <b>1347</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_vxlan_gpe</b> rte_flow_item_vxlan_gpe_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr.vni =  { 0xff, 0xff, 0xff },
}</pre>

<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>rte_flow_item_vxlan_mask</b></p>
<p>Default mask for RTE_FLOW_ITEM_TYPE_VXLAN_GPE.</p>
<p>Definition at line <b>1384</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_arp_eth_ipv4</b> rte_flow_item_arp_eth_ipv4_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr.arp_data.arp_sha.addr_bytes = { 0xff, 0xff, 0xff, 0xff, 0xff, 0xff },
    .hdr.arp_data.arp_sip = RTE_BE32(UINT32_MAX),
    .hdr.arp_data.arp_tha.addr_bytes = { 0xff, 0xff, 0xff, 0xff, 0xff, 0xff },
    .hdr.arp_data.arp_tip = RTE_BE32(UINT32_MAX),
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_ARP_ETH_IPV4.</p>
<p>Definition at line <b>1418</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_ipv6_ext</b> rte_flow_item_ipv6_ext_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .next_hdr = 0xff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_IPV6_EXT.</p>
<p>Definition at line <b>1443</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_icmp6</b> rte_flow_item_icmp6_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .type = 0xff,
    .code = 0xff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_ICMP6.</p>
<p>Definition at line <b>1475</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_icmp6_nd_ns</b> rte_flow_item_icmp6_nd_ns_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .target_addr = RTE_IPV6_MASK_FULL,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_ICMP6_ND_NS.</p>
<p>Definition at line <b>1507</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_icmp6_nd_na</b> rte_flow_item_icmp6_nd_na_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .target_addr = RTE_IPV6_MASK_FULL,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_ICMP6_ND_NA.</p>
<p>Definition at line <b>1532</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_icmp6_nd_opt</b> rte_flow_item_icmp6_nd_opt_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .type = 0xff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT.</p>
<p>Definition at line <b>1556</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_icmp6_nd_opt_sla_eth</b> rte_flow_item_icmp6_nd_opt_sla_eth_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .sla.addr_bytes = { 0xff, 0xff, 0xff, 0xff, 0xff, 0xff },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT_SLA_ETH.</p>
<p>Definition at line <b>1581</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_icmp6_nd_opt_tla_eth</b> rte_flow_item_icmp6_nd_opt_tla_eth_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .tla.addr_bytes = { 0xff, 0xff, 0xff, 0xff, 0xff, 0xff },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT_TLA_ETH.</p>
<p>Definition at line <b>1606</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_meta</b> rte_flow_item_meta_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .data = UINT32_MAX,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_META.</p>
<p>Definition at line <b>1628</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_gtp_psc</b> rte_flow_item_gtp_psc_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr.qfi = 0x3f,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_GTP_PSC.</p>
<p>Definition at line <b>1645</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_pppoe_proto_id</b> rte_flow_item_pppoe_proto_id_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .proto_id = RTE_BE16(0xffff),
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_PPPOE_PROTO_ID.</p>
<p>Definition at line <b>1684</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_tag</b> rte_flow_item_tag_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .data = 0xffffffff,
    .index = 0xff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_TAG.</p>
<p>Definition at line <b>1704</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_l2tpv3oip</b> rte_flow_item_l2tpv3oip_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .session_id = RTE_BE32(UINT32_MAX),
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_L2TPV3OIP.</p>
<p>Definition at line <b>1721</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_mark</b> rte_flow_item_mark_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .id = 0xffffffff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_MARK.</p>
<p>Definition at line <b>1751</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_nsh</b> rte_flow_item_nsh_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .mdtype = 0xf,
    .next_proto = 0xff,
    .spi = 0xffffff,
    .sindex = 0xff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_NSH.</p>
<p>Definition at line <b>1779</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_igmp</b> rte_flow_item_igmp_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .group_addr = 0xffffffff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_IGMP.</p>
<p>Definition at line <b>1804</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_ah</b> rte_flow_item_ah_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .spi = 0xffffffff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_AH.</p>
<p>Definition at line <b>1827</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_pfcp</b> rte_flow_item_pfcp_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .s_field = 0x01,
    .seid = RTE_BE64(UINT64_C(0xffffffffffffffff)),
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_PFCP.</p>
<p>Definition at line <b>1849</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_ecpri</b> rte_flow_item_ecpri_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr = {
        .common = {
            .u32 = 0x0,
        },
    },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_ECPRI.</p>
<p>Definition at line <b>1869</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_geneve_opt</b> rte_flow_item_geneve_opt_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .option_type = 0xff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_GENEVE_OPT.</p>
<p>Definition at line <b>1893</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_conntrack</b> rte_flow_item_conntrack_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .flags = 0xffffffff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_CONNTRACK.</p>
<p>Definition at line <b>1984</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_ethdev</b> rte_flow_item_ethdev_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .port_id = 0xffff,
}</pre>

<p>Default mask for items based on struct <b>rte_flow_item_ethdev</b></p>
<p>Definition at line <b>2000</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_l2tpv2</b> rte_flow_item_l2tpv2_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    
    .hdr = {
        .common = {
            .flags_version = RTE_BE16(0xcb0f),
        },
    },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_L2TPV2.</p>
<p>Definition at line <b>2019</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_ppp</b> rte_flow_item_ppp_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr = {
        .addr = 0xff,
        .ctrl = 0xff,
        .proto_id = RTE_BE16(0xffff),
    }
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_PPP.</p>
<p>Definition at line <b>2047</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_ib_bth</b> rte_flow_item_ib_bth_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .hdr = {
        .opcode = 0xff,
        .dst_qp =  { 0xff, 0xff, 0xff },
    },
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_IB_BTH.</p>
<p>Definition at line <b>2067</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_random</b> rte_flow_item_random_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .value = UINT32_MAX,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_RANDOM.</p>
<p>Definition at line <b>2089</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_meter_color</b> rte_flow_item_meter_color_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .color = RTE_COLORS,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_METER_COLOR.</p>
<p>Definition at line <b>2316</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_aggr_affinity</b> rte_flow_item_aggr_affinity_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .affinity = 0xff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_AGGR_AFFINITY.</p>
<p>Definition at line <b>2342</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_tx_queue</b> rte_flow_item_tx_queue_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .tx_queue = 0xffff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TX_QUEUE.</p>
<p>Definition at line <b>2361</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_item_ptype</b> rte_flow_item_ptype_mask [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    .packet_type = 0xffffffff,
}</pre>

<p>Default mask for RTE_FLOW_ITEM_TYPE_PTYPE.</p>
<p>Definition at line <b>2378</b> of file <b>rte_flow.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

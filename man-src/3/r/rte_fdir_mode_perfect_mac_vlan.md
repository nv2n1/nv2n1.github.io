---
title: "RTE_FDIR_MODE_PERFECT_MAC_VLAN(3)"
name: "rte_fdir_mode_perfect_mac_vlan"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_fdir_mode_perfect_mac_vlan/"
description: "rte_eth_ctrl.h"
---

<p>rte_eth_ctrl.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_ether.h&gt;
#include 'rte_flow.h'
#include 'rte_ethdev.h'</code></pre><h3>Data Structures</h3><p>struct rte_eth_ntuple_filter struct rte_eth_input_set_conf struct rte_eth_l2_flow struct rte_eth_ipv4_flow struct rte_eth_udpv4_flow struct rte_eth_tcpv4_flow struct rte_eth_sctpv4_flow struct rte_eth_ipv6_flow struct rte_eth_udpv6_flow struct rte_eth_tcpv6_flow struct rte_eth_sctpv6_flow struct rte_eth_mac_vlan_flow struct rte_eth_tunnel_flow union rte_eth_fdir_flow struct rte_eth_fdir_flow_ext struct rte_eth_fdir_input struct rte_eth_fdir_action struct rte_eth_fdir_filter struct rte_eth_fdir_masks struct rte_eth_flex_payload_cfg struct rte_eth_fdir_flex_mask struct rte_eth_fdir_flex_conf struct rte_eth_fdir_info struct rte_eth_fdir_stats</p><h3>Macros</h3><pre><code>#define RTE_NTUPLE_FLAGS_DST_IP 0x0001
#define RTE_NTUPLE_FLAGS_SRC_IP 0x0002
#define RTE_NTUPLE_FLAGS_DST_PORT 0x0004
#define RTE_NTUPLE_FLAGS_SRC_PORT 0x0008
#define RTE_NTUPLE_FLAGS_PROTO 0x0010
#define RTE_NTUPLE_FLAGS_TCP_FLAG 0x0020
#define RTE_NTUPLE_TCP_FLAGS_MASK 0x3F
#define RTE_ETH_FDIR_MAX_FLEXLEN 16
#define RTE_ETH_INSET_SIZE_MAX 128</code></pre><h3>Enumerations</h3><p>enum rte_eth_input_set_field enum rte_filter_input_set_op { } enum rte_eth_fdir_tunnel_type enum rte_eth_fdir_behavior enum rte_eth_fdir_status { RTE_ETH_FDIR_NO_REPORT_STATUS = 0, RTE_ETH_FDIR_REPORT_ID, RTE_ETH_FDIR_REPORT_ID_FLEX_4, RTE_ETH_FDIR_REPORT_FLEX_8 } enum rte_eth_payload_type enum rte_fdir_mode { RTE_FDIR_MODE_NONE = 0, RTE_FDIR_MODE_SIGNATURE, RTE_FDIR_MODE_PERFECT, RTE_FDIR_MODE_PERFECT_MAC_VLAN, RTE_FDIR_MODE_PERFECT_TUNNEL }</p><h2>Detailed Description</h2>
<p><b>Deprecated</b></p>
<p>Please use rte_flow API instead of this legacy one.</p>
<p>Ethernet device features and related data structures used by control APIs should be defined in this file.</p>
<p>Definition in file <b>rte_eth_ctrl.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_NTUPLE_FLAGS_DST_IP 0x0001</h3>
<p>Define all structures for ntuple Filter type. If set, dst_ip is part of ntuple</p>
<p>Definition at line <b>26</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>#define RTE_NTUPLE_FLAGS_SRC_IP 0x0002</h3>
<p>If set, src_ip is part of ntuple</p>
<p>Definition at line <b>27</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>#define RTE_NTUPLE_FLAGS_DST_PORT 0x0004</h3>
<p>If set, dst_port is part of ntuple</p>
<p>Definition at line <b>28</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>#define RTE_NTUPLE_FLAGS_SRC_PORT 0x0008</h3>
<p>If set, src_port is part of ntuple</p>
<p>Definition at line <b>29</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>#define RTE_NTUPLE_FLAGS_PROTO 0x0010</h3>
<p>If set, protocol is part of ntuple</p>
<p>Definition at line <b>30</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>#define RTE_NTUPLE_FLAGS_TCP_FLAG 0x0020</h3>
<p>If set, tcp flag is involved</p>
<p>Definition at line <b>31</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>#define RTE_NTUPLE_TCP_FLAGS_MASK 0x3F</h3>
<p>TCP flags filter can match.</p>
<p>Definition at line <b>44</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>#define RTE_ETH_FDIR_MAX_FLEXLEN 16</h3>
<p>Max length of flexbytes.</p>
<p>Definition at line <b>71</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>#define RTE_ETH_INSET_SIZE_MAX 128</h3>
<p>Max length of input set.</p>
<p>Definition at line <b>72</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_eth_input_set_field</b></h3>
<p>Input set fields for Flow Director and Hash filters</p>
<p>Definition at line <b>77</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>enum <b>rte_filter_input_set_op</b></h3>
<p>Filters input set operations</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_INPUT_SET_SELECT </i></b></dt> 
<dd>select input set</dd> 
<dt><b><i>RTE_ETH_INPUT_SET_ADD </i></b></dt> 
<dd>add input set entry</dd>
</dl>
<p>Definition at line <b>133</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>enum <b>rte_eth_fdir_tunnel_type</b></h3>
<p>Tunnel type for flow director.</p>
<p>Definition at line <b>247</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>enum <b>rte_eth_fdir_behavior</b></h3>
<p>Behavior will be taken if FDIR match</p>
<p>Definition at line <b>307</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>enum <b>rte_eth_fdir_status</b></h3>
<p>Flow director report status It defines what will be reported if FDIR entry is matched.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ETH_FDIR_NO_REPORT_STATUS </i></b></dt> 
<dd>Report nothing.</dd> 
<dt><b><i>RTE_ETH_FDIR_REPORT_ID </i></b></dt> 
<dd>Only report FD ID.</dd> 
<dt><b><i>RTE_ETH_FDIR_REPORT_ID_FLEX_4 </i></b></dt> 
<dd>Report FD ID and 4 flex bytes.</dd> 
<dt><b><i>RTE_ETH_FDIR_REPORT_FLEX_8 </i></b></dt> 
<dd>Report 8 flex bytes.</dd>
</dl>
<p>Definition at line <b>317</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>enum <b>rte_eth_payload_type</b></h3>
<p>Payload type</p>
<p>Definition at line <b>373</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>enum <b>rte_fdir_mode</b></h3>
<p>Flow Director setting modes: none, signature or perfect.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FDIR_MODE_NONE </i></b></dt> 
<dd>Disable FDIR support.</dd> 
<dt><b><i>RTE_FDIR_MODE_SIGNATURE </i></b></dt> 
<dd>Enable FDIR signature filter mode.</dd> 
<dt><b><i>RTE_FDIR_MODE_PERFECT </i></b></dt> 
<dd>Enable FDIR perfect filter mode.</dd> 
<dt><b><i>RTE_FDIR_MODE_PERFECT_MAC_VLAN </i></b></dt> 
<dd>Enable FDIR filter mode - MAC VLAN.</dd> 
<dt><b><i>RTE_FDIR_MODE_PERFECT_TUNNEL </i></b></dt> 
<dd>Enable FDIR filter mode - tunnel.</dd>
</dl>
<p>Definition at line <b>421</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "RTE_PMD_I40E_RSS_QUEUE_REGION_USER_PRIORITY_SET(3)"
name: "rte_pmd_i40e_rss_queue_region_user_priority_set"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_i40e_rss_queue_region_user_priority_set/"
description: "rte_pmd_i40e.h"
---

<p>rte_pmd_i40e.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compat.h&gt;
#include &lt;rte_ethdev.h&gt;
#include &lt;rte_ether.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pmd_i40e_mb_event_param struct rte_pmd_i40e_ddp_version struct rte_pmd_i40e_ddp_device_id struct rte_pmd_i40e_profile_info struct rte_pmd_i40e_profile_list struct rte_pmd_i40e_proto_info struct rte_pmd_i40e_ptype_info struct rte_pmd_i40e_queue_region_conf struct rte_pmd_i40e_pkt_template_action struct rte_pmd_i40e_pkt_template_input struct rte_pmd_i40e_pkt_template_conf</p><h3>Macros</h3><pre><code>#define RTE_PMD_I40E_PTYPE_USER_DEFINE_MASK 0x80000000</code></pre><h3>Enumerations</h3><p>enum rte_pmd_i40e_mb_event_rsp { RTE_PMD_I40E_MB_EVENT_NOOP_ACK, RTE_PMD_I40E_MB_EVENT_NOOP_NACK, RTE_PMD_I40E_MB_EVENT_PROCEED, RTE_PMD_I40E_MB_EVENT_MAX } enum rte_pmd_i40e_package_op { } enum rte_pmd_i40e_package_info enum rte_pmd_i40e_queue_region_op { } enum rte_pmd_i40e_pkt_template_behavior enum rte_pmd_i40e_pkt_template_status { RTE_PMD_I40E_PKT_TEMPLATE_NO_REPORT_STATUS, RTE_PMD_I40E_PKT_TEMPLATE_REPORT_ID, RTE_PMD_I40E_PKT_TEMPLATE_REPORT_ID_FLEX_4, RTE_PMD_I40E_PKT_TEMPLATE_REPORT_FLEX_8 }</p><h3>Functions</h3><pre><code>int rte_pmd_i40e_flow_add_del_packet_template (uint16_t port, const struct rte_pmd_i40e_pkt_template_conf *conf, uint8_t add)
int rte_pmd_i40e_ping_vfs (uint16_t port, uint16_t vf)
int rte_pmd_i40e_set_vf_mac_anti_spoof (uint16_t port, uint16_t vf_id, uint8_t on)
int rte_pmd_i40e_set_vf_vlan_anti_spoof (uint16_t port, uint16_t vf_id, uint8_t on)
int rte_pmd_i40e_set_tx_loopback (uint16_t port, uint8_t on)
int rte_pmd_i40e_set_vf_unicast_promisc (uint16_t port, uint16_t vf_id, uint8_t on)
int rte_pmd_i40e_set_vf_multicast_promisc (uint16_t port, uint16_t vf_id, uint8_t on)
int rte_pmd_i40e_set_vf_mac_addr (uint16_t port, uint16_t vf_id, struct rte_ether_addr *mac_addr)
int rte_pmd_i40e_remove_vf_mac_addr (uint16_t port, uint16_t vf_id, struct rte_ether_addr *mac_addr)
int rte_pmd_i40e_set_vf_vlan_stripq (uint16_t port, uint16_t vf, uint8_t on)
int rte_pmd_i40e_set_vf_vlan_insert (uint16_t port, uint16_t vf_id, uint16_t vlan_id)
int rte_pmd_i40e_set_vf_broadcast (uint16_t port, uint16_t vf_id, uint8_t on)
int rte_pmd_i40e_set_vf_vlan_tag (uint16_t port, uint16_t vf_id, uint8_t on)
int rte_pmd_i40e_set_vf_vlan_filter (uint16_t port, uint16_t vlan_id, uint64_t vf_mask, uint8_t on)
int rte_pmd_i40e_get_vf_stats (uint16_t port, uint16_t vf_id, struct rte_eth_stats *stats)
int rte_pmd_i40e_reset_vf_stats (uint16_t port, uint16_t vf_id)
int rte_pmd_i40e_set_vf_max_bw (uint16_t port, uint16_t vf_id, uint32_t bw)
int rte_pmd_i40e_set_vf_tc_bw_alloc (uint16_t port, uint16_t vf_id, uint8_t tc_num, uint8_t *bw_weight)
int rte_pmd_i40e_set_vf_tc_max_bw (uint16_t port, uint16_t vf_id, uint8_t tc_no, uint32_t bw)
int rte_pmd_i40e_set_tc_strict_prio (uint16_t port, uint8_t tc_map)
int rte_pmd_i40e_process_ddp_package (uint16_t port, uint8_t *buff, uint32_t size, enum rte_pmd_i40e_package_op op)
int rte_pmd_i40e_get_ddp_info (uint8_t *pkg, uint32_t pkg_size, uint8_t *info, uint32_t size, enum rte_pmd_i40e_package_info type)
int rte_pmd_i40e_get_ddp_list (uint16_t port, uint8_t *buff, uint32_t size)
int rte_pmd_i40e_ptype_mapping_update (uint16_t port, struct rte_pmd_i40e_ptype_mapping *mapping_items, uint16_t count, uint8_t exclusive)
int rte_pmd_i40e_ptype_mapping_reset (uint16_t port)
int rte_pmd_i40e_ptype_mapping_get (uint16_t port, struct rte_pmd_i40e_ptype_mapping *mapping_items, uint16_t size, uint16_t *count, uint8_t valid_only)
int rte_pmd_i40e_ptype_mapping_replace (uint16_t port, uint32_t target, uint8_t mask, uint32_t pkt_type)
int rte_pmd_i40e_add_vf_mac_addr (uint16_t port, uint16_t vf_id, struct rte_ether_addr *mac_addr)
int rte_pmd_i40e_flow_type_mapping_update (uint16_t port, struct rte_pmd_i40e_flow_type_mapping *mapping_items, uint16_t count, uint8_t exclusive)
int rte_pmd_i40e_flow_type_mapping_get (uint16_t port, struct rte_pmd_i40e_flow_type_mapping *mapping_items)
int rte_pmd_i40e_flow_type_mapping_reset (uint16_t port)
int rte_pmd_i40e_query_vfid_by_mac (uint16_t port, const struct rte_ether_addr *vf_mac)
int rte_pmd_i40e_rss_queue_region_conf (uint16_t port_id, enum rte_pmd_i40e_queue_region_op op_type, void *arg)
int rte_pmd_i40e_inset_get (uint16_t port, uint8_t pctype, struct rte_pmd_i40e_inset *inset, enum rte_pmd_i40e_inset_type inset_type)
int rte_pmd_i40e_inset_set (uint16_t port, uint8_t pctype, struct rte_pmd_i40e_inset *inset, enum rte_pmd_i40e_inset_type inset_type)
static int rte_pmd_i40e_inset_field_get (uint64_t inset, uint8_t field_idx)
static int rte_pmd_i40e_inset_field_set (uint64_t *inset, uint8_t field_idx)
static int rte_pmd_i40e_inset_field_clear (uint64_t *inset, uint8_t field_idx)
__rte_experimental int rte_pmd_i40e_get_fdir_info (uint16_t port, struct rte_eth_fdir_info *fdir_info)
__rte_experimental int rte_pmd_i40e_get_fdir_stats (uint16_t port, struct rte_eth_fdir_stats *fdir_stat)
__rte_experimental int rte_pmd_i40e_set_gre_key_len (uint16_t port, uint8_t len)
__rte_experimental int rte_pmd_i40e_set_switch_dev (uint16_t port_id, struct rte_eth_dev *switch_dev)
__rte_experimental int rte_pmd_i40e_set_pf_src_prune (uint16_t port, uint8_t on)</code></pre><h2>Detailed Description</h2>
<p>i40e PMD specific functions.</p>

<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Definition in file <b>rte_pmd_i40e.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_PMD_I40E_PTYPE_USER_DEFINE_MASK 0x80000000</h3>
<p>ptype mapping table only accept RTE_PTYPE_XXX or &quot;user defined&quot; ptype. A ptype with MSB set will be regarded as a user defined ptype. Below macro help to create a user defined ptype.</p>
<p>Definition at line <b>176</b> of file <b>rte_pmd_i40e.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_pmd_i40e_mb_event_rsp</b></h3>
<p>Response sent back to i40e driver from user app after callback</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_PMD_I40E_MB_EVENT_NOOP_ACK </i></b></dt> 
<dd>skip mbox request and ACK</dd> 
<dt><b><i>RTE_PMD_I40E_MB_EVENT_NOOP_NACK </i></b></dt> 
<dd>skip mbox request and NACK</dd> 
<dt><b><i>RTE_PMD_I40E_MB_EVENT_PROCEED </i></b></dt> 
<dd>proceed with mbox request</dd> 
<dt><b><i>RTE_PMD_I40E_MB_EVENT_MAX </i></b></dt> 
<dd>max value of this enum</dd>
</dl>
<p>Definition at line <b>28</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>enum <b>rte_pmd_i40e_package_op</b></h3>
<p>Option of package processing.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_PMD_I40E_PKG_OP_WR_ADD </i></b></dt> 
<dd>load package and add to info list</dd> 
<dt><b><i>RTE_PMD_I40E_PKG_OP_WR_DEL </i></b></dt> 
<dd>load package and delete from info list</dd> 
<dt><b><i>RTE_PMD_I40E_PKG_OP_WR_ONLY </i></b></dt> 
<dd>load package without modifying info list</dd>
</dl>
<p>Definition at line <b>49</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>enum <b>rte_pmd_i40e_package_info</b></h3>
<p>Types of package information.</p>
<p>Definition at line <b>60</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>enum <b>rte_pmd_i40e_queue_region_op</b></h3>
<p>Option types of queue region.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_PMD_I40E_RSS_QUEUE_REGION_SET </i></b></dt> 
<dd>add queue region set</dd> 
<dt><b><i>RTE_PMD_I40E_RSS_QUEUE_REGION_FLOWTYPE_SET </i></b></dt> 
<dd>add PF region pctype set</dd> 
<dt><b><i>RTE_PMD_I40E_RSS_QUEUE_REGION_USER_PRIORITY_SET </i></b></dt> 
<dd>add queue region user priority set</dd> 
<dt><b><i>RTE_PMD_I40E_RSS_QUEUE_REGION_ALL_FLUSH_ON </i></b></dt> 
<dd>ALL configuration about queue region from up layer at first will only keep in DPDK software stored in driver, only after &quot; FLUSH_ON &quot;, it commit all configuration to HW. Because PMD had to set hardware configuration at a time, so it will record all up layer command at first.</dd> 
<dt><b><i>RTE_PMD_I40E_RSS_QUEUE_REGION_ALL_FLUSH_OFF </i></b></dt> 
<dd>&quot;FLUSH_OFF &quot; is just clean all configuration about queue region just now, and restore all to DPDK i40e driver default config when start up.</dd>
</dl>
<p>Definition at line <b>81</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>enum <b>rte_pmd_i40e_pkt_template_behavior</b></h3>
<p>Behavior will be taken if raw packet template is matched.</p>
<p>Definition at line <b>234</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>enum <b>rte_pmd_i40e_pkt_template_status</b></h3>
<p>Flow director report status It defines what will be reported if raw packet template is matched.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_PMD_I40E_PKT_TEMPLATE_NO_REPORT_STATUS </i></b></dt> 
<dd>report nothing</dd> 
<dt><b><i>RTE_PMD_I40E_PKT_TEMPLATE_REPORT_ID </i></b></dt> 
<dd>only report FD ID</dd> 
<dt><b><i>RTE_PMD_I40E_PKT_TEMPLATE_REPORT_ID_FLEX_4 </i></b></dt> 
<dd>report FD ID and 4 flex bytes</dd> 
<dt><b><i>RTE_PMD_I40E_PKT_TEMPLATE_REPORT_FLEX_8 </i></b></dt> 
<dd>report 8 flex bytes</dd>
</dl>
<p>Definition at line <b>244</b> of file <b>rte_pmd_i40e.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_pmd_i40e_flow_add_del_packet_template (uint16_t port, const struct <b>rte_pmd_i40e_pkt_template_conf</b> * conf, uint8_t add)</h3>
<p>Add or remove raw packet template filter to Flow Director.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>conf</i> Specifies configuration parameters of raw packet template filter.
<br/>
<i>add</i> Specifies an action to be taken - add or remove raw packet template filter.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if <i>conf</i> invalid.</li> <li>(-ENOTSUP) not supported by firmware.</li>
</ul> <h3>int rte_pmd_i40e_ping_vfs (uint16_t port, uint16_t vf)</h3>
<p>Notify VF when PF link status changes.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf</i> VF id.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if <i>vf</i> invalid.</li>
</ul> <h3>int rte_pmd_i40e_set_vf_mac_anti_spoof (uint16_t port, uint16_t vf_id, uint8_t on)</h3>
<p>Enable/Disable VF MAC anti spoofing.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> VF on which to set MAC anti spoofing.
<br/>
<i>on</i> 1 - Enable VFs MAC anti spoofing. 0 - Disable VFs MAC anti spoofing.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_i40e_set_vf_vlan_anti_spoof (uint16_t port, uint16_t vf_id, uint8_t on)</h3>
<p>Enable/Disable VF VLAN anti spoofing.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> VF on which to set VLAN anti spoofing.
<br/>
<i>on</i> 1 - Enable VFs VLAN anti spoofing. 0 - Disable VFs VLAN anti spoofing.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_i40e_set_tx_loopback (uint16_t port, uint8_t on)</h3>
<p>Enable/Disable TX loopback on all the PF and VFs.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>on</i> 1 - Enable TX loopback. 0 - Disable TX loopback.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_i40e_set_vf_unicast_promisc (uint16_t port, uint16_t vf_id, uint8_t on)</h3>
<p>Enable/Disable VF unicast promiscuous mode.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> VF on which to set.
<br/>
<i>on</i> 1 - Enable. 0 - Disable.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_i40e_set_vf_multicast_promisc (uint16_t port, uint16_t vf_id, uint8_t on)</h3>
<p>Enable/Disable VF multicast promiscuous mode.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> VF on which to set.
<br/>
<i>on</i> 1 - Enable. 0 - Disable.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_i40e_set_vf_mac_addr (uint16_t port, uint16_t vf_id, struct rte_ether_addr * mac_addr)</h3>
<p>Set the VF MAC address.</p>

<p>PF should set MAC address before VF initialized, if PF sets the MAC address after VF initialized, new MAC address won't be effective until VF reinitialize.</p>

<p>This will remove all existing MAC filters.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> VF id.
<br/>
<i>mac_addr</i> VF MAC address.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if <i>vf</i> or <i>mac_addr</i> is invalid.</li>
</ul> <h3>int rte_pmd_i40e_remove_vf_mac_addr (uint16_t port, uint16_t vf_id, struct rte_ether_addr * mac_addr)</h3>
<p>Remove the VF MAC address.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> VF id.
<br/>
<i>mac_addr</i> VF MAC address.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if <i>vf</i> or <i>mac_addr</i> is invalid.</li>
</ul> <h3>int rte_pmd_i40e_set_vf_vlan_stripq (uint16_t port, uint16_t vf, uint8_t on)</h3>
<p>Enable/Disable vf vlan strip for all queues in a pool</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf</i> ID specifying VF.
<br/>
<i>on</i> 1 - Enable VF's vlan strip on RX queues. 0 - Disable VF's vlan strip on RX queues.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_i40e_set_vf_vlan_insert (uint16_t port, uint16_t vf_id, uint16_t vlan_id)</h3>
<p>Enable/Disable vf vlan insert</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> ID specifying VF.
<br/>
<i>vlan_id</i> 0 - Disable VF's vlan insert. n - Enable; n is inserted as the vlan id.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_i40e_set_vf_broadcast (uint16_t port, uint16_t vf_id, uint8_t on)</h3>
<p>Enable/Disable vf broadcast mode</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> ID specifying VF.
<br/>
<i>on</i> 0 - Disable broadcast. 1 - Enable broadcast.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_i40e_set_vf_vlan_tag (uint16_t port, uint16_t vf_id, uint8_t on)</h3>
<p>Enable/Disable vf vlan tag</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> ID specifying VF.
<br/>
<i>on</i> 0 - Disable VF's vlan tag. n - Enable VF's vlan tag.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_i40e_set_vf_vlan_filter (uint16_t port, uint16_t vlan_id, uint64_t vf_mask, uint8_t on)</h3>
<p>Enable/Disable VF VLAN filter</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vlan_id</i> ID specifying VLAN
<br/>
<i>vf_mask</i> Mask to filter VF's
<br/>
<i>on</i> 0 - Disable VF's VLAN filter. 1 - Enable VF's VLAN filter.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENOTSUP) not supported by firmware.</li>
</ul> <h3>int rte_pmd_i40e_get_vf_stats (uint16_t port, uint16_t vf_id, struct <b>rte_eth_stats</b> * stats)</h3>
<p>Get VF's statistics</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> VF on which to get.
<br/>
<i>stats</i> A pointer to a structure of type <i></i><b>rte_eth_stats</b><i></i><b> to be filled with the values of device counters for the following set of statistics:</b></p><ul> <li><i>ipackets</i> with the total of successfully received packets.</li> <li><i>opackets</i> with the total of successfully transmitted packets.</li> <li><i>ibytes</i> with the total of successfully received bytes.</li> <li><i>obytes</i> with the total of successfully transmitted bytes.</li> <li><i>ierrors</i> with the total of erroneous received packets.</li> <li><i>oerrors</i> with the total of failed transmitted packets.</li>
</ul> <p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_i40e_reset_vf_stats (uint16_t port, uint16_t vf_id)</h3>
<p>Clear VF's statistics</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> VF on which to get.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_i40e_set_vf_max_bw (uint16_t port, uint16_t vf_id, uint32_t bw)</h3>
<p>Set VF's max bandwidth.</p>

<p>Per VF bandwidth limitation and per TC bandwidth limitation cannot be enabled in parallel. If per TC bandwidth is enabled, this function will disable it.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> ID specifying VF.
<br/>
<i>bw</i> Bandwidth for this VF. The value should be an absolute bandwidth in Mbps. The bandwidth is a L2 bandwidth counting the bytes of ethernet packets. Not count the bytes added by physical layer.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENOTSUP) not supported by firmware.</li>
</ul> <h3>int rte_pmd_i40e_set_vf_tc_bw_alloc (uint16_t port, uint16_t vf_id, uint8_t tc_num, uint8_t * bw_weight)</h3>
<p>Set all the TCs' bandwidth weight on a specific VF.</p>

<p>The bw_weight means the percentage occupied by the TC. It can be taken as the relative min bandwidth setting.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> ID specifying VF.
<br/>
<i>tc_num</i> Number of TCs.
<br/>
<i>bw_weight</i> An array of relative bandwidth weight for all the TCs. The summary of the bw_weight should be 100.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENOTSUP) not supported by firmware.</li>
</ul> <h3>int rte_pmd_i40e_set_vf_tc_max_bw (uint16_t port, uint16_t vf_id, uint8_t tc_no, uint32_t bw)</h3>
<p>Set a specific TC's max bandwidth on a specific VF.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> ID specifying VF.
<br/>
<i>tc_no</i> Number specifying TC.
<br/>
<i>bw</i> Max bandwidth for this TC. The value should be an absolute bandwidth in Mbps. The bandwidth is a L2 bandwidth counting the bytes of ethernet packets. Not count the bytes added by physical layer.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENOTSUP) not supported by firmware.</li>
</ul> <h3>int rte_pmd_i40e_set_tc_strict_prio (uint16_t port, uint8_t tc_map)</h3>
<p>Set some TCs to strict priority mode on a physical port.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>tc_map</i> A bit map for the TCs.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENOTSUP) not supported by firmware.</li>
</ul> <h3>int rte_pmd_i40e_process_ddp_package (uint16_t port, uint8_t * buff, uint32_t size, enum <b>rte_pmd_i40e_package_op</b> op)</h3>
<p>Load/Unload a ddp package</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>buff</i> buffer of package.
<br/>
<i>size</i> size of buffer.
<br/>
<i>op</i> Operation of package processing</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-EEXIST) if profile exists.</li> <li>(-EACCES) if profile does not exist.</li> <li>(-ENOTSUP) if operation not supported.</li>
</ul> <h3>int rte_pmd_i40e_get_ddp_info (uint8_t * pkg, uint32_t pkg_size, uint8_t * info, uint32_t size, enum <b>rte_pmd_i40e_package_info</b> type)</h3>
<p>rte_pmd_i40e_get_ddp_info - Get profile's info</p>
<p><b>Parameters</b></p>
<p><i>pkg</i> buffer of package.
<br/>
<i>pkg_size</i> package buffer size
<br/>
<i>info</i> buffer for response
<br/>
<i>size</i> response buffer size
<br/>
<i>type</i> type of information requested</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if information type not supported by the profile.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_i40e_get_ddp_list (uint16_t port, uint8_t * buff, uint32_t size)</h3>
<p>rte_pmd_i40e_get_ddp_list - Get loaded profile list</p>
<p><b>Parameters</b></p>
<p><i>port</i> port id
<br/>
<i>buff</i> buffer for response
<br/>
<i>size</i> buffer size</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_i40e_ptype_mapping_update (uint16_t port, struct rte_pmd_i40e_ptype_mapping * mapping_items, uint16_t count, uint8_t exclusive)</h3>
<p>Update hardware defined ptype to software defined packet type mapping table.</p>

<p><b>Parameters</b></p>
<p><i>port</i> pointer to port identifier of the device.
<br/>
<i>mapping_items</i> the base address of the mapping items array.
<br/>
<i>count</i> number of mapping items.
<br/>
<i>exclusive</i> the flag indicate different ptype mapping update method. -(0) only overwrite referred PTYPE mapping, keep other PTYPEs mapping unchanged. -(!0) overwrite referred PTYPE mapping, set other PTYPEs maps to PTYPE_UNKNOWN.</p> <h3>int rte_pmd_i40e_ptype_mapping_reset (uint16_t port)</h3>
<p>Reset hardware defined ptype to software defined ptype mapping table to default.</p>

<p><b>Parameters</b></p>
<p><i>port</i> pointer to port identifier of the device</p> <h3>int rte_pmd_i40e_ptype_mapping_get (uint16_t port, struct rte_pmd_i40e_ptype_mapping * mapping_items, uint16_t size, uint16_t * count, uint8_t valid_only)</h3>
<p>Get hardware defined ptype to software defined ptype mapping items.</p>

<p><b>Parameters</b></p>
<p><i>port</i> pointer to port identifier of the device.
<br/>
<i>mapping_items</i> the base address of the array to store returned items.
<br/>
<i>size</i> the size of the input array.
<br/>
<i>count</i> the place to store the number of returned items.
<br/>
<i>valid_only</i> -(0) return full mapping table. -(!0) only return mapping items which packet_type != RTE_PTYPE_UNKNOWN.</p> <h3>int rte_pmd_i40e_ptype_mapping_replace (uint16_t port, uint32_t target, uint8_t mask, uint32_t pkt_type)</h3>
<p>Replace a specific or a group of software defined ptypes with a new one</p>

<p><b>Parameters</b></p>
<p><i>port</i> pointer to port identifier of the device
<br/>
<i>target</i> the packet type to be replaced
<br/>
<i>mask</i> -(0) target represent a specific software defined ptype. -(!0) target is a mask to represent a group of software defined ptypes.
<br/>
<i>pkt_type</i> the new packet type to overwrite</p> <h3>int rte_pmd_i40e_add_vf_mac_addr (uint16_t port, uint16_t vf_id, struct rte_ether_addr * mac_addr)</h3>
<p>Add a VF MAC address.</p>

<p>Add more MAC address for VF. The existing MAC addresses are still effective.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf_id</i> VF id.
<br/>
<i>mac_addr</i> VF MAC address.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if <i>vf</i> or <i>mac_addr</i> is invalid.</li>
</ul> <h3>int rte_pmd_i40e_flow_type_mapping_update (uint16_t port, struct rte_pmd_i40e_flow_type_mapping * mapping_items, uint16_t count, uint8_t exclusive)</h3>
<p>Update hardware defined pctype to software defined flow type mapping table.</p>

<p><b>Parameters</b></p>
<p><i>port</i> pointer to port identifier of the device.
<br/>
<i>mapping_items</i> the base address of the mapping items array.
<br/>
<i>count</i> number of mapping items.
<br/>
<i>exclusive</i> the flag indicate different pctype mapping update method. -(0) only overwrite referred PCTYPE mapping, keep other PCTYPEs mapping unchanged. -(!0) overwrite referred PCTYPE mapping, set other PCTYPEs maps to PCTYPE_INVALID.</p> <h3>int rte_pmd_i40e_flow_type_mapping_get (uint16_t port, struct rte_pmd_i40e_flow_type_mapping * mapping_items)</h3>
<p>Get software defined flow type to hardware defined pctype mapping items.</p>

<p><b>Parameters</b></p>
<p><i>port</i> pointer to port identifier of the device.
<br/>
<i>mapping_items</i> the base address of the array to store returned items. array should be allocated by caller with minimum size of RTE_PMD_I40E_FLOW_TYPE_MAX items</p> <h3>int rte_pmd_i40e_flow_type_mapping_reset (uint16_t port)</h3>
<p>Reset hardware defined pctype to software defined flow type mapping table to default.</p>

<p><b>Parameters</b></p>
<p><i>port</i> pointer to port identifier of the device</p> <h3>int rte_pmd_i40e_query_vfid_by_mac (uint16_t port, const struct rte_ether_addr * vf_mac)</h3>
<p>On the PF, find VF index based on VF MAC address</p>

<p><b>Parameters</b></p>
<p><i>port</i> pointer to port identifier of the device
<br/>
<i>vf_mac</i> the mac address of the vf to determine index of</p>
<p><b>Returns</b></p>
<p>The index of vfid If successful. -EINVAL: vf mac address does not exist for this port -ENOTSUP: i40e not supported for this port.</p> <h3>int rte_pmd_i40e_rss_queue_region_conf (uint16_t port_id, enum <b>rte_pmd_i40e_queue_region_op</b> op_type, void * arg)</h3>
<p>Do RSS queue region configuration for that port as the command option type</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>op_type</i> Queue region operation type
<br/>
<i>arg</i> Queue region operation type specific data</p> <h3>int rte_pmd_i40e_inset_get (uint16_t port, uint8_t pctype, struct rte_pmd_i40e_inset * inset, enum rte_pmd_i40e_inset_type inset_type)</h3>
<p>Get input set</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>pctype</i> HW pctype.
<br/>
<i>inset</i> Buffer for input set info.
<br/>
<i>inset_type</i> Type of input set.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENOTSUP) if operation not supported.</li>
</ul> <h3>int rte_pmd_i40e_inset_set (uint16_t port, uint8_t pctype, struct rte_pmd_i40e_inset * inset, enum rte_pmd_i40e_inset_type inset_type)</h3>
<p>Set input set</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>pctype</i> HW pctype.
<br/>
<i>inset</i> Input set info.
<br/>
<i>inset_type</i> Type of input set.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENOTSUP) if operation not supported.</li>
</ul> <h3>int rte_pmd_i40e_inset_field_get (uint64_t inset, uint8_t field_idx) [inline], [static]</h3>
<p>Get bit value for some field index</p>

<p><b>Parameters</b></p>
<p><i>inset</i> Input set value.
<br/>
<i>field_idx</i> Field index for input set.</p>
<p><b>Returns</b></p> <ul> <li>(1) if set.</li> <li>(0) if cleared.</li>
</ul> <p>Definition at line <b>1006</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>int rte_pmd_i40e_inset_field_set (uint64_t * inset, uint8_t field_idx) [inline], [static]</h3>
<p>Set bit value for some field index</p>

<p><b>Parameters</b></p>
<p><i>inset</i> Input set value.
<br/>
<i>field_idx</i> Field index for input set.</p>
<p><b>Returns</b></p> <ul> <li>(-1) if failed.</li> <li>(0) if success.</li>
</ul> <p>Definition at line <b>1032</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>int rte_pmd_i40e_inset_field_clear (uint64_t * inset, uint8_t field_idx) [inline], [static]</h3>
<p>Clear bit value for some field index</p>

<p><b>Parameters</b></p>
<p><i>inset</i> Input set value.
<br/>
<i>field_idx</i> Field index for input set.</p>
<p><b>Returns</b></p> <ul> <li>(-1) if failed.</li> <li>(0) if success.</li>
</ul> <p>Definition at line <b>1057</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>__rte_experimental int rte_pmd_i40e_get_fdir_info (uint16_t port, struct <b>rte_eth_fdir_info</b> * fdir_info)</h3>
<p>Get port fdir info</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>fdir_info</i> The fdir info of the port</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-ENOTSUP) if operation not supported.</li>
</ul> <h3>__rte_experimental int rte_pmd_i40e_get_fdir_stats (uint16_t port, struct <b>rte_eth_fdir_stats</b> * fdir_stat)</h3>
<p>Get port fdir status</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>fdir_stat</i> The fdir status of the port</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-ENOTSUP) if operation not supported.</li>
</ul> <h3>__rte_experimental int rte_pmd_i40e_set_gre_key_len (uint16_t port, uint8_t len)</h3>
<p>Set GRE key length</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>len</i> Length of gre-key</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-ENOTSUP) if operation not supported.</li>
</ul> <h3>__rte_experimental int rte_pmd_i40e_set_switch_dev (uint16_t port_id, struct rte_eth_dev * switch_dev)</h3>
<p>For ipn3ke, i40e works with FPGA. In this situation, i40e get link status from fpga, fpga works as switch_dev for i40e. This function set switch_dev for i40e.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> port_id of i40e device to be set switch device.
<br/>
<i>switch_dev</i> target switch device from which i40e device to get link status from.</p>
<p><b>Returns</b></p> <ul> <li>(less than 0) if failed.</li> <li>(0) if success.</li>
</ul> <h3>__rte_experimental int rte_pmd_i40e_set_pf_src_prune (uint16_t port, uint8_t on)</h3>
<p>Enable/Disable source prune on all the PF.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>on</i> 1 - Enable source prune. 0 - Disable source prune.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

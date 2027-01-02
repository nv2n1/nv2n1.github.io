---
title: "rte_pmd_ixgbe_bypass_wd_timeout_store(3)"
name: "rte_pmd_ixgbe_bypass_wd_timeout_store"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_ixgbe_bypass_wd_timeout_store/"
description: "rte_pmd_ixgbe.h"
---

<p>rte_pmd_ixgbe.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compat.h&gt;
#include &lt;rte_ethdev.h&gt;
#include &lt;rte_ether.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pmd_ixgbe_mb_event_param</p><h3>Enumerations</h3><p>enum rte_pmd_ixgbe_mb_event_rsp { RTE_PMD_IXGBE_MB_EVENT_NOOP_ACK, RTE_PMD_IXGBE_MB_EVENT_NOOP_NACK, RTE_PMD_IXGBE_MB_EVENT_PROCEED, RTE_PMD_IXGBE_MB_EVENT_MAX }</p><h3>Functions</h3><pre><code>int rte_pmd_ixgbe_ping_vf (uint16_t port, uint16_t vf)
int rte_pmd_ixgbe_set_vf_mac_addr (uint16_t port, uint16_t vf, struct rte_ether_addr *mac_addr)
int rte_pmd_ixgbe_set_vf_vlan_anti_spoof (uint16_t port, uint16_t vf, uint8_t on)
int rte_pmd_ixgbe_set_vf_mac_anti_spoof (uint16_t port, uint16_t vf, uint8_t on)
int rte_pmd_ixgbe_set_vf_vlan_insert (uint16_t port, uint16_t vf, uint16_t vlan_id)
int rte_pmd_ixgbe_set_tx_loopback (uint16_t port, uint8_t on)
int rte_pmd_ixgbe_set_all_queues_drop_en (uint16_t port, uint8_t on)
int rte_pmd_ixgbe_set_vf_split_drop_en (uint16_t port, uint16_t vf, uint8_t on)
int rte_pmd_ixgbe_set_vf_vlan_stripq (uint16_t port, uint16_t vf, uint8_t on)
int rte_pmd_ixgbe_macsec_enable (uint16_t port, uint8_t en, uint8_t rp)
int rte_pmd_ixgbe_macsec_disable (uint16_t port)
int rte_pmd_ixgbe_macsec_config_txsc (uint16_t port, uint8_t *mac)
int rte_pmd_ixgbe_macsec_config_rxsc (uint16_t port, uint8_t *mac, uint16_t pi)
int rte_pmd_ixgbe_macsec_select_txsa (uint16_t port, uint8_t idx, uint8_t an, uint32_t pn, uint8_t *key)
int rte_pmd_ixgbe_macsec_select_rxsa (uint16_t port, uint8_t idx, uint8_t an, uint32_t pn, uint8_t *key)
int rte_pmd_ixgbe_set_vf_rxmode (uint16_t port, uint16_t vf, uint16_t rx_mask, uint8_t on)
int rte_pmd_ixgbe_set_vf_rx (uint16_t port, uint16_t vf, uint8_t on)
int rte_pmd_ixgbe_set_vf_tx (uint16_t port, uint16_t vf, uint8_t on)
int rte_pmd_ixgbe_set_vf_vlan_filter (uint16_t port, uint16_t vlan, uint64_t vf_mask, uint8_t vlan_on)
int rte_pmd_ixgbe_set_vf_rate_limit (uint16_t port, uint16_t vf, uint32_t tx_rate, uint64_t q_msk)
int rte_pmd_ixgbe_set_tc_bw_alloc (uint16_t port, uint8_t tc_num, uint8_t *bw_weight)
int rte_pmd_ixgbe_bypass_init (uint16_t port)
int rte_pmd_ixgbe_bypass_state_show (uint16_t port, uint32_t *state)
int rte_pmd_ixgbe_bypass_state_set (uint16_t port, uint32_t *new_state)
int rte_pmd_ixgbe_bypass_event_show (uint16_t port, uint32_t event, uint32_t *state)
int rte_pmd_ixgbe_bypass_event_store (uint16_t port, uint32_t event, uint32_t state)
int rte_pmd_ixgbe_bypass_wd_timeout_store (uint16_t port, uint32_t timeout)
int rte_pmd_ixgbe_bypass_ver_show (uint16_t port, uint32_t *ver)
int rte_pmd_ixgbe_bypass_wd_timeout_show (uint16_t port, uint32_t *wd_timeout)
int rte_pmd_ixgbe_bypass_wd_reset (uint16_t port)
int rte_pmd_ixgbe_mdio_lock (uint16_t port)
int rte_pmd_ixgbe_mdio_unlock (uint16_t port)
int rte_pmd_ixgbe_mdio_unlocked_read (uint16_t port, uint32_t reg_addr, uint32_t dev_type, uint16_t *phy_data)
int rte_pmd_ixgbe_mdio_unlocked_write (uint16_t port, uint32_t reg_addr, uint32_t dev_type, uint16_t phy_data)
int rte_pmd_ixgbe_upd_fctrl_sbp (uint16_t port, int enable)
__rte_experimental int rte_pmd_ixgbe_get_fdir_info (uint16_t port, struct rte_eth_fdir_info *fdir_info)
__rte_experimental int rte_pmd_ixgbe_get_fdir_stats (uint16_t port, struct rte_eth_fdir_stats *fdir_stats)</code></pre><h2>Detailed Description</h2>
<p>ixgbe PMD specific functions.</p>
<p>Definition in file <b>rte_pmd_ixgbe.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_pmd_ixgbe_mb_event_rsp</b></h3>
<p>Response sent back to ixgbe driver from user app after callback</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_PMD_IXGBE_MB_EVENT_NOOP_ACK </i></b></dt> 
<dd>skip mbox request and ACK</dd> 
<dt><b><i>RTE_PMD_IXGBE_MB_EVENT_NOOP_NACK </i></b></dt> 
<dd>skip mbox request and NACK</dd> 
<dt><b><i>RTE_PMD_IXGBE_MB_EVENT_PROCEED </i></b></dt> 
<dd>proceed with mbox request</dd> 
<dt><b><i>RTE_PMD_IXGBE_MB_EVENT_MAX </i></b></dt> 
<dd>max value of this enum</dd>
</dl>
<p>Definition at line <b>653</b> of file <b>rte_pmd_ixgbe.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_pmd_ixgbe_ping_vf (uint16_t port, uint16_t vf)</h3>
<p>Notify VF when PF link status changes.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf</i> VF id.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if <i>vf</i> invalid.</li>
</ul> <h3>int rte_pmd_ixgbe_set_vf_mac_addr (uint16_t port, uint16_t vf, struct rte_ether_addr * mac_addr)</h3>
<p>Set the VF MAC address.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf</i> VF id.
<br/>
<i>mac_addr</i> VF MAC address.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if <i>vf</i> or <i>mac_addr</i> is invalid.</li>
</ul> <h3>int rte_pmd_ixgbe_set_vf_vlan_anti_spoof (uint16_t port, uint16_t vf, uint8_t on)</h3>
<p>Enable/Disable VF VLAN anti spoofing.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf</i> VF on which to set VLAN anti spoofing.
<br/>
<i>on</i> 1 - Enable VFs VLAN anti spoofing. 0 - Disable VFs VLAN anti spoofing.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_set_vf_mac_anti_spoof (uint16_t port, uint16_t vf, uint8_t on)</h3>
<p>Enable/Disable VF MAC anti spoofing.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf</i> VF on which to set MAC anti spoofing.
<br/>
<i>on</i> 1 - Enable VFs MAC anti spoofing. 0 - Disable VFs MAC anti spoofing.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_set_vf_vlan_insert (uint16_t port, uint16_t vf, uint16_t vlan_id)</h3>
<p>Enable/Disable vf vlan insert</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf</i> ID specifying VF.
<br/>
<i>vlan_id</i> 0 - Disable VF's vlan insert. n - Enable; n is inserted as the vlan id.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_set_tx_loopback (uint16_t port, uint8_t on)</h3>
<p>Enable/Disable tx loopback</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>on</i> 1 - Enable tx loopback. 0 - Disable tx loopback.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_set_all_queues_drop_en (uint16_t port, uint8_t on)</h3>
<p>set all queues drop enable bit</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>on</i> 1 - set the queue drop enable bit for all pools. 0 - reset the queue drop enable bit for all pools.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_set_vf_split_drop_en (uint16_t port, uint16_t vf, uint8_t on)</h3>
<p>set drop enable bit in the VF split rx control register</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf</i> ID specifying VF.
<br/>
<i>on</i> 1 - set the drop enable bit in the split rx control register. 0 - reset the drop enable bit in the split rx control register.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_set_vf_vlan_stripq (uint16_t port, uint16_t vf, uint8_t on)</h3>
<p>Enable/Disable vf vlan strip for all queues in a pool</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf</i> ID specifying VF.
<br/>
<i>on</i> 1 - Enable VF's vlan strip on RX queues. 0 - Disable VF's vlan strip on RX queues.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support this feature.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_macsec_enable (uint16_t port, uint8_t en, uint8_t rp)</h3>
<p>Enable MACsec offload.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>en</i> 1 - Enable encryption (encrypt and add integrity signature). 0 - Disable encryption (only add integrity signature).
<br/>
<i>rp</i> 1 - Enable replay protection. 0 - Disable replay protection.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-ENOTSUP) if hardware doesn't support this feature.</li>
</ul> <h3>int rte_pmd_ixgbe_macsec_disable (uint16_t port)</h3>
<p>Disable MACsec offload.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-ENOTSUP) if hardware doesn't support this feature.</li>
</ul> <h3>int rte_pmd_ixgbe_macsec_config_txsc (uint16_t port, uint8_t * mac)</h3>
<p>Configure Tx SC (Secure Connection).</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>mac</i> The MAC address on the local side.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-ENOTSUP) if hardware doesn't support this feature.</li>
</ul> <h3>int rte_pmd_ixgbe_macsec_config_rxsc (uint16_t port, uint8_t * mac, uint16_t pi)</h3>
<p>Configure Rx SC (Secure Connection).</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>mac</i> The MAC address on the remote side.
<br/>
<i>pi</i> The PI (port identifier) on the remote side.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-ENOTSUP) if hardware doesn't support this feature.</li>
</ul> <h3>int rte_pmd_ixgbe_macsec_select_txsa (uint16_t port, uint8_t idx, uint8_t an, uint32_t pn, uint8_t * key)</h3>
<p>Enable Tx SA (Secure Association).</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>idx</i> The SA to be enabled (0 or 1).
<br/>
<i>an</i> The association number on the local side.
<br/>
<i>pn</i> The packet number on the local side.
<br/>
<i>key</i> The key on the local side.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-ENOTSUP) if hardware doesn't support this feature.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_macsec_select_rxsa (uint16_t port, uint8_t idx, uint8_t an, uint32_t pn, uint8_t * key)</h3>
<p>Enable Rx SA (Secure Association).</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>idx</i> The SA to be enabled (0 or 1)
<br/>
<i>an</i> The association number on the remote side.
<br/>
<i>pn</i> The packet number on the remote side.
<br/>
<i>key</i> The key on the remote side.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-ENOTSUP) if hardware doesn't support this feature.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_set_vf_rxmode (uint16_t port, uint16_t vf, uint16_t rx_mask, uint8_t on)</h3>
<p>Set RX L2 Filtering mode of a VF of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf</i> VF id.
<br/>
<i>rx_mask</i> The RX mode mask, which is one or more of accepting Untagged Packets, packets that match the PFUTA table, Broadcast and Multicast Promiscuous. RTE_ETH_VMDQ_ACCEPT_UNTAG, RTE_ETH_VMDQ_ACCEPT_HASH_UC, RTE_ETH_VMDQ_ACCEPT_BROADCAST and RTE_ETH_VMDQ_ACCEPT_MULTICAST will be used in rx_mode.
<br/>
<i>on</i> 1 - Enable a VF RX mode. 0 - Disable a VF RX mode.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_set_vf_rx (uint16_t port, uint16_t vf, uint8_t on)</h3>
<p>Enable or disable a VF traffic receive of an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf</i> VF id.
<br/>
<i>on</i> 1 - Enable a VF traffic receive. 0 - Disable a VF traffic receive.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_set_vf_tx (uint16_t port, uint16_t vf, uint8_t on)</h3>
<p>Enable or disable a VF traffic transmit of the Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf</i> VF id.
<br/>
<i>on</i> 1 - Enable a VF traffic transmit. 0 - Disable a VF traffic transmit.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_set_vf_vlan_filter (uint16_t port, uint16_t vlan, uint64_t vf_mask, uint8_t vlan_on)</h3>
<p>Enable/Disable hardware VF VLAN filtering by an Ethernet device of received VLAN packets tagged with a given VLAN Tag Identifier.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vlan</i> The VLAN Tag Identifier whose filtering must be enabled or disabled.
<br/>
<i>vf_mask</i> Bitmap listing which VFs participate in the VLAN filtering.
<br/>
<i>vlan_on</i> 1 - Enable VFs VLAN filtering. 0 - Disable VFs VLAN filtering.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_set_vf_rate_limit (uint16_t port, uint16_t vf, uint32_t tx_rate, uint64_t q_msk)</h3>
<p>Set the rate limitation for a vf on an Ethernet device.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>vf</i> VF id.
<br/>
<i>tx_rate</i> The tx rate allocated from the total link speed for this VF id.
<br/>
<i>q_msk</i> The queue mask which need to set the rate.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support this feature.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_set_tc_bw_alloc (uint16_t port, uint8_t tc_num, uint8_t * bw_weight)</h3>
<p>Set all the TCs' bandwidth weight.</p>

<p>The bw_weight means the percentage occupied by the TC. It can be taken as the relative min bandwidth setting.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>tc_num</i> Number of TCs.
<br/>
<i>bw_weight</i> An array of relative bandwidth weight for all the TCs. The summary of the bw_weight should be 100.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENOTSUP) not supported by firmware.</li>
</ul> <h3>int rte_pmd_ixgbe_bypass_init (uint16_t port)</h3>
<p>Initialize bypass logic. This function needs to be called before executing any other bypass API.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_bypass_state_show (uint16_t port, uint32_t * state)</h3>
<p>Return bypass state.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>state</i> The return bypass state.</p><ul> <li>(1) Normal mode</li> <li>(2) Bypass mode</li> <li>(3) Isolate mode</li>
</ul> <p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_bypass_state_set (uint16_t port, uint32_t * new_state)</h3>
<p>Set bypass state</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>new_state</i> The current bypass state.</p><ul> <li>(1) Normal mode</li> <li>(2) Bypass mode</li> <li>(3) Isolate mode</li>
</ul> <p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_bypass_event_show (uint16_t port, uint32_t event, uint32_t * state)</h3>
<p>Return bypass state when given event occurs.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>event</i> The bypass event</p><ul> <li>(1) Main power on (power button is pushed)</li> <li>(2) Auxiliary power on (power supply is being plugged)</li> <li>(3) Main power off (system shutdown and power supply is left plugged in)</li> <li>(4) Auxiliary power off (power supply is being unplugged)</li> <li>(5) Display or set the watchdog timer</li>
</ul>
<p><i>state</i> The bypass state when given event occurred.</p>
<ul> <li>(1) Normal mode</li> <li>(2) Bypass mode</li> <li>(3) Isolate mode</li>
</ul> <p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_bypass_event_store (uint16_t port, uint32_t event, uint32_t state)</h3>
<p>Set bypass state when given event occurs.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>event</i> The bypass event</p><ul> <li>(1) Main power on (power button is pushed)</li> <li>(2) Auxiliary power on (power supply is being plugged)</li> <li>(3) Main power off (system shutdown and power supply is left plugged in)</li> <li>(4) Auxiliary power off (power supply is being unplugged)</li> <li>(5) Display or set the watchdog timer</li>
</ul>
<p><i>state</i> The assigned state when given event occurs.</p>
<ul> <li>(1) Normal mode</li> <li>(2) Bypass mode</li> <li>(3) Isolate mode</li>
</ul> <p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_bypass_wd_timeout_store (uint16_t port, uint32_t timeout)</h3>
<p>Set bypass watchdog timeout count.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>timeout</i> The timeout to be set.</p><ul> <li>(0) 0 seconds (timer is off)</li> <li>(1) 1.5 seconds</li> <li>(2) 2 seconds</li> <li>(3) 3 seconds</li> <li>(4) 4 seconds</li> <li>(5) 8 seconds</li> <li>(6) 16 seconds</li> <li>(7) 32 seconds</li>
</ul> <p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_bypass_ver_show (uint16_t port, uint32_t * ver)</h3>
<p>Get bypass firmware version.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>ver</i> The firmware version</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_bypass_wd_timeout_show (uint16_t port, uint32_t * wd_timeout)</h3>
<p>Return bypass watchdog timeout in seconds</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>wd_timeout</i> The return watchdog timeout. &quot;0&quot; represents timer expired</p><ul> <li>(0) 0 seconds (timer is off)</li> <li>(1) 1.5 seconds</li> <li>(2) 2 seconds</li> <li>(3) 3 seconds</li> <li>(4) 4 seconds</li> <li>(5) 8 seconds</li> <li>(6) 16 seconds</li> <li>(7) 32 seconds</li>
</ul> <p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_bypass_wd_reset (uint16_t port)</h3>
<p>Reset bypass watchdog timer</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h3>int rte_pmd_ixgbe_mdio_lock (uint16_t port)</h3>
<p>Acquire swfw semaphore lock for MDIO access</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(IXGBE_ERR_SWFW_SYNC) If sw/fw semaphore acquisition failed</li>
</ul> <h3>int rte_pmd_ixgbe_mdio_unlock (uint16_t port)</h3>
<p>Release swfw semaphore lock used for MDIO access</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port</i> invalid.</li>
</ul> <h3>int rte_pmd_ixgbe_mdio_unlocked_read (uint16_t port, uint32_t reg_addr, uint32_t dev_type, uint16_t * phy_data)</h3>
<p>Read PHY register using MDIO without MDIO lock The lock must be taken separately before calling this API</p>
<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>reg_addr</i> 32 bit PHY Register
<br/>
<i>dev_type</i> Used to define device base address
<br/>
<i>phy_data</i> Pointer for reading PHY register data</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(IXGBE_ERR_PHY) If PHY read command failed</li>
</ul> <h3>int rte_pmd_ixgbe_mdio_unlocked_write (uint16_t port, uint32_t reg_addr, uint32_t dev_type, uint16_t phy_data)</h3>
<p>Write data to PHY register using without MDIO lock The lock must be taken separately before calling this API</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>reg_addr</i> 32 bit PHY Register
<br/>
<i>dev_type</i> Used to define device base address
<br/>
<i>phy_data</i> Data to write to PHY register</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENOTSUP) if hardware doesn't support.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(IXGBE_ERR_PHY) If PHY read command failed</li>
</ul> <h3>int rte_pmd_ixgbe_upd_fctrl_sbp (uint16_t port, int enable)</h3>
<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>enable</i> 0 to disable and nonzero to enable 'SBP' bit in FCTRL register to receive all packets</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-ENOTSUP) if hardware doesn't support this feature.</li>
</ul> <h3>__rte_experimental int rte_pmd_ixgbe_get_fdir_info (uint16_t port, struct <b>rte_eth_fdir_info</b> * fdir_info)</h3>
<p>Get port fdir info</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>fdir_info</i> The fdir info of the port</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-ENOTSUP) if operation not supported.</li>
</ul> <h3>__rte_experimental int rte_pmd_ixgbe_get_fdir_stats (uint16_t port, struct <b>rte_eth_fdir_stats</b> * fdir_stats)</h3>
<p>Get port fdir status</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>fdir_stats</i> The fdir status of the port</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-ENOTSUP) if operation not supported.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

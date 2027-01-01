---
title: "rte_eth_bond_link_down_prop_delay_set(3)"
name: "rte_eth_bond_link_down_prop_delay_set"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_bond_link_down_prop_delay_set/"
description: "rte_eth_bond.h"
---

<p>rte_eth_bond.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ether.h&gt;</code></pre><h3>Macros</h3><pre><code>#define BONDING_MODE_ROUND_ROBIN (0)
#define BONDING_MODE_ACTIVE_BACKUP (1)
#define BONDING_MODE_BALANCE (2)
#define BONDING_MODE_BROADCAST (3)
#define BONDING_MODE_8023AD (4)
#define BONDING_MODE_TLB (5)
#define BONDING_MODE_ALB (6)
#define BALANCE_XMIT_POLICY_LAYER2 (0)
#define BALANCE_XMIT_POLICY_LAYER23 (1)
#define BALANCE_XMIT_POLICY_LAYER34 (2)</code></pre><h3>Functions</h3><pre><code>int rte_eth_bond_create (const char *name, uint8_t mode, uint8_t socket_id)
int rte_eth_bond_free (const char *name)
int rte_eth_bond_member_add (uint16_t bonding_port_id, uint16_t member_port_id)
int rte_eth_bond_member_remove (uint16_t bonding_port_id, uint16_t member_port_id)
int rte_eth_bond_mode_set (uint16_t bonding_port_id, uint8_t mode)
int rte_eth_bond_mode_get (uint16_t bonding_port_id)
int rte_eth_bond_primary_set (uint16_t bonding_port_id, uint16_t member_port_id)
int rte_eth_bond_primary_get (uint16_t bonding_port_id)
int rte_eth_bond_members_get (uint16_t bonding_port_id, uint16_t members[], uint16_t len)
int rte_eth_bond_active_members_get (uint16_t bonding_port_id, uint16_t members[], uint16_t len)
int rte_eth_bond_mac_address_set (uint16_t bonding_port_id, struct rte_ether_addr *mac_addr)
int rte_eth_bond_mac_address_reset (uint16_t bonding_port_id)
int rte_eth_bond_xmit_policy_set (uint16_t bonding_port_id, uint8_t policy)
int rte_eth_bond_xmit_policy_get (uint16_t bonding_port_id)
int rte_eth_bond_link_monitoring_set (uint16_t bonding_port_id, uint32_t internal_ms)
int rte_eth_bond_link_monitoring_get (uint16_t bonding_port_id)
int rte_eth_bond_link_down_prop_delay_set (uint16_t bonding_port_id, uint32_t delay_ms)
int rte_eth_bond_link_down_prop_delay_get (uint16_t bonding_port_id)
int rte_eth_bond_link_up_prop_delay_set (uint16_t bonding_port_id, uint32_t delay_ms)
int rte_eth_bond_link_up_prop_delay_get (uint16_t bonding_port_id)</code></pre><h2>Detailed Description</h2>
<p>RTE Link Bonding Ethernet Device Link Bonding for 1GbE and 10GbE ports to allow the aggregation of multiple (member) NICs into a single logical interface. The bonding device processes these interfaces based on the mode of operation specified and supported. This implementation supports 4 modes of operation round robin, active backup balance and broadcast. Providing redundant links, fault tolerance and/or load balancing of network ports</p>
<p>Definition in file <b>rte_eth_bond.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define BONDING_MODE_ROUND_ROBIN (0)</h3>
<p>Round Robin (Mode 0). In this mode all transmitted packets will be balanced equally across all active members of the bonding in a round robin fashion.</p>
<p>Definition at line <b>28</b> of file <b>rte_eth_bond.h</b>.</p> <h3>#define BONDING_MODE_ACTIVE_BACKUP (1)</h3>
<p>Active Backup (Mode 1). In this mode all packets transmitted will be transmitted on the primary member until such point as the primary member is no longer available and then transmitted packets will be sent on the next available members. The primary member can be defined by the user but defaults to the first active member available if not specified.</p>
<p>Definition at line <b>33</b> of file <b>rte_eth_bond.h</b>.</p> <h3>#define BONDING_MODE_BALANCE (2)</h3>
<p>Balance (Mode 2). In this mode all packets transmitted will be balanced across the available members using one of three available transmit policies - l2, l2+3 or l3+4. See BALANCE_XMIT_POLICY macros definitions for further details on transmit policies.</p>
<p>Definition at line <b>41</b> of file <b>rte_eth_bond.h</b>.</p> <h3>#define BONDING_MODE_BROADCAST (3)</h3>
<p>Broadcast (Mode 3). In this mode all transmitted packets will be transmitted on all available active members of the bonding.</p>
<p>Definition at line <b>48</b> of file <b>rte_eth_bond.h</b>.</p> <h3>#define BONDING_MODE_8023AD (4)</h3>
<p>802.3AD (Mode 4).</p>

<p>This mode provides auto negotiation/configuration of peers and well as link status changes monitoring using out of band LACP (link aggregation control protocol) messages. For further details of LACP specification see the IEEE 802.3ad/802.1AX standards. It is also described here https://www.kernel.org/doc/Documentation/networking/bonding.txt.</p>

<p>Important Usage Notes:</p>
<ul> <li>for LACP mode to work the rx/tx burst functions must be invoked at least once every 100ms, otherwise the out-of-band LACP messages will not be handled with the expected latency and this may cause the link status to be incorrectly marked as down or failure to correctly negotiate with peers.</li> <li>For optimal performance during initial handshaking the array of mbufs provided to rx_burst should be at least 2 times the member count size.</li>
</ul>
<p>Definition at line <b>53</b> of file <b>rte_eth_bond.h</b>.</p> <h3>#define BONDING_MODE_TLB (5)</h3>
<p>Adaptive TLB (Mode 5) This mode provides an adaptive transmit load balancing. It dynamically changes the transmitting member, according to the computed load. Statistics are collected in 100ms intervals and scheduled every 10ms.</p>
<p>Definition at line <b>71</b> of file <b>rte_eth_bond.h</b>.</p> <h3>#define BONDING_MODE_ALB (6)</h3>
<p>Adaptive Load Balancing (Mode 6) This mode includes adaptive TLB and receive load balancing (RLB). In RLB the bonding driver intercepts ARP replies send by local system and overwrites its source MAC address, so that different peers send data to the server on different member interfaces. When local system sends ARP request, it saves IP information from it. When ARP reply from that peer is received, its MAC is stored, one of member MACs assigned and ARP reply send to that peer.</p>
<p>Definition at line <b>77</b> of file <b>rte_eth_bond.h</b>.</p> <h3>#define BALANCE_XMIT_POLICY_LAYER2 (0)</h3>
<p>Layer 2 (Ethernet MAC)</p>
<p>Definition at line <b>88</b> of file <b>rte_eth_bond.h</b>.</p> <h3>#define BALANCE_XMIT_POLICY_LAYER23 (1)</h3>
<p>Layer 2+3 (Ethernet MAC + IP Addresses) transmit load balancing</p>
<p>Definition at line <b>90</b> of file <b>rte_eth_bond.h</b>.</p> <h3>#define BALANCE_XMIT_POLICY_LAYER34 (2)</h3>
<p>Layer 3+4 (IP Addresses + UDP Ports) transmit load balancing</p>
<p>Definition at line <b>92</b> of file <b>rte_eth_bond.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_eth_bond_create (const char * name, uint8_t mode, uint8_t socket_id)</h3>
<p>Create a bonding rte_eth_dev device</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of new link bonding device.
<br/>
<i>mode</i> Mode to initialize bonding device in.
<br/>
<i>socket_id</i> Socket Id on which to allocate eth_dev resources.</p>
<p><b>Returns</b></p>
<p>Port Id of created rte_eth_dev on success, negative value otherwise</p> <h3>int rte_eth_bond_free (const char * name)</h3>
<p>Free a bonding rte_eth_dev device</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the link bonding device.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>int rte_eth_bond_member_add (uint16_t bonding_port_id, uint16_t member_port_id)</h3>
<p>Add a rte_eth_dev device as a member to the bonding device</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.
<br/>
<i>member_port_id</i> Port ID of member device.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>int rte_eth_bond_member_remove (uint16_t bonding_port_id, uint16_t member_port_id)</h3>
<p>Remove a member rte_eth_dev device from the bonding device</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.
<br/>
<i>member_port_id</i> Port ID of member device.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>int rte_eth_bond_mode_set (uint16_t bonding_port_id, uint8_t mode)</h3>
<p>Set link bonding mode of bonding device</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.
<br/>
<i>mode</i> Bonding mode to set</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>int rte_eth_bond_mode_get (uint16_t bonding_port_id)</h3>
<p>Get link bonding mode of bonding device</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.</p>
<p><b>Returns</b></p>
<p>link bonding mode on success, negative value otherwise</p> <h3>int rte_eth_bond_primary_set (uint16_t bonding_port_id, uint16_t member_port_id)</h3>
<p>Set member rte_eth_dev as primary member of bonding device</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.
<br/>
<i>member_port_id</i> Port ID of member device.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>int rte_eth_bond_primary_get (uint16_t bonding_port_id)</h3>
<p>Get primary member of bonding device</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.</p>
<p><b>Returns</b></p>
<p>Port Id of primary member on success, -1 on failure</p> <h3>int rte_eth_bond_members_get (uint16_t bonding_port_id, uint16_t members[], uint16_t len)</h3>
<p>Populate an array with list of the members port id's of the bonding device</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding eth_dev to interrogate
<br/>
<i>members</i> Array to be populated with the current active members
<br/>
<i>len</i> Length of members array</p>
<p><b>Returns</b></p>
<p>Number of members associated with bonding device on success, negative value otherwise</p> <h3>int rte_eth_bond_active_members_get (uint16_t bonding_port_id, uint16_t members[], uint16_t len)</h3>
<p>Populate an array with list of the active members port id's of the bonding device.</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding eth_dev to interrogate
<br/>
<i>members</i> Array to be populated with the current active members
<br/>
<i>len</i> Length of members array</p>
<p><b>Returns</b></p>
<p>Number of active members associated with bonding device on success, negative value otherwise</p> <h3>int rte_eth_bond_mac_address_set (uint16_t bonding_port_id, struct rte_ether_addr * mac_addr)</h3>
<p>Set explicit MAC address to use on bonding device and it's members.</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.
<br/>
<i>mac_addr</i> MAC Address to use on bonding device overriding members MAC addresses</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>int rte_eth_bond_mac_address_reset (uint16_t bonding_port_id)</h3>
<p>Reset bonding device to use MAC from primary member on bonding device and it's members.</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>int rte_eth_bond_xmit_policy_set (uint16_t bonding_port_id, uint8_t policy)</h3>
<p>Set the transmit policy for bonding device to use when it is operating in balance mode, this parameter is otherwise ignored in other modes of operation.</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.
<br/>
<i>policy</i> Balance mode transmission policy.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise.</p> <h3>int rte_eth_bond_xmit_policy_get (uint16_t bonding_port_id)</h3>
<p>Get the transmit policy set on bonding device for balance mode operation</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.</p>
<p><b>Returns</b></p>
<p>Balance transmit policy on success, negative value otherwise.</p> <h3>int rte_eth_bond_link_monitoring_set (uint16_t bonding_port_id, uint32_t internal_ms)</h3>
<p>Set the link monitoring frequency (in ms) for monitoring the link status of member devices</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.
<br/>
<i>internal_ms</i> Monitoring interval in milliseconds</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise.</p> <h3>int rte_eth_bond_link_monitoring_get (uint16_t bonding_port_id)</h3>
<p>Get the current link monitoring frequency (in ms) for monitoring of the link status of member devices</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.</p>
<p><b>Returns</b></p>
<p>Monitoring interval on success, negative value otherwise.</p> <h3>int rte_eth_bond_link_down_prop_delay_set (uint16_t bonding_port_id, uint32_t delay_ms)</h3>
<p>Set the period in milliseconds for delaying the disabling of a bonding link when the link down status has been detected</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.
<br/>
<i>delay_ms</i> Delay period in milliseconds.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise.</p> <h3>int rte_eth_bond_link_down_prop_delay_get (uint16_t bonding_port_id)</h3>
<p>Get the period in milliseconds set for delaying the disabling of a bonding link when the link down status has been detected</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.</p>
<p><b>Returns</b></p>
<p>Delay period on success, negative value otherwise.</p> <h3>int rte_eth_bond_link_up_prop_delay_set (uint16_t bonding_port_id, uint32_t delay_ms)</h3>
<p>Set the period in milliseconds for delaying the enabling of a bonding link when the link up status has been detected</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.
<br/>
<i>delay_ms</i> Delay period in milliseconds.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise.</p> <h3>int rte_eth_bond_link_up_prop_delay_get (uint16_t bonding_port_id)</h3>
<p>Get the period in milliseconds set for delaying the enabling of a bonding link when the link up status has been detected</p>

<p><b>Parameters</b></p>
<p><i>bonding_port_id</i> Port ID of bonding device.</p>
<p><b>Returns</b></p>
<p>Delay period on success, negative value otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

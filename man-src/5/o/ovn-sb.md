---
title: "ovn-sb(5)"
name: "ovn-sb"
section: "5"
letter: "o"
url: "/docs/linux/man/5-ovn-sb/"
description: "ovn-sb – OVN_Southbound database schema"
---

<p>ovn-sb – OVN_Southbound database schema</p>
<p>This database holds logical and physical configuration and state for the Open Virtual Network (OVN) system to support virtual network abstraction. For an introduction to OVN, please see <b>ovn-architecture</b>(7).</p>
<p>The OVN Southbound database sits at the center of the OVN architecture. It is the one component that speaks both southbound directly to all the hypervisors and gateways, via <b>ovn-controller</b>/<b>ovn-controller-vtep</b>, and northbound to the Cloud Management System, via <b>ovn-northd</b>:</p> <h3>Database Structure</h3>
<p>The OVN Southbound database contains classes of data with different properties, as described in the sections below.</p>

<p><i>Physical network</i></p>
<p>Physical network tables contain information about the chassis nodes in the system. This contains all the information necessary to wire the overlay, such as IP addresses, supported tunnel types, and security keys.</p>
<p>The amount of physical network data is small (O(n) in the number of chassis) and it changes infrequently, so it can be replicated to every chassis.</p>
<p>The <b>Chassis</b> and <b>Encap</b> tables are the physical network tables.</p>

<p><i>Logical Network</i></p>
<p>Logical network tables contain the topology of logical switches and routers, ACLs, firewall rules, and everything needed to describe how packets traverse a logical network, represented as logical datapath flows (see Logical Datapath Flows, below).</p>
<p>Logical network data may be large (O(n) in the number of logical ports, ACL rules, etc.). Thus, to improve scaling, each chassis should receive only data related to logical networks in which that chassis participates.</p>
<p>The logical network data is ultimately controlled by the cloud management system (CMS) running northbound of OVN. That CMS determines the entire OVN logical configuration and therefore the logical network data at any given time is a deterministic function of the CMS’s configuration, although that happens indirectly via the <b>OVN_Northbound</b> database and <b>ovn-northd</b>.</p>
<p>Logical network data is likely to change more quickly than physical network data. This is especially true in a container environment where containers are created and destroyed (and therefore added to and deleted from logical switches) quickly.</p>
<p>The <b>Logical_Flow</b>, <b>Multicast_Group</b>, <b>Address_Group</b>, <b>DHCP_Options</b>, <b>DHCPv6_Options</b>, and <b>DNS</b> tables contain logical network data.</p>

<p><i>Logical-physical bindings</i></p>
<p>These tables link logical and physical components. They show the current placement of logical components (such as VMs and VIFs) onto chassis, and map logical entities to the values that represent them in tunnel encapsulations.</p>
<p>These tables change frequently, at least every time a VM powers up or down or migrates, and especially quickly in a container environment. The amount of data per VM (or VIF) is small.</p>
<p>Each chassis is authoritative about the VMs and VIFs that it hosts at any given time and can efficiently flood that state to a central location, so the consistency needs are minimal.</p>
<p>The <b>Port_Binding</b> and <b>Datapath_Binding</b> tables contain binding data.</p>

<p><i>MAC bindings</i></p>
<p>The <b>MAC_Binding</b> table tracks the bindings from IP addresses to Ethernet addresses that are dynamically discovered using ARP (for IPv4) and neighbor discovery (for IPv6). Usually, IP-to-MAC bindings for virtual machines are statically populated into the <b>Port_Binding</b> table, so <b>MAC_Binding</b> is primarily used to discover bindings on physical networks.</p> <h3>Common Columns</h3>
<p>Some tables contain a special column named <b>external_ids</b>. This column has the same form and purpose each place that it appears, so we describe it here to save space later.</p> <dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>Key-value pairs for use by the software that manages the OVN Southbound database rather than by <b>ovn-controller</b>/<b>ovn-controller-vtep</b>. In particular, <b>ovn-northd</b> can use key-value pairs in this column to relate entities in the southbound database to higher-level entities (such as entities in the OVN Northbound database). Individual key-value pairs in this column may be documented in some cases to aid in understanding and troubleshooting, but the reader should not mistake such documentation as comprehensive.</dd>
</dl> <h2>TABLE SUMMARY</h2>
<p>The following list summarizes the purpose of each of the tables in the <b>OVN_Southbound</b> database. Each table is described in more detail on a later page.</p>
<dl> 
<dt>Table</dt> 
<dd>Purpose</dd>
</dl>
<dl> 
<dt><b>SB_Global</b></dt> 
<dd>Southbound configuration</dd> 
<dt><b>Chassis</b></dt> 
<dd>Physical Network Hypervisor and Gateway Information</dd> 
<dt><b>Chassis_Private</b></dt> 
<dd>Chassis Private</dd> 
<dt><b>Encap</b></dt> 
<dd>Encapsulation Types</dd> 
<dt><b>Address_Set</b></dt> 
<dd>Address Sets</dd> 
<dt><b>Port_Group</b></dt> 
<dd>Port Groups</dd> 
<dt><b>Logical_Flow</b></dt> 
<dd>Logical Network Flows</dd> 
<dt><b>Logical_DP_Group</b></dt> 
<dd>Logical Datapath Groups</dd> 
<dt><b>Multicast_Group</b></dt> 
<dd>Logical Port Multicast Groups</dd> 
<dt><b>Mirror</b></dt> 
<dd>Mirror Entry</dd> 
<dt><b>Meter</b></dt> 
<dd>Meter entry</dd> 
<dt><b>Meter_Band</b></dt> 
<dd>Band for meter entries</dd> 
<dt><b>Datapath_Binding</b></dt> 
<dd>Physical-Logical Datapath Bindings</dd> 
<dt><b>Port_Binding</b></dt> 
<dd>Physical-Logical Port Bindings</dd> 
<dt><b>MAC_Binding</b></dt> 
<dd>IP to MAC bindings</dd> 
<dt><b>DHCP_Options</b></dt> 
<dd>DHCP Options supported by native OVN DHCP</dd> 
<dt><b>DHCPv6_Options</b></dt> 
<dd>DHCPv6 Options supported by native OVN DHCPv6</dd> 
<dt><b>Connection</b></dt> 
<dd>OVSDB client connections.</dd> 
<dt><b>SSL</b></dt> 
<dd>SSL configuration.</dd> 
<dt><b>DNS</b></dt> 
<dd>Native DNS resolution</dd> 
<dt><b>RBAC_Role</b></dt> 
<dd>RBAC_Role configuration.</dd> 
<dt><b>RBAC_Permission</b></dt> 
<dd>RBAC_Permission configuration.</dd> 
<dt><b>Gateway_Chassis</b></dt> 
<dd>Gateway_Chassis configuration.</dd> 
<dt><b>HA_Chassis</b></dt> 
<dd>HA_Chassis configuration.</dd> 
<dt><b>HA_Chassis_Group</b></dt> 
<dd>HA_Chassis_Group configuration.</dd> 
<dt><b>Controller_Event</b></dt> 
<dd>Controller Event table</dd> 
<dt><b>IP_Multicast</b></dt> 
<dd>IP_Multicast configuration.</dd> 
<dt><b>IGMP_Group</b></dt> 
<dd>IGMP_Group configuration.</dd> 
<dt><b>Service_Monitor</b></dt> 
<dd>Service_Monitor configuration.</dd> 
<dt><b>Load_Balancer</b></dt> 
<dd>Load_Balancer configuration.</dd> 
<dt><b>BFD</b></dt> 
<dd>BFD configuration.</dd> 
<dt><b>FDB</b></dt> 
<dd>Port to MAC bindings</dd> 
<dt><b>Static_MAC_Binding</b></dt> 
<dd>IP to MAC bindings</dd> 
<dt><b>Chassis_Template_Var</b></dt> 
<dd>Chassis_Template_Var configuration.</dd> 
<dt><b>Advertised_Route</b></dt> 
<dd>Advertised_Route configuration.</dd> 
<dt><b>Learned_Route</b></dt> 
<dd>Learned_Route configuration.</dd> 
<dt><b>ECMP_Nexthop</b></dt> 
<dd>ECMP_Nexthop configuration.</dd> 
<dt><b>ACL_ID</b></dt> 
<dd>ACL_ID configuration.</dd> 
<dt><b>Advertised_MAC_Binding</b></dt> 
<dd>Advertised_MAC_Binding configuration.</dd>
</dl> <h2>SB_Global TABLE</h2>
<p>Southbound configuration for an OVN system. This table must have exactly one row.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Status:</i></dt> 

</dl>
<dl> 
<dt><b>nb_cfg</b></dt> 
<dd>integer</dd> 
<dt><b>nb_cfg_timestamp</b></dt> 
<dd>integer</dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd>
</dl><dl> 
<dt><i>Common options:</i></dt> 

</dl>
<dl> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>options : enable_chassis_nb_cfg_update</b></dt> 
<dd>optional string</dd> 
<dt><i>Options for configuring BFD:</i></dt> 

</dl>
<dl> 
<dt><b>options : bfd-min-rx</b></dt> 
<dd>optional string</dd> 
<dt><b>options : bfd-decay-min-rx</b></dt> 
<dd>optional string</dd> 
<dt><b>options : bfd-min-tx</b></dt> 
<dd>optional string</dd> 
<dt><b>options : bfd-mult</b></dt> 
<dd>optional string</dd> 
<dt><b>options : debug_drop_domain_id</b></dt> 
<dd>optional string</dd> 
<dt><b>options : debug_drop_collector_set</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i>Options for configuring ovn-sbctl:</i></dt> 

</dl>
<dl> 
<dt><b>options : sbctl_probe_interval</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Connection Options:</i></dt> 

</dl>
<dl> 
<dt><b>connections</b></dt> 
<dd>set of <b>Connection</b>s</dd> 
<dt><b>ssl</b></dt> 
<dd>optional <b>SSL</b></dd>
</dl><dl> 
<dt><i>Security Configurations:</i></dt> 

</dl>
<dl> 
<dt><b>ipsec</b></dt> 
<dd>boolean</dd>
</dl> <h3>Details:</h3>
<p><i>Status:</i></p>
<p>This column allow a client to track the overall configuration state of the system.</p>
<dl> 
<dt><b>nb_cfg</b>: integer</dt> 
<dd>Sequence number for the configuration. When a CMS or <b>ovn-nbctl</b> updates the northbound database, it increments the <b>nb_cfg</b> column in the <b>NB_Global</b> table in the northbound database. In turn, when <b>ovn-northd</b> updates the southbound database to bring it up to date with these changes, it updates this column to the same value.</dd> 
<dt><b>nb_cfg_timestamp</b>: integer</dt> 
<dd>The time at which <b>ovn-northd</b> last wrote <b>nb_cfg</b> to the southbound database, in milliseconds since the Unix epoch. Set atomically with each update to <b>nb_cfg</b>. Hypervisors read this value to measure end-to-end propagation latency from northbound commit to local datapath programming completion.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd> 
<dt><b>options</b>: map of string-string pairs</dt> 

</dl>

<p><i>Common options:</i></p>
<dl> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>This column provides general key/value settings. The supported options are described individually below.</dd> 
<dt><b>options : enable_chassis_nb_cfg_update</b>: optional string</dt> 
<dd>If set to <b>false</b>, ovn-controller will no longer update the <b>nb_cfg</b> column in the <b>Chassis_Private</b> table of the <b>OVN_Southbound</b> database. It will still update the <b>external_ids:ovn-nb-cfg</b> in the local OVS integration bridge.</dd>
</dl>

<p><i>Options for configuring BFD:</i></p>
<p>These options apply when <b>ovn-controller</b> configures BFD on tunnels interfaces.</p>
<dl> 
<dt><b>options : bfd-min-rx</b>: optional string</dt> 
<dd>BFD option <b>min-rx</b> value to use when configuring BFD on tunnel interfaces.</dd> 
<dt><b>options : bfd-decay-min-rx</b>: optional string</dt> 
<dd>BFD option <b>decay-min-rx</b> value to use when configuring BFD on tunnel interfaces.</dd> 
<dt><b>options : bfd-min-tx</b>: optional string</dt> 
<dd>BFD option <b>min-tx</b> value to use when configuring BFD on tunnel interfaces.</dd> 
<dt><b>options : bfd-mult</b>: optional string</dt> 
<dd>BFD option <b>mult</b> value to use when configuring BFD on tunnel interfaces.</dd> 
<dt><b>options : debug_drop_domain_id</b>: optional string</dt> 
<dd>If set to a 8-bit number and if <b>debug_drop_collector_set</b> is also configured, <b>ovn-controller</b> will add a <b>sample</b> action to every flow that does not come from a logical flow that contains a ’drop’ action. The 8 most significant bits of the observation_domain_id field will be those specified in the <b> debug_drop_domain_id</b>. The 24 least significant bits of the observation_domain_id field will be zero.</dd> 
 
<dd>The observation_point_id will be set to the OpenFlow table number.</dd> 
<dt><b>options : debug_drop_collector_set</b>: optional string</dt> 
<dd>If set to a 32-bit number <b>ovn-controller</b> will add a <b>sample</b> action to every flow that does not come from a logical flow that contains a ’drop’ action. The sample action will have the specified collector_set_id. The value must match that of the local OVS configuration as described in <b><a href="/docs/linux/man/7-ovs-actions/">ovs-actions</a></b>(7).</dd>
</dl>

<p><i>Options for configuring ovn-sbctl:</i></p>
<p>These options apply when <b>ovn-sbctl</b> connects to OVN Southbound database.</p>
<dl> 
<dt><b>options : sbctl_probe_interval</b>: optional string</dt> 
<dd>The inactivity probe interval of the connection to the OVN Southbound database from <b>ovn-sbctl</b> utility, in milliseconds. If the value is zero, it disables the connection keepalive feature.</dd> 
 
<dd>If the value is nonzero, then it will be forced to a value of at least 1000 ms.</dd> 
 
<dd>If the value is less than zero, then the default inactivity probe interval for <b>ovn-sbctl</b> would be left intact (120000 ms).</dd>
</dl>

<p><i>Connection Options:</i></p>
<dl> 
<dt><b>connections</b>: set of <b>Connection</b>s</dt> 
<dd>Database clients to which the Open vSwitch database server should connect or on which it should listen, along with options for how these connections should be configured. See the <b>Connection</b> table for more information.</dd> 
<dt><b>ssl</b>: optional <b>SSL</b></dt> 
<dd>Global SSL/TLS configuration.</dd>
</dl>

<p><i>Security Configurations:</i></p>
<dl> 
<dt><b>ipsec</b>: boolean</dt> 
<dd>Tunnel encryption configuration. If this column is set to be true, all OVN tunnels will be encrypted with IPsec.</dd>
</dl> <h2>Chassis TABLE</h2>
<p>Each row in this table represents a hypervisor or gateway (a chassis) in the physical network. Each chassis, via <b>ovn-controller</b>/<b>ovn-controller-vtep</b>, adds and updates its own row, and keeps a copy of the remaining rows to determine how to reach other hypervisors.</p>
<p>When a chassis shuts down gracefully, it should remove its own row. (This is not critical because resources hosted on the chassis are equally unreachable regardless of whether the row is present.) If a chassis shuts down permanently without removing its row, some kind of manual or automatic cleanup is eventually needed; we can devise a process for that as necessary.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>hostname</b></dt> 
<dd>string</dd> 
<dt><b>nb_cfg</b></dt> 
<dd>integer</dd> 
<dt><b>other_config : ovn-bridge-mappings</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : datapath-type</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : iface-types</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : ovn-cms-options</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : is-interconn</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : is-remote</b></dt> 
<dd>optional string</dd> 
<dt><b>transport_zones</b></dt> 
<dd>set of strings</dd> 
<dt><b>other_config : ovn-chassis-mac-mappings</b></dt> 
<dd>optional string</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl><dl> 
<dt><i>Encapsulation Configuration:</i></dt> 

</dl>
<dl> 
<dt><b>encaps</b></dt> 
<dd>set of 1 or more <b>Encap</b>s</dd>
</dl><dl> 
<dt><i>Gateway Configuration:</i></dt> 

</dl>
<dl> 
<dt><b>vtep_logical_switches</b></dt> 
<dd>set of strings</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>OVN does not prescribe a particular format for chassis names. ovn-controller populates this column using <b>external_ids:system-id</b> in the Open_vSwitch database’s <b>Open_vSwitch</b> table. ovn-controller-vtep populates this column with <b>name</b> in the hardware_vtep database’s <b>Physical_Switch</b> table.</dd> 
<dt><b>hostname</b>: string</dt> 
<dd>The hostname of the chassis, if applicable. ovn-controller will populate this column with the hostname of the host it is running on. ovn-controller-vtep will leave this column empty.</dd> 
<dt><b>nb_cfg</b>: integer</dt> 
<dd>Deprecated. This column is replaced by the <b>nb_cfg</b> column of the <b>Chassis_Private</b> table.</dd> 
<dt><b>other_config : ovn-bridge-mappings</b>: optional string</dt> 
<dd><b>ovn-controller</b> populates this key with the set of bridge mappings it has been configured to use. Other applications should treat this key as read-only. See <b>ovn-controller</b>(8) for more information.</dd> 
<dt><b>other_config : datapath-type</b>: optional string</dt> 
<dd><b>ovn-controller</b> populates this key with the datapath type configured in the <b>datapath_type</b> column of the Open_vSwitch database’s <b>Bridge</b> table. Other applications should treat this key as read-only. See <b>ovn-controller</b>(8) for more information.</dd> 
<dt><b>other_config : iface-types</b>: optional string</dt> 
<dd><b>ovn-controller</b> populates this key with the interface types configured in the <b>iface_types</b> column of the Open_vSwitch database’s <b>Open_vSwitch</b> table. Other applications should treat this key as read-only. See <b>ovn-controller</b>(8) for more information.</dd> 
<dt><b>other_config : ovn-cms-options</b>: optional string</dt> 
<dd><b>ovn-controller</b> populates this key with the set of options configured in the <b>external_ids:ovn-cms-options</b> column of the Open_vSwitch database’s <b>Open_vSwitch</b> table. See <b>ovn-controller</b>(8) for more information.</dd> 
<dt><b>other_config : is-interconn</b>: optional string</dt> 
<dd><b>ovn-controller</b> populates this key with the setting configured in the <b>external_ids:ovn-is-interconn</b> column of the Open_vSwitch database’s <b>Open_vSwitch</b> table. If set to true, the chassis is used as an interconnection gateway. See <b>ovn-controller</b>(8) for more information.</dd> 
<dt><b>other_config : is-remote</b>: optional string</dt> 
<dd><b>ovn-ic</b> set this key to true for remote interconnection gateway chassises learned from the interconnection southbound database. See <b>ovn-ic</b>(8) for more information.</dd> 
<dt><b>transport_zones</b>: set of strings</dt> 
<dd><b>ovn-controller</b> populates this key with the transport zones configured in the <b>external_ids:ovn-transport-zones</b> column of the Open_vSwitch database’s <b>Open_vSwitch</b> table. See <b>ovn-controller</b>(8) for more information.</dd> 
<dt><b>other_config : ovn-chassis-mac-mappings</b>: optional string</dt> 
<dd><b>ovn-controller</b> populates this key with the set of options configured in the <b>external_ids:ovn-chassis-mac-mappings</b> column of the Open_vSwitch database’s <b>Open_vSwitch</b> table. See <b>ovn-controller</b>(8) for more information.</dd>
</dl>

<p><i>Common Columns:</i></p>
<p>The overall purpose of these columns is described under <b>Common</b> <b>Columns</b> at the beginning of this document.</p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 

</dl>

<p><i>Encapsulation Configuration:</i></p>
<p>OVN uses encapsulation to transmit logical dataplane packets between chassis.</p>
<dl> 
<dt><b>encaps</b>: set of 1 or more <b>Encap</b>s</dt> 
<dd>Points to supported encapsulation configurations to transmit logical dataplane packets to this chassis. Each entry is a <b>Encap</b> record that describes the configuration.</dd>
</dl>

<p><i>Gateway Configuration:</i></p>
<p>A <i>gateway</i> is a chassis that forwards traffic between the OVN-managed part of a logical network and a physical VLAN, extending a tunnel-based logical network into a physical network. Gateways are typically dedicated nodes that do not host VMs and will be controlled by <b>ovn-controller-vtep</b>.</p>
<dl> 
<dt><b>vtep_logical_switches</b>: set of strings</dt> 
<dd>Stores all VTEP logical switch names connected by this gateway chassis. The <b>Port_Binding</b> table entry with <b>options</b>:<b>vtep-physical-switch</b> equal <b>Chassis</b> <b>name</b>, and <b>options</b>:<b>vtep-logical-switch</b> value in <b>Chassis</b> <b>vtep_logical_switches</b>, will be associated with this <b>Chassis</b>.</dd>
</dl> <h2>Chassis_Private TABLE</h2>
<p>Each row in this table maintains per chassis private data that are accessed only by the owning chassis (write only) and ovn-northd, not by any other chassis. These data are stored in this separate table instead of the <b>Chassis</b> table for performance considerations: the rows in this table can be conditionally monitored by chassises so that each chassis only get update notifications for its own row, to avoid unnecessary chassis private data update flooding in a large scale deployment.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>chassis</b></dt> 
<dd>optional weak reference to <b>Chassis</b></dd> 
<dt><b>nb_cfg</b></dt> 
<dd>integer</dd> 
<dt><b>nb_cfg_timestamp</b></dt> 
<dd>integer</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>The name of the chassis that owns these chassis-private data.</dd> 
<dt><b>chassis</b>: optional weak reference to <b>Chassis</b></dt> 
<dd>The reference to <b>Chassis</b> table for the chassis that owns these chassis-private data.</dd> 
<dt><b>nb_cfg</b>: integer</dt> 
<dd>Sequence number for the configuration. When <b>ovn-controller</b> updates the configuration of a chassis from the contents of the southbound database, it copies <b>nb_cfg</b> from the <b>SB_Global</b> table into this column.</dd> 
<dt><b>nb_cfg_timestamp</b>: integer</dt> 
<dd>The timestamp when <b>ovn-controller</b> finishes processing the change corresponding to <b>nb_cfg</b>.</dd>
</dl>

<p><i>Common Columns:</i></p>
<p>The overall purpose of these columns is described under <b>Common</b> <b>Columns</b> at the beginning of this document.</p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 

</dl> <h2>Encap TABLE</h2>
<p>The <b>encaps</b> column in the <b>Chassis</b> table refers to rows in this table to identify how OVN may transmit logical dataplane packets to this chassis. Each chassis, via <b>ovn-controller</b>(8) or <b>ovn-controller-vtep</b>(8), adds and updates its own rows and keeps a copy of the remaining rows to determine how to reach other chassis.</p> <h3>Summary:</h3>
<dl> 
<dt><b>type</b></dt> 
<dd>string, either <b>geneve</b> or <b>vxlan</b></dd> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>options : csum</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : dst_port</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>options : is_default</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>ip</b></dt> 
<dd>string</dd> 
<dt><b>chassis_name</b></dt> 
<dd>string</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>type</b>: string, either <b>geneve</b> or <b>vxlan</b></dt> 
<dd>The encapsulation to use to transmit packets to this chassis. Hypervisors and gateways must use <b>geneve</b> or <b>vxlan</b>.</dd> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>Options for configuring the encapsulation, which may be <b>type</b> specific.</dd> 
<dt><b>options : csum</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd><b>csum</b> indicates whether this chassis can transmit and receive packets that include checksums with reasonable performance. It hints to senders transmitting data to this chassis that they should use checksums to protect OVN metadata. <b>ovn-controller</b> populates this key with the value defined in <b>external_ids:ovn-encap-csum</b> column of the Open_vSwitch database’s <b>Open_vSwitch</b> table. Other applications should treat this key as read-only. See <b>ovn-controller</b>(8) for more information.</dd> 
 
<dd>In terms of performance, checksumming actually significantly increases throughput in most common cases when running on Linux based hosts without NICs supporting encapsulation hardware offload (around 60% for bulk traffic). The reason is that generally all NICs are capable of offloading transmitted and received TCP/UDP checksums (viewed as ordinary data packets and not as tunnels). The benefit comes on the receive side where the validated outer checksum can be used to additionally validate an inner checksum (such as TCP), which in turn allows aggregation of packets to be more efficiently handled by the rest of the stack.</dd> 
 
<dd>Not all devices see such a benefit. The most notable exception is hardware VTEPs. These devices are designed to not buffer entire packets in their switching engines and are therefore unable to efficiently compute or validate full packet checksums. In addition certain versions of the Linux kernel are not able to fully take advantage of encapsulation NIC offloads in the presence of checksums. (This is actually a pretty narrow corner case though: earlier versions of Linux don’t support encapsulation offloads at all and later versions support both offloads and checksums well.)</dd> 
 
<dd><b>csum</b> defaults to <b>false</b> for hardware VTEPs and <b>true</b> for all other cases.</dd> 
 
<dd>This option applies to <b>geneve</b> and <b>vxlan</b> encapsulations.</dd> 
<dt><b>options : dst_port</b>: optional string, containing an integer</dt> 
<dd>If set, overrides the UDP destination port.</dd> 
<dt><b>options : is_default</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>When there are multiple encaps for a chassis with different IPs, this option indicates if the encap is the default one that matches the IP in <b>external_ids:ovn-encap-ip-default</b> column of the Open_vSwitch database’s <b>Open_vSwitch</b> table.</dd> 
<dt><b>ip</b>: string</dt> 
<dd>The IPv4 address of the encapsulation tunnel endpoint.</dd> 
<dt><b>chassis_name</b>: string</dt> 
<dd>The name of the chassis that created this encap.</dd>
</dl> <h2>Address_Set TABLE</h2>
<p>This table contains address sets synced from the <b>Address_Set</b> table in the <b>OVN_Northbound</b> database and address sets generated from the <b>Port_Group</b> table in the <b>OVN_Northbound</b> database.</p>
<p>See the documentation for the <b>Address_Set</b> table and <b>Port_Group</b> table in the <b>OVN_Northbound</b> database for details.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>addresses</b></dt> 
<dd>set of strings</dd> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
 
<dt><b>addresses</b>: set of strings</dt> 
 
<dt><b>options</b>: map of string-string pairs</dt> 

</dl> <h2>Port_Group TABLE</h2>
<p>This table contains names for the logical switch ports in the <b>OVN_Northbound</b> database that belongs to the same group that is defined in <b>Port_Group</b> in the <b>OVN_Northbound</b> database.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>ports</b></dt> 
<dd>set of strings</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
 
<dt><b>ports</b>: set of strings</dt> 

</dl> <h2>Logical_Flow TABLE</h2>
<p>Each row in this table represents one logical flow. <b>ovn-northd</b> populates this table with logical flows that implement the L2 and L3 topologies specified in the <b>OVN_Northbound</b> database. Each hypervisor, via <b>ovn-controller</b>, translates the logical flows into OpenFlow flows specific to its hypervisor and installs them into Open vSwitch.</p>
<p>Logical flows are expressed in an OVN-specific format, described here. A logical datapath flow is much like an OpenFlow flow, except that the flows are written in terms of logical ports and logical datapaths instead of physical ports and physical datapaths. Translation between logical and physical flows helps to ensure isolation between logical datapaths. (The logical flow abstraction also allows the OVN centralized components to do less work, since they do not have to separately compute and push out physical flows to each chassis.)</p>
<p>The default action when no flow matches is to drop packets.</p>
<p><b>Architectural Logical Life Cycle of a Packet</b></p>
<p>This following description focuses on the life cycle of a packet through a logical datapath, ignoring physical details of the implementation. Please refer to <b>Architectural Physical Life Cycle of a Packet</b> in <b>ovn-architecture</b>(7) for the physical information.</p>
<p>The description here is written as if OVN itself executes these steps, but in fact OVN (that is, <b>ovn-controller</b>) programs Open vSwitch, via OpenFlow and OVSDB, to execute them on its behalf.</p>
<p>At a high level, OVN passes each packet through the logical datapath’s logical ingress pipeline, which may output the packet to one or more logical port or logical multicast groups. For each such logical output port, OVN passes the packet through the datapath’s logical egress pipeline, which may either drop the packet or deliver it to the destination. Between the two pipelines, outputs to logical multicast groups are expanded into logical ports, so that the egress pipeline only processes a single logical output port at a time. Between the two pipelines is also where, when necessary, OVN encapsulates a packet in a tunnel (or tunnels) to transmit to remote hypervisors.</p>
<p>In more detail, to start, OVN searches the <b>Logical_Flow</b> table for a row with correct <b>logical_datapath</b> or a <b>logical_dp_group</b>, a <b>pipeline</b> of <b>ingress</b>, a <b>table_id</b> of 0, and a <b>match</b> that is true for the packet. If none is found, OVN drops the packet. If OVN finds more than one, it chooses the match with the highest <b>priority</b>. Then OVN executes each of the actions specified in the row’s <b>actions</b> column, in the order specified. Some actions, such as those to modify packet headers, require no further details. The <b>next</b> and <b>output</b> actions are special.</p>
<p>The <b>next</b> action causes the above process to be repeated recursively, except that OVN searches for <b>table_id</b> of 1 instead of 0. Similarly, any <b>next</b> action in a row found in that table would cause a further search for a <b>table_id</b> of 2, and so on. When recursive processing completes, flow control returns to the action following <b>next</b>.</p>
<p>The <b>output</b> action also introduces recursion. Its effect depends on the current value of the <b>outport</b> field. Suppose <b>outport</b> designates a logical port. First, OVN compares <b>inport</b> to <b>outport</b>; if they are equal, it treats the <b>output</b> as a no-op by default. In the common case, where they are different, the packet enters the egress pipeline. This transition to the egress pipeline discards register data, e.g. <b>reg0</b> ... <b>reg9</b> and connection tracking state, to achieve uniform behavior regardless of whether the egress pipeline is on a different hypervisor (because registers aren’t preserve across tunnel encapsulation).</p>
<p>To execute the egress pipeline, OVN again searches the <b>Logical_Flow</b> table for a row with correct <b>logical_datapath</b> or a <b>logical_dp_group</b>, a <b>table_id</b> of 0, a <b>match</b> that is true for the packet, but now looking for a <b>pipeline</b> of <b>egress</b>. If no matching row is found, the output becomes a no-op. Otherwise, OVN executes the actions for the matching flow (which is chosen from multiple, if necessary, as already described).</p>
<p>In the <b>egress</b> pipeline, the <b>next</b> action acts as already described, except that it, of course, searches for <b>egress</b> flows. The <b>output</b> action, however, now directly outputs the packet to the output port (which is now fixed, because <b>outport</b> is read-only within the egress pipeline).</p>
<p>The description earlier assumed that <b>outport</b> referred to a logical port. If it instead designates a logical multicast group, then the description above still applies, with the addition of fan-out from the logical multicast group to each logical port in the group. For each member of the group, OVN executes the logical pipeline as described, with the logical output port replaced by the group member.</p>
<p><b>Pipeline Stages</b></p>
<p><b>ovn-northd</b> populates the <b>Logical_Flow</b> table with the logical flows described in detail in <b>ovn-northd</b>(8).</p> <h3>Summary:</h3>
<dl> 
<dt><b>logical_datapath</b></dt> 
<dd>optional <b>Datapath_Binding</b></dd> 
<dt><b>logical_dp_group</b></dt> 
<dd>optional <b>Logical_DP_Group</b></dd> 
<dt><b>pipeline</b></dt> 
<dd>string, either <b>egress</b> or <b>ingress</b></dd> 
<dt><b>table_id</b></dt> 
<dd>integer, in range 0 to 34</dd> 
<dt><b>priority</b></dt> 
<dd>integer, in range 0 to 65,535</dd> 
<dt><b>match</b></dt> 
<dd>string</dd> 
<dt><b>actions</b></dt> 
<dd>string</dd> 
<dt><b>tags</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>controller_meter</b></dt> 
<dd>optional string</dd> 
<dt><b>flow_desc</b></dt> 
<dd>optional string</dd> 
<dt><b>external_ids : stage-name</b></dt> 
<dd>optional string</dd> 
<dt><b>external_ids : stage-hint</b></dt> 
<dd>optional string, containing an uuid</dd> 
<dt><b>external_ids : source</b></dt> 
<dd>optional string</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>logical_datapath</b>: optional <b>Datapath_Binding</b></dt> 
<dd>The logical datapath to which the logical flow belongs.</dd> 
<dt><b>logical_dp_group</b>: optional <b>Logical_DP_Group</b></dt> 
<dd>The group of logical datapaths to which the logical flow belongs. This means that the same logical flow belongs to all datapaths in a group.</dd> 
<dt><b>pipeline</b>: string, either <b>egress</b> or <b>ingress</b></dt> 
<dd>The primary flows used for deciding on a packet’s destination are the <b>ingress</b> flows. The <b>egress</b> flows implement ACLs. See <b>Logical Life Cycle of a Packet</b>, above, for details.</dd> 
<dt><b>table_id</b>: integer, in range 0 to 34</dt> 
<dd>The stage in the logical pipeline, analogous to an OpenFlow table number.</dd> 
<dt><b>priority</b>: integer, in range 0 to 65,535</dt> 
<dd>The flow’s priority. Flows with numerically higher priority take precedence over those with lower. If two logical datapath flows with the same priority both match, then the one actually applied to the packet is undefined.</dd> 
<dt><b>match</b>: string</dt> 
<dd>A matching expression. OVN provides a superset of OpenFlow matching capabilities, using a syntax similar to Boolean expressions in a programming language.</dd> 
 
<dd>The most important components of match expression are <i>comparisons</i> between <i>symbols</i> and <i>constants</i>, e.g. <b>ip4.dst == 192.168.0.1</b>, <b>ip.proto == 6</b>, <b>arp.op == 1</b>, <b>eth.type ==</b> <b>0x800</b>. The logical AND operator <b>&amp;&amp;</b> and logical OR operator <b>||</b> can combine comparisons into a larger expression.</dd> 
 
<dd>Matching expressions also support parentheses for grouping, the logical NOT prefix operator <b>!</b>, and literals <b>0</b> and <b>1</b> to express ``false’’ or ``true,’’ respectively. The latter is useful by itself as a catch-all expression that matches every packet.</dd> 
 
<dd>Match expressions also support a kind of function syntax. The following functions are supported:</dd>
</dl> <dl> 
<dt><b>is_chassis_resident(</b><i>lport</i><b>)</b></dt> 
<dd>Evaluates to true on a chassis on which logical port <i>lport</i> (a quoted string) resides, and to false elsewhere. This function was introduced in OVN 2.7.</dd>
<dd><b>Symbols</b></dd> 
 
<dd><b>Type</b>. Symbols have <i>integer</i> or <i>string</i> type. Integer symbols have a <i>width</i> in bits.</dd> 
 
<dd><b>Kinds</b>. There are three kinds of symbols:</dd></dl> <dl> 
<dt>•</dt> 
<dd><i>Fields</i>. A field symbol represents a packet header or metadata field. For example, a field named <b>vlan.tci</b> might represent the VLAN TCI field in a packet.</dd>
<dd>A field symbol can have integer or string type. Integer fields can be nominal or ordinal (see <b>Level of Measurement</b>, below).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><i>Subfields</i>. A subfield represents a subset of bits from a larger field. For example, a field <b>vlan.vid</b> might be defined as an alias for <b>vlan.tci[0..11]</b>. Subfields are provided for syntactic convenience, because it is always possible to instead refer to a subset of bits from a field directly.</dd>
<dd>Only ordinal fields (see <b>Level of Measurement</b>, below) may have subfields. Subfields are always ordinal.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><i>Predicates</i>. A predicate is shorthand for a Boolean expression. Predicates may be used much like 1-bit fields. For example, <b>ip4</b> might expand to <b>eth.type ==</b> <b>0x800</b>. Predicates are provided for syntactic convenience, because it is always possible to instead specify the underlying expression directly.</dd>
<dd>A predicate whose expansion refers to any nominal field or predicate (see <b>Level of Measurement</b>, below) is nominal; other predicates have Boolean level of measurement.</dd><dd><b>Level of Measurement</b>. See http://en.wikipedia.org/wiki/Level_of_measurement for the statistical concept on which this classification is based. There are three levels:</dd></dl> <dl> 
<dt>•</dt> 
<dd><i>Ordinal</i>. In statistics, ordinal values can be ordered on a scale. OVN considers a field (or subfield) to be ordinal if its bits can be examined individually. This is true for the OpenFlow fields that OpenFlow or Open vSwitch makes ``maskable.’’</dd>
<dd>Any use of a ordinal field may specify a single bit or a range of bits, e.g. <b>vlan.tci[13..15]</b> refers to the PCP field within the VLAN TCI, and <b>eth.dst[40]</b> refers to the multicast bit in the Ethernet destination address.</dd> 
 
<dd>OVN supports all the usual arithmetic relations (<b>==</b>, <b>!=</b>, <b>&lt;</b>, <b>&lt;=</b>, <b>&gt;</b>, and <b>&gt;=</b>) on ordinal fields and their subfields, because OVN can implement these in OpenFlow and Open vSwitch as collections of bitwise tests.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><i>Nominal</i>. In statistics, nominal values cannot be usefully compared except for equality. This is true of OpenFlow port numbers, Ethernet types, and IP protocols are examples: all of these are just identifiers assigned arbitrarily with no deeper meaning. In OpenFlow and Open vSwitch, bits in these fields generally aren’t individually addressable.</dd>
<dd>OVN only supports arithmetic tests for equality on nominal fields, because OpenFlow and Open vSwitch provide no way for a flow to efficiently implement other comparisons on them. (A test for inequality can be sort of built out of two flows with different priorities, but OVN matching expressions always generate flows with a single priority.)</dd> 
 
<dd>String fields are always nominal.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><i>Boolean</i>. A nominal field that has only two values, 0 and 1, is somewhat exceptional, since it is easy to support both equality and inequality tests on such a field: either one can be implemented as a test for 0 or 1.</dd>
<dd>Only predicates (see above) have a Boolean level of measurement.</dd> 
 
<dd>This isn’t a standard level of measurement.</dd><dd><b>Prerequisites</b>. Any symbol can have prerequisites, which are additional condition implied by the use of the symbol. For example, For example, <b>icmp4.type</b> symbol might have prerequisite <b>icmp4</b>, which would cause an expression <b>icmp4.type ==</b> <b>0</b> to be interpreted as <b>icmp4.type == 0 &amp;&amp;</b> <b>icmp4</b>, which would in turn expand to <b>icmp4.type == 0</b> <b>&amp;&amp; eth.type == 0x800 &amp;&amp; ip4.proto == 1</b> (assuming <b>icmp4</b> is a predicate defined as suggested under <b>Types</b> above).</dd> 
 
<dd><b>Relational operators</b></dd> 
 
<dd>All of the standard relational operators <b>==</b>, <b>!=</b>, <b>&lt;</b>, <b>&lt;=</b>, <b>&gt;</b>, and <b>&gt;=</b> are supported. Nominal fields support only <b>==</b> and <b>!=</b>, and only in a positive sense when outer <b>!</b> are taken into account, e.g. given string field <b>inport</b>, <b>inport ==</b> <b>&quot;eth0&quot;</b> and <b>!(inport != &quot;eth0&quot;)</b> are acceptable, but not <b>inport != &quot;eth0&quot;</b>.</dd> 
 
<dd>The implementation of <b>==</b> (or <b>!=</b> when it is negated), is more efficient than that of the other relational operators.</dd> 
 
<dd><b>Constants</b></dd> 
 
<dd>Integer constants may be expressed in decimal, hexadecimal prefixed by <b>0x</b>, or as dotted-quad IPv4 addresses, IPv6 addresses in their standard forms, or Ethernet addresses as colon-separated hex digits. A constant in any of these forms may be followed by a slash and a second constant (the mask) in the same form, to form a masked constant. IPv4 and IPv6 masks may be given as integers, to express CIDR prefixes.</dd> 
 
<dd>String constants have the same syntax as quoted strings in JSON (thus, they are Unicode strings).</dd> 
 
<dd>Some operators support sets of constants written inside curly braces <b>{</b> ... <b>}</b>. Commas between elements of a set, and after the last elements, are optional. With <b>==</b>, ``<b></b><i>field</i><b> == { </b><i>constant1</i><b>,</b> <b></b><i>constant2</i><b>,</b> ... <b>}</b>’’ is syntactic sugar for ``<b></b><i>field</i><b> == </b><i>constant1</i><b> ||</b> <b></b><i>field</i><b> == </b><i>constant2</i><b> || </b>...<b></b>. Similarly, ``<b></b><i>field</i><b> != { </b><i>constant1</i><b>,</b> <b></b><i>constant2</i><b>, </b>...<b> }</b>’’ is equivalent to ``<b></b><i>field</i><b> != </b><i>constant1</i><b> &amp;&amp;</b> <b></b><i>field</i><b> != </b><i>constant2</i><b> &amp;&amp;</b> <b></b>...<b></b>’’.</dd> 
 
<dd>You may refer to a set of IPv4, IPv6, or MAC addresses stored in the <b>Address_Set</b> table by its <b>name</b>. An <b>Address_Set</b> with a name of <b>set1</b> can be referred to as <b>$set1</b>.</dd> 
 
<dd>You may refer to a group of logical switch ports stored in the <b>Port_Group</b> table by its <b>name</b>. An <b>Port_Group</b> with a name of <b>port_group1</b> can be referred to as <b>@port_group1</b>.</dd> 
 
<dd>Additionally, you may refer to the set of addresses belonging to a group of logical switch ports stored in the <b>Port_Group</b> table by its <b>name</b> followed by a suffix ’_ip4’/’_ip6’. The IPv4 address set of a <b>Port_Group</b> with a name of <b>port_group1</b> can be referred to as <b>$port_group1_ip4</b>, and the IPv6 address set of the same <b>Port_Group</b> can be referred to as <b>$port_group1_ip6</b></dd> 
 
<dd><b>Miscellaneous</b></dd> 
 
<dd>Comparisons may name the symbol or the constant first, e.g. <b>tcp.src == 80</b> and <b>80 == tcp.src</b> are both acceptable.</dd> 
 
<dd>Tests for a range may be expressed using a syntax like <b>1024 &lt;=</b> <b>tcp.src &lt;= 49151</b>, which is equivalent to <b>1024 &lt;=</b> <b>tcp.src &amp;&amp; tcp.src &lt;= 49151</b>.</dd> 
 
<dd>For a one-bit field or predicate, a mention of its name is equivalent to <b></b><i>symobl</i><b> == 1</b>, e.g. <b>vlan.present</b> is equivalent to <b>vlan.present == 1</b>. The same is true for one-bit subfields, e.g. <b>vlan.tci[12]</b>. There is no technical limitation to implementing the same for ordinal fields of all widths, but the implementation is expensive enough that the syntax parser requires writing an explicit comparison against zero to make mistakes less likely, e.g. in <b>tcp.src != 0</b> the comparison against 0 is required.</dd> 
 
<dd><b>Operator precedence</b> is as shown below, from highest to lowest. There are two exceptions where parentheses are required even though the table would suggest that they are not: <b>&amp;&amp;</b> and <b>||</b> require parentheses when used together, and <b>!</b> requires parentheses when applied to a relational expression. Thus, in <b>(eth.type == 0x800 || eth.type == 0x86dd)</b> <b>&amp;&amp; ip.proto == 6</b> or <b>!(arp.op == 1)</b>, the parentheses are mandatory.</dd></dl> <ul> <li><b>()</b></li> <li><b>== != &lt; &lt;= &gt; &gt;=</b></li> <li><b>!</b></li> <li><b>&amp;&amp; ||</b></li>
</ul> <dl> 
 
<dd><b>Comments</b> may be introduced by <b>//</b>, which extends to the next new-line. Comments within a line may be bracketed by <b>/*</b> and <b>*/</b>. Multiline comments are not supported.</dd> 
 
<dd><b>Symbols</b></dd> 
 
<dd>Most of the symbols below have integer type. Only <b>inport</b> and <b>outport</b> have string type. <b>inport</b> names a logical port. Thus, its value is a <b>logical_port</b> name from the <b>Port_Binding</b> table. <b>outport</b> may name a logical port, as <b>inport</b>, or a logical multicast group defined in the <b>Multicast_Group</b> table. For both symbols, only names within the flow’s logical datapath may be used.</dd> 
 
<dd>The <b>reg</b><i>X</i> symbols are 32-bit integers. The <b>xxreg</b><i>X</i> symbols are 128-bit integers, which overlay four of the 32-bit registers: <b>xxreg0</b> overlays <b>reg0</b> through <b>reg3</b>, with <b>reg0</b> supplying the most-significant bits of <b>xxreg0</b> and <b>reg3</b> the least-significant. <b>xxreg1</b> similarly overlays <b>reg4</b> through <b>reg7</b>.</dd>
</dl> <ul> <li><b>reg0</b>...<b>reg9</b></li> <li><b>xxreg0</b> <b>xxreg1</b></li> <li><b>inport</b> <b>outport</b></li> <li><b>flags.loopback</b></li> <li><b>pkt.mark</b></li> <li><b>eth.src</b> <b>eth.dst</b> <b>eth.type</b></li> <li><b>vlan.tci</b> <b>vlan.vid</b> <b>vlan.pcp</b> <b>vlan.present</b></li> <li><b>ip.proto</b> <b>ip.dscp</b> <b>ip.ecn</b> <b>ip.ttl</b> <b>ip.frag</b></li> <li><b>ip4.src</b> <b>ip4.dst</b></li> <li><b>ip6.src</b> <b>ip6.dst</b> <b>ip6.label</b></li> <li><b>arp.op</b> <b>arp.spa</b> <b>arp.tpa</b> <b>arp.sha</b> <b>arp.tha</b></li> <li><b>rarp.op</b> <b>rarp.spa</b> <b>rarp.tpa</b> <b>rarp.sha</b> <b>rarp.tha</b></li> <li><b>tcp.src</b> <b>tcp.dst</b> <b>tcp.flags</b></li> <li><b>udp.src</b> <b>udp.dst</b></li> <li><b>sctp.src</b> <b>sctp.dst</b></li> <li><b>icmp4.type</b> <b>icmp4.code</b></li> <li><b>icmp6.type</b> <b>icmp6.code</b></li> <li><b>nd.target</b> <b>nd.sll</b> <b>nd.tll</b></li> <li><b>ct_mark</b> <b>ct_label</b></li> <li><b>ct_state</b>, which has several Boolean subfields. The <b>ct_next</b> action initializes the following subfields:</li>
</ul> <ul> <li><b>ct.trk</b>: Always set to true by <b>ct_next</b> to indicate that connection tracking has taken place. All other <b>ct</b> subfields have <b>ct.trk</b> as a prerequisite.</li> <li><b>ct.new</b>: True for a new flow</li> <li><b>ct.est</b>: True for an established flow</li> <li><b>ct.rel</b>: True for a related flow</li> <li><b>ct.rpl</b>: True for a reply flow</li> <li><b>ct.inv</b>: True for a connection entry in a bad state</li>
</ul> <dl> 
 
<dd>The <b>ct_dnat</b>, <b>ct_snat</b>, and <b>ct_lb_mark</b> actions initialize the following subfields:</dd>
</dl> <ul> <li><b>ct.dnat</b>: True for a packet whose destination IP address has been changed.</li> <li><b>ct.snat</b>: True for a packet whose source IP address has been changed.</li>
</ul> <dl> 
 
<dd>The following predicates are supported:</dd>
</dl> <ul> <li><b>eth.bcast</b> expands to <b>eth.dst == ff:ff:ff:ff:ff:ff</b></li> <li><b>eth.mcast</b> expands to <b>eth.dst[40]</b></li> <li><b>eth.mcastv6</b> expands to <b>eth.dst[32..47] == 0x3333</b></li> <li><b>vlan.present</b> expands to <b>vlan.tci[12]</b></li> <li><b>ip4</b> expands to <b>eth.type == 0x800</b></li> <li><b>ip4.src_mcast</b> expands to <b>ip4.src[28..31] == 0xe</b></li> <li><b>ip4.mcast</b> expands to <b>ip4.dst[28..31] == 0xe</b></li> <li><b>ip6</b> expands to <b>eth.type == 0x86dd</b></li> <li><b>ip</b> expands to <b>ip4 || ip6</b></li> <li><b>icmp4</b> expands to <b>ip4 &amp;&amp; ip.proto == 1</b></li> <li><b>icmp6</b> expands to <b>ip6 &amp;&amp; ip.proto == 58</b></li> <li><b>icmp</b> expands to <b>icmp4 || icmp6</b></li> <li><b>ip.is_frag</b> expands to <b>ip.frag[0]</b></li> <li><b>ip.later_frag</b> expands to <b>ip.frag[1]</b></li> <li><b>ip.first_frag</b> expands to <b>ip.is_frag &amp;&amp; !ip.later_frag</b></li> <li><b>arp</b> expands to <b>eth.type == 0x806</b></li> <li><b>rarp</b> expands to <b>eth.type == 0x8035</b></li> <li><b>ip6.mcast</b> expands to <b>eth.mcastv6 &amp;&amp; ip6.dst[120..127] == 0xff</b></li> <li><b>nd</b> expands to <b>icmp6.type == {135, 136} &amp;&amp; icmp6.code == 0 &amp;&amp; ip.ttl == 255</b></li> <li><b>nd_ns</b> expands to <b>icmp6.type == 135 &amp;&amp; icmp6.code == 0 &amp;&amp; ip.ttl == 255</b></li> <li><b>nd_ns_mcast</b> expands to <b>ip6.mcast &amp;&amp; icmp6.type == 135 &amp;&amp; icmp6.code == 0 &amp;&amp; ip.ttl == 255</b></li> <li><b>nd_na</b> expands to <b>icmp6.type == 136 &amp;&amp; icmp6.code == 0 &amp;&amp; ip.ttl == 255</b></li> <li><b>nd_rs</b> expands to <b>icmp6.type == 133 &amp;&amp;</b> <b>icmp6.code == 0 &amp;&amp; ip.ttl == 255</b></li> <li><b>nd_ra</b> expands to <b>icmp6.type == 134 &amp;&amp;</b> <b>icmp6.code == 0 &amp;&amp; ip.ttl == 255</b></li> <li><b>tcp</b> expands to <b>ip.proto == 6</b></li> <li><b>udp</b> expands to <b>ip.proto == 17</b></li> <li><b>sctp</b> expands to <b>ip.proto == 132</b></li>
</ul> <dl> 
<dt><b>actions</b>: string</dt> 
<dd>Logical datapath actions, to be executed when the logical flow represented by this row is the highest-priority match.</dd> 
 
<dd>Actions share lexical syntax with the <b>match</b> column. An empty set of actions (or one that contains just white space or comments), or a set of actions that consists of just <b>drop;</b>, causes the matched packets to be dropped. Otherwise, the column should contain a sequence of actions, each terminated by a semicolon.</dd> 
 
<dd>The following actions are defined:</dd>
</dl> <dl> 
<dt><b>output;</b></dt> 
<dd>In the ingress pipeline, this action executes the <b>egress</b> pipeline as a subroutine. If <b>outport</b> names a logical port, the egress pipeline executes once; if it is a multicast group, the egress pipeline runs once for each logical port in the group.</dd>
<dd>In the egress pipeline, this action performs the actual output to the <b>outport</b> logical port. (In the egress pipeline, <b>outport</b> never names a multicast group.)</dd> 
 
<dd>By default, output to the input port is implicitly dropped, that is, <b>output</b> becomes a no-op if <b>outport</b> == <b>inport</b>. Occasionally it may be useful to override this behavior, e.g. to send an ARP reply to an ARP request; to do so, use <b>flags.loopback = 1</b> to allow the packet to &quot;hair-pin&quot; back to the input port.</dd></dl>
<dl> 
<dt><b>next;</b></dt> 
<dd></dd> 
<dt><b>next(</b><i>table</i><b>);</b></dt> 
<dd></dd> 
<dt><b>next(pipeline=</b><i>pipeline</i><b>, table=</b><i>table</i><b>);</b></dt> 
<dd>Executes the given logical datapath <i>table</i> in <i>pipeline</i> as a subroutine. The default <i>table</i> is just after the current one. If <i>pipeline</i> is specified, it may be <b>ingress</b> or <b>egress</b>; the default <i>pipeline</i> is the one currently executing. Actions in the both ingress and egress pipeline can use <b>next</b> to jump across the other pipeline. Actions in the ingress pipeline should use <b>next</b> to jump into the specific table of egress pipeline only if it is certain that the packets are local and not tunnelled and wants to skip certain stages in the packet processing.</dd> 
<dt><b></b><i>field</i><b> = </b><i>constant</i><b>;</b></dt> 
<dd>Sets data or metadata field <i>field</i> to constant value <i>constant</i>, e.g. <b>outport = &quot;vif0&quot;;</b> to set the logical output port. To set only a subset of bits in a field, specify a subfield for <i>field</i> or a masked <i>constant</i>, e.g. one may use <b>vlan.pcp[2] = 1;</b> or <b>vlan.pcp = 4/4;</b> to set the most significant bit of the VLAN PCP.</dd>
<dd>Assigning to a field with prerequisites implicitly adds those prerequisites to <b>match</b>; thus, for example, a flow that sets <b>tcp.dst</b> applies only to TCP flows, regardless of whether its <b>match</b> mentions any TCP field.</dd> 
 
<dd>Not all fields are modifiable (e.g. <b>eth.type</b> and <b>ip.proto</b> are read-only), and not all modifiable fields may be partially modified (e.g. <b>ip.ttl</b> must assigned as a whole). The <b>outport</b> field is modifiable in the <b>ingress</b> pipeline but not in the <b>egress</b> pipeline.</dd></dl>
<dl> 
<dt><b></b><i>ovn_field</i><b> = </b><i>constant</i><b>;</b></dt> 
<dd>Sets OVN field <i>ovn_field</i> to constant value <i>constant</i>.</dd>
<dd><b>OVN</b> supports setting the values of certain fields which are not yet supported in OpenFlow to set or modify them.</dd> 
 
<dd>Below are the supported <b>OVN fields</b>:</dd></dl> <dl> 
<dt>•</dt> 
<dd><b>icmp4.frag_mtu</b> <b>icmp6.frag_mtu</b></dd>
<dd>This field sets the low-order 16 bits of the ICMP{4,6} header field that is labelled &quot;unused&quot; in the ICMP specification as defined in the RFC 1191 with the value specified in <i>constant</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>icmp4.inner_ip4.src</b></dd>
<dd>This field rewrites the source IPv4 address carried in the inner (original-packet) IPv4 header that is embedded in the payload of an ICMPv4 error message, setting it to <i>constant</i>. The inner IPv4 header checksum and the outer ICMP checksum are recomputed accordingly. The action has no effect on packets that are not ICMPv4 errors.</dd> 
 
<dd>It can be used by stateless NAT to fix up inbound ICMPv4 errors, for example <b>Fragmentation Needed</b> messages used for Path MTU discovery (RFC 1191). A stateless <b>dnat_and_snat</b> rule rewrites only the outer destination of such an error, while the embedded inner header still carries the external (post-NAT) IP as its source. As a result conntrack in the downstream logical switch cannot correlate the error with the tracked flow. Un-NATing the inner source back to the logical IP lets conntrack relate the error and lets the originating workload honor the PMTU signal.</dd> 
 
<dd>Eg. <b>icmp4.inner_ip4.src = 10.0.0.10;</b></dd></dl> <dl> 
<dt><b></b><i>field1</i><b> = </b><i>field2</i><b>;</b></dt> 
<dd>Sets data or metadata field <i>field1</i> to the value of data or metadata field <i>field2</i>, e.g. <b>reg0 =</b> <b>ip4.src;</b> copies <b>ip4.src</b> into <b>reg0</b>. To modify only a subset of a field’s bits, specify a subfield for <i>field1</i> or <i>field2</i> or both, e.g. <b>vlan.pcp</b> <b>= reg0[0..2];</b> copies the least-significant bits of <b>reg0</b> into the VLAN PCP.</dd>
<dd><i>field1</i> and <i>field2</i> must be the same type, either both string or both integer fields. If they are both integer fields, they must have the same width.</dd> 
 
<dd>If <i>field1</i> or <i>field2</i> has prerequisites, they are added implicitly to <b>match</b>. It is possible to write an assignment with contradictory prerequisites, such as <b>ip4.src = ip6.src[0..31];</b>, but the contradiction means that a logical flow with such an assignment will never be matched.</dd></dl>
<dl> 
<dt><b></b><i>field1</i><b> &lt;-&gt; </b><i>field2</i><b>;</b></dt> 
<dd>Similar to <b></b><i>field1</i><b> = </b><i>field2</i><b>;</b> except that the two values are exchanged instead of copied. Both <i>field1</i> and <i>field2</i> must modifiable.</dd> 
<dt><b>push(</b><i>field</i><b>);</b></dt> 
<dd>Push the value of <i>field</i> to the stack top.</dd> 
<dt><b>pop(</b><i>field</i><b>);</b></dt> 
<dd>Pop the stack top and store the value to <i>field</i>, which must be modifiable.</dd> 
<dt><b>ip.ttl--;</b></dt> 
<dd>Decrements the IPv4 or IPv6 TTL. If this would make the TTL zero or negative, then processing of the packet halts; no further actions are processed. (To properly handle such cases, a higher-priority flow should match on <b>ip.ttl == {0, 1};</b>.)</dd>
<dd><b>Prerequisite:</b> <b>ip</b></dd></dl>
<dl> 
<dt><b>ct_next;</b></dt> 
<dd></dd> 
<dt><b>ct_next(dnat);</b></dt> 
<dd></dd> 
<dt><b>ct_next(snat);</b></dt> 
<dd>Apply connection tracking to the flow, initializing <b>ct_state</b> for matching in later tables. Automatically moves on to the next table, as if followed by <b>next</b>.</dd>
<dd>As a side effect, IP fragments will be reassembled for matching. If a fragmented packet is output, then it will be sent with any overlapping fragments squashed. The connection tracking state is scoped by the logical port when the action is used in a flow for a logical switch, so overlapping addresses may be used. To allow traffic related to the matched flow, execute <b>ct_commit</b> <b></b>. Connection tracking state is scoped by the logical topology when the action is used in a flow for a router.</dd> 
 
<dd>It is possible to have actions follow <b>ct_next</b>, but they will not have access to any of its side-effects and is not generally useful.</dd></dl>
<dl> 
<dt><b>ct_commit { };</b></dt> 
<dd></dd> 
<dt><b>ct_commit { ct_mark=</b><i>value[/mask]</i><b>; };</b></dt> 
<dd></dd> 
<dt><b>ct_commit { ct_label=</b><i>value[/mask]</i><b>; };</b></dt> 
<dd></dd> 
<dt><b>ct_commit { ct_mark=</b><i>value[/mask]</i><b>; ct_label=</b><i>value[/mask]</i><b>; };</b></dt> 
<dd>Commit the flow to the connection tracking entry associated with it by a previous call to <b>ct_next</b>. When <b>ct_mark=</b><i>value[/mask]</i><b></b> and/or <b>ct_label=</b><i>value[/mask]</i><b></b> are supplied, <b>ct_mark</b> and/or <b>ct_label</b> will be set to the values indicated by <i>value[/mask]</i> on the connection tracking entry. <b>ct_mark</b> is a 32-bit field. <b>ct_label</b> is a 128-bit field. The <i>value[/mask]</i> should be specified in hex string if more than 64bits are to be used. Registers and other named fields can be used for <i>value</i>. <b>ct_mark</b> and <b>ct_label</b> may be sub-addressed in order to have specific bits set.</dd>
<dd>Note that if you want processing to continue in the next table, you must execute the <b>next</b> action after <b>ct_commit</b>. You may also leave out <b>next</b> which will commit connection tracking state, and then drop the packet. This could be useful for setting <b>ct_mark</b> on a connection tracking entry before dropping a packet, for example.</dd></dl>
<dl> 
<dt><b>ct_commit_to_zone(dnat);</b></dt> 
<dd></dd> 
<dt><b>ct_commit_to_zone(snat);</b></dt> 
<dd>Commit the flow to the specific zone in the connection tracker. The packet is then automatically sent to the next tables as if followed by <b>next;</b> action. The next tables will see the changes in the packet caused by the connection tracker.</dd>
<dd>Note that this action is meaningful only in the Logical Router Datapath as the Logical Switch Datapath does not use separate connection tracking zones. Using this action in Logical Switch Datapath falls back to committing the flow into the logical port’s conntrack zone.</dd></dl>
<dl> 
<dt><b>ct_dnat;</b></dt> 
<dd></dd> 
<dt><b>ct_dnat(</b><i>IP</i><b>);</b></dt> 
<dd><b>ct_dnat</b> sends the packet through the DNAT zone in connection tracking table to unDNAT any packet that was DNATed in the opposite direction. The packet is then automatically sent to the next tables as if followed by <b>next;</b> action. The next tables will see the changes in the packet caused by the connection tracker.</dd>
<dd><b>ct_dnat(</b><i>IP</i><b>)</b> sends the packet through the DNAT zone to change the destination IP address of the packet to the one provided inside the parentheses and commits the connection. The packet is then automatically sent to the next tables as if followed by <b>next;</b> action. The next tables will see the changes in the packet caused by the connection tracker.</dd></dl>
<dl> 
<dt><b>ct_snat;</b></dt> 
<dd></dd> 
<dt><b>ct_snat(</b><i>IP</i><b>);</b></dt> 
<dd><b>ct_snat</b> sends the packet through the SNAT zone to unSNAT any packet that was SNATed in the opposite direction. The packet is automatically sent to the next tables as if followed by the <b>next;</b> action. The next tables will see the changes in the packet caused by the connection tracker.</dd>
<dd><b>ct_snat(</b><i>IP</i><b>)</b> sends the packet through the SNAT zone to change the source IP address of the packet to the one provided inside the parenthesis and commits the connection. The packet is then automatically sent to the next tables as if followed by <b>next;</b> action. The next tables will see the changes in the packet caused by the connection tracker.</dd></dl>
<dl> 
<dt><b>ct_dnat_in_czone;</b></dt> 
<dd></dd> 
<dt><b>ct_dnat_in_czone(</b><i>IP</i><b>);</b></dt> 
<dd><b>ct_dnat_in_czone</b> sends the packet through the common NAT zone (used for both DNAT and SNAT) in connection tracking table to unDNAT any packet that was DNATed in the opposite direction. The packet is then automatically sent to the next tables as if followed by <b>next;</b> action. The next tables will see the changes in the packet caused by the connection tracker.</dd>
<dd><b>ct_dnat_in_czone(</b><i>IP</i><b>)</b> sends the packet through the common NAT zone to change the destination IP address of the packet to the one provided inside the parentheses and commits the connection. The packet is then automatically sent to the next tables as if followed by <b>next;</b> action. The next tables will see the changes in the packet caused by the connection tracker.</dd></dl>
<dl> 
<dt><b>ct_snat_in_czone;</b></dt> 
<dd></dd> 
<dt><b>ct_snat_in_czone(</b><i>IP</i><b>);</b></dt> 
<dd><b>ct_snat_in_czone</b> sends the packet through the common NAT zone to unSNAT any packet that was SNATed in the opposite direction. The packet is automatically sent to the next tables as if followed by the <b>next;</b> action. The next tables will see the changes in the packet caused by the connection tracker.</dd>
<dd><b>ct_snat_in_czone(</b><i>IP</i><b>)</b> sends the packet\ through the common NAT zone to change the source IP address of the packet to the one provided inside the parenthesis and commits the connection. The packet is then automatically sent to the next tables as if followed by <b>next;</b> action. The next tables will see the changes in the packet caused by the connection tracker.</dd></dl>
<dl> 
<dt><b>ct_clear;</b></dt> 
<dd>Clears connection tracking state.</dd> 
<dt><b>ct_commit_nat;</b></dt> 
<dd>Applies NAT and commits the connection to the CT. Automatically moves on to the next table, as if followed by <b>next</b>. This is very useful for connections that are in related state for already existing connections and allows the NAT to be applied to them as well.</dd> 
<dt><b>clone { </b><i>action</i><b>; </b>...<b> };</b></dt> 
<dd>Makes a copy of the packet being processed and executes each <b>action</b> on the copy. Actions following the <i>clone</i> action, if any, apply to the original, unmodified packet. This can be used as a way to ``save and restore’’ the packet around a set of actions that may modify it and should not persist.</dd> 
<dt><b>arp { </b><i>action</i><b>; </b>...<b> };</b></dt> 
<dd>Temporarily replaces the IPv4 packet being processed by an ARP packet and executes each nested <i>action</i> on the ARP packet. Actions following the <i>arp</i> action, if any, apply to the original, unmodified packet.</dd>
<dd>The ARP packet that this action operates on is initialized based on the IPv4 packet being processed, as follows. These are default values that the nested actions will probably want to change:</dd></dl> <ul> <li><b>eth.src</b> unchanged</li> <li><b>eth.dst</b> unchanged</li> <li><b>eth.type = 0x0806</b></li> <li><b>arp.op = 1</b> (ARP request)</li> <li><b>arp.sha</b> copied from <b>eth.src</b></li> <li><b>arp.spa</b> copied from <b>ip4.src</b></li> <li><b>arp.tha = 00:00:00:00:00:00</b></li> <li><b>arp.tpa</b> copied from <b>ip4.dst</b></li>
</ul> <dl> 
 
<dd>The ARP packet has the same VLAN header, if any, as the IP packet it replaces.</dd> 
 
<dd><b>Prerequisite:</b> <b>ip4</b></dd>
</dl>
<dl> 
<dt><b>get_arp(</b><i>P</i><b>, </b><i>A</i><b>);</b></dt> 
<dd><b>Parameters</b>: logical port string field <i>P</i>, 32-bit IP address field <i>A</i>.</dd>
<dd>Looks up <i>A</i> in <i>P</i>’s mac binding table. If an entry is found, stores its Ethernet address in <b>eth.dst</b>, otherwise stores <b>00:00:00:00:00:00</b> in <b>eth.dst</b>.</dd> 
 
<dd><b>Example:</b> <b>get_arp(outport, ip4.dst);</b></dd></dl>
<dl> 
<dt><b>put_arp(</b><i>P</i><b>, </b><i>A</i><b>, </b><i>E</i><b>);</b></dt> 
<dd><b>Parameters</b>: logical port string field <i>P</i>, 32-bit IP address field <i>A</i>, 48-bit Ethernet address field <i>E</i>.</dd>
<dd>Adds or updates the entry for IP address <i>A</i> in logical port <i>P</i>’s mac binding table, setting its Ethernet address to <i>E</i>.</dd> 
 
<dd><b>Example:</b> <b>put_arp(inport, arp.spa, arp.sha);</b></dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = lookup_arp(</b><i>P</i><b>, </b><i>A</i><b>, </b><i>M</i><b>);</b></dt> 
<dd><b>Parameters</b>: logical port string field <i>P</i>, 32-bit IP address field <i>A</i>, 48-bit MAC address field <i>M</i>.</dd>
<dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd> 
 
<dd>Looks up <i>A</i> and <i>M</i> in <i>P</i>’s mac binding table. If an entry is found, stores <b>1</b> in the 1-bit subfield <i>R</i>, else 0.</dd> 
 
<dd><b>Example:</b> <b></b> <b>reg0[0] = lookup_arp(inport, arp.spa, arp.sha);</b> <b></b></dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = lookup_arp_ip(</b><i>P</i><b>, </b><i>A</i><b>);</b></dt> 
<dd><b>Parameters</b>: logical port string field <i>P</i>, 32-bit IP address field <i>A</i>.</dd>
<dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd> 
 
<dd>Looks up <i>A</i> in <i>P</i>’s mac binding table. If an entry is found, stores <b>1</b> in the 1-bit subfield <i>R</i>, else 0.</dd> 
 
<dd><b>Example:</b> <b></b> <b>reg0[0] = lookup_arp_ip(inport, arp.spa);</b> <b></b></dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = chk_evpn_arp(</b><i>A</i><b>);</b></dt> 
<dd><b>Parameters</b>: 32-bit or 128-bit IP address field <i>A</i>.</dd>
<dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd> 
 
<dd>Looks up <i>A</i> in the EVPN ARP side table for the current logical datapath. If a matching entry is found, stores <b>1</b> in the 1-bit subfield <i>R</i> and loads the resolved MAC address into <b>eth.dst</b>. Otherwise, stores <b>0</b> in <i>R</i> and <b>eth.dst</b> is left unchanged.</dd> 
 
<dd>This action is used for EVPN ARP/ND suppression on logical switches. When an ARP request or ND solicitation targets an IP address that was learned via EVPN, the switch can proxy-reply using the MAC from <b>eth.dst</b> instead of flooding the request to remote VTEPs.</dd> 
 
<dd><b>Example:</b> <b></b> <b>reg9[5] = chk_evpn_arp(arp.tpa);</b> <b></b></dd></dl>
<dl> 
<dt><b></b><i>P</i><b> = get_fdb(</b><i>A</i><b>);</b></dt> 
<dd><b>Parameters</b>:48-bit MAC address field <i>A</i>.</dd>
<dd>Looks up <i>A</i> in fdb table. If an entry is found, stores the logical port key to the out parameter <b>P</b>.</dd> 
 
<dd><b>Example:</b> <b>outport = get_fdb(eth.src);</b></dd></dl>
<dl> 
<dt><b>put_fdb(</b><i>P</i><b>, </b><i>A</i><b>);</b></dt> 
<dd><b>Parameters</b>: logical port string field <i>P</i>, 48-bit MAC address field <i>A</i>.</dd>
<dd>Adds or updates the entry for Ethernet address <i>A</i> in fdb table, setting its logical port key to <i>P</i>.</dd> 
 
<dd><b>Example:</b> <b>put_fdb(inport, arp.spa);</b></dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = lookup_fdb(</b><i>P</i><b>, </b><i>A</i><b>);</b></dt> 
<dd><b>Parameters</b>: 48-bit MAC address field <i>M</i>, logical port string field <i>P</i>.</dd>
<dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd> 
 
<dd>Looks up <i>A</i> in fdb table. If an entry is found and the logical port key is <i>P</i>, <b>P</b>, stores <b>1</b> in the 1-bit subfield <i>R</i>, else 0. If <b>flags.localnet</b> is set then <b>1</b> is stored if an entry is found and the logical port key is <i>P</i> or if an entry is found and the entry port type is VIF.</dd> 
 
<dd><b>Example:</b> <b></b> <b>reg0[0] = lookup_fdb(inport, eth.src);</b> <b></b></dd></dl>
<dl> 
<dt><b>nf_learn_orig_inport(ipv6 = </b><i>B</i><b>);</b></dt> 
<dd>Records the logical input port that the current IP packet entered the logical switch on by learning a flow. The learned flow matches a later packet of the same flow (same logical datapath and IP source and destination addresses) when its logical output port equals that input port, that is, when the packet is about to be sent back out of the port it originally arrived on.</dd>
<dd><i>B</i> must be <b>true</b> to learn an IPv6 flow or <b>false</b> to learn an IPv4 flow. The learned flow has a 60 second idle timeout. This action is used together with <b>nf_lookup_orig_inport()</b> to drop the duplicate copies that a network function (NF) redirection can produce when the destination MAC address is still unknown, which would otherwise cause MAC address flaps or L2 loops.</dd> 
 
<dd><b>Example:</b> <b>nf_learn_orig_inport(ipv6 = false);</b></dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = nf_lookup_orig_inport();</b></dt> 
<dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd>
<dd>Looks up the flow learned by <b>nf_learn_orig_inport()</b>. Stores <b>1</b> in <i>R</i> if the current packet matches a learned flow, that is, if it is an IP packet that, after network function redirection, is about to be sent back out of the logical input port it originally arrived on. Otherwise stores <b>0</b>.</dd> 
 
<dd><b>Example:</b> <b></b> <b>reg0[0] = nf_lookup_orig_inport();</b> <b></b></dd></dl>
<dl> 
<dt><b>nd_ns { </b><i>action</i><b>; </b>...<b> };</b></dt> 
<dd>Temporarily replaces the IPv6 packet being processed by an IPv6 Neighbor Solicitation packet and executes each nested <i>action</i> on the IPv6 NS packet. Actions following the <i>nd_ns</i> action, if any, apply to the original, unmodified packet.</dd>
<dd>The IPv6 NS packet that this action operates on is initialized based on the IPv6 packet being processed, as follows. These are default values that the nested actions will probably want to change:</dd></dl> <ul> <li><b>eth.src</b> unchanged</li> <li><b>eth.dst</b> set to IPv6 multicast MAC address</li> <li><b>eth.type = 0x86dd</b></li> <li><b>ip6.src</b> copied from <b>ip6.src</b></li> <li><b>ip6.dst</b> set to IPv6 Solicited-Node multicast address</li> <li><b>icmp6.type = 135</b> (Neighbor Solicitation)</li> <li><b>nd.target</b> copied from <b>ip6.dst</b></li>
</ul> <dl> 
 
<dd>The IPv6 NS packet has the same VLAN header, if any, as the IP packet it replaces.</dd> 
 
<dd><b>Prerequisite:</b> <b>ip6</b></dd>
</dl>
<dl> 
<dt><b>nd_na { </b><i>action</i><b>; </b>...<b> };</b></dt> 
<dd>Temporarily replaces the IPv6 neighbor solicitation packet being processed by an IPv6 neighbor advertisement (NA) packet and executes each nested <i>action</i> on the NA packet. Actions following the <b>nd_na</b> action, if any, apply to the original, unmodified packet.</dd>
<dd>The NA packet that this action operates on is initialized based on the IPv6 packet being processed, as follows. These are default values that the nested actions will probably want to change:</dd></dl> <ul> <li><b>eth.dst</b> exchanged with <b>eth.src</b></li> <li><b>eth.type = 0x86dd</b></li> <li><b>ip6.dst</b> copied from <b>ip6.src</b></li> <li><b>ip6.src</b> copied from <b>nd.target</b></li> <li><b>icmp6.type = 136</b> (Neighbor Advertisement)</li> <li><b>nd.target</b> unchanged</li> <li><b>nd.sll = 00:00:00:00:00:00</b></li> <li><b>nd.tll</b> copied from <b>eth.dst</b></li>
</ul> <dl> 
 
<dd>The ND packet has the same VLAN header, if any, as the IPv6 packet it replaces.</dd> 
 
<dd><b>Prerequisite:</b> <b>nd_ns</b></dd>
</dl>
<dl> 
<dt><b>nd_na_router { </b><i>action</i><b>; </b>...<b> };</b></dt> 
<dd>Temporarily replaces the IPv6 neighbor solicitation packet being processed by an IPv6 neighbor advertisement (NA) packet, sets ND_NSO_ROUTER in the RSO flags and executes each nested <i>action</i> on the NA packet. Actions following the <b>nd_na_router</b> action, if any, apply to the original, unmodified packet.</dd>
<dd>The NA packet that this action operates on is initialized based on the IPv6 packet being processed, as follows. These are default values that the nested actions will probably want to change:</dd></dl> <ul> <li><b>eth.dst</b> exchanged with <b>eth.src</b></li> <li><b>eth.type = 0x86dd</b></li> <li><b>ip6.dst</b> copied from <b>ip6.src</b></li> <li><b>ip6.src</b> copied from <b>nd.target</b></li> <li><b>icmp6.type = 136</b> (Neighbor Advertisement)</li> <li><b>nd.target</b> unchanged</li> <li><b>nd.sll = 00:00:00:00:00:00</b></li> <li><b>nd.tll</b> copied from <b>eth.dst</b></li>
</ul> <dl> 
 
<dd>The ND packet has the same VLAN header, if any, as the IPv6 packet it replaces.</dd> 
 
<dd><b>Prerequisite:</b> <b>nd_ns</b></dd>
</dl>
<dl> 
<dt><b>get_nd(</b><i>P</i><b>, </b><i>A</i><b>);</b></dt> 
<dd><b>Parameters</b>: logical port string field <i>P</i>, 128-bit IPv6 address field <i>A</i>.</dd>
<dd>Looks up <i>A</i> in <i>P</i>’s mac binding table. If an entry is found, stores its Ethernet address in <b>eth.dst</b>, otherwise stores <b>00:00:00:00:00:00</b> in <b>eth.dst</b>.</dd> 
 
<dd><b>Example:</b> <b>get_nd(outport, ip6.dst);</b></dd></dl>
<dl> 
<dt><b>put_nd(</b><i>P</i><b>, </b><i>A</i><b>, </b><i>E</i><b>);</b></dt> 
<dd><b>Parameters</b>: logical port string field <i>P</i>, 128-bit IPv6 address field <i>A</i>, 48-bit Ethernet address field <i>E</i>.</dd>
<dd>Adds or updates the entry for IPv6 address <i>A</i> in logical port <i>P</i>’s mac binding table, setting its Ethernet address to <i>E</i>.</dd> 
 
<dd><b>Example:</b> <b>put_nd(inport, nd.target, nd.tll);</b></dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = lookup_nd(</b><i>P</i><b>, </b><i>A</i><b>, </b><i>M</i><b>);</b></dt> 
<dd><b>Parameters</b>: logical port string field <i>P</i>, 128-bit IP address field <i>A</i>, 48-bit MAC address field <i>M</i>.</dd>
<dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd> 
 
<dd>Looks up <i>A</i> and <i>M</i> in <i>P</i>’s mac binding table. If an entry is found, stores <b>1</b> in the 1-bit subfield <i>R</i>, else 0.</dd> 
 
<dd><b>Example:</b> <b></b> <b>reg0[0] = lookup_nd(inport, ip6.src, eth.src);</b> <b></b></dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = lookup_nd_ip(</b><i>P</i><b>, </b><i>A</i><b>);</b></dt> 
<dd><b>Parameters</b>: logical port string field <i>P</i>, 128-bit IP address field <i>A</i>.</dd>
<dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd> 
 
<dd>Looks up <i>A</i> in <i>P</i>’s mac binding table. If an entry is found, stores <b>1</b> in the 1-bit subfield <i>R</i>, else 0.</dd> 
 
<dd><b>Example:</b> <b></b> <b>reg0[0] = lookup_nd_ip(inport, ip6.src);</b> <b></b></dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = put_dhcp_opts(</b><i>D1</i><b> = </b><i>V1</i><b>, </b><i>D2</i><b> = </b><i>V2</i><b>, ..., </b><i>Dn</i><b> = </b><i>Vn</i><b>);</b></dt> 
<dd><b>Parameters</b>: one or more DHCP option/value pairs, which must include an <b>offerip</b> option (with code 0).</dd>
<dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd> 
 
<dd>Valid only in the ingress pipeline.</dd> 
 
<dd>When this action is applied to a DHCP request packet (DHCPDISCOVER or DHCPREQUEST), it changes the packet into a DHCP reply (DHCPOFFER or DHCPACK, respectively), replaces the options by those specified as parameters, and stores 1 in <i>R</i>.</dd> 
 
<dd>When this action is applied to a non-DHCP packet or a DHCP packet that is not DHCPDISCOVER or DHCPREQUEST, it leaves the packet unchanged and stores 0 in <i>R</i>.</dd> 
 
<dd>The contents of the <b>DHCP_Option</b> table control the DHCP option names and values that this action supports.</dd> 
 
<dd><b>Example:</b> <b></b> <b>reg0[0] = put_dhcp_opts(offerip = 10.0.0.2, router = 10.0.0.1,</b> <b>netmask = 255.255.255.0, dns_server = {8.8.8.8, 7.7.7.7});</b> <b></b></dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = put_dhcpv6_opts(</b><i>D1</i><b> = </b><i>V1</i><b>, </b><i>D2</i><b> = </b><i>V2</i><b>, ..., </b><i>Dn</i><b> = </b><i>Vn</i><b>);</b></dt> 
<dd><b>Parameters</b>: one or more DHCPv6 option/value pairs.</dd>
<dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd> 
 
<dd>Valid only in the ingress pipeline.</dd> 
 
<dd>When this action is applied to a DHCPv6 request packet, it changes the packet into a DHCPv6 reply, replaces the options by those specified as parameters, and stores 1 in <i>R</i>.</dd> 
 
<dd>When this action is applied to a non-DHCPv6 packet or an invalid DHCPv6 request packet , it leaves the packet unchanged and stores 0 in <i>R</i>.</dd> 
 
<dd>The contents of the <b>DHCPv6_Options</b> table control the DHCPv6 option names and values that this action supports.</dd> 
 
<dd><b>Example:</b> <b></b> <b>reg0[3] = put_dhcpv6_opts(ia_addr = aef0::4, server_id = 00:00:00:00:10:02,</b> <b>dns_server={ae70::1,ae70::2});</b> <b></b></dd></dl>
<dl> 
<dt><b>set_queue(</b><i>queue_number</i><b>);</b></dt> 
<dd><b>Parameters</b>: Queue number <i>queue_number</i>, in the range 0 to 61440.</dd>
<dd>This is a logical equivalent of the OpenFlow <b>set_queue</b> action. It affects packets that egress a hypervisor through a physical interface. For nonzero <i>queue_number</i>, it configures packet queuing to match the settings configured for the <b>Port_Binding</b> with <b>options:qdisc_queue_id</b> matching <i>queue_number</i>. When <i>queue_number</i> is zero, it resets queuing to the default strategy.</dd> 
 
<dd><b>Example:</b> <b>set_queue(10);</b></dd></dl>
<dl> 
<dt><b>ct_lb_mark;</b></dt> 
<dd></dd> 
<dt><b>ct_lb_mark(backends=</b><i>ip</i><b>[:</b><i>port</i><b>][,...][; hash_fields=</b><i>field1</i><b>,</b><i>field2</i><b>,...][; ct_flag]);</b></dt> 
<dd>With arguments, <b>ct_lb_mark</b> commits the packet to the connection tracking table and DNATs the packet’s destination IP address (and port) to the IP address or addresses (and optional ports) specified in the <b>backends</b>. If multiple comma-separated IP addresses are specified, each is given equal weight for picking the DNAT address. By default, <b>dp_hash</b> is used as the OpenFlow group selection method, but if <b>hash_fields</b> is specified, <b>hash</b> is used as the selection method, and the fields listed are used as the hash fields. The <b>ct_flag</b> field represents one of supported flag: <b>skip_snat</b> or <b>force_snat</b>, this flag will be stored in <b>ct_mark</b> register.</dd>
<dd>Without arguments, <b>ct_lb_mark</b> sends the packet to the connection tracking table to NAT the packets. If the packet is part of an established connection that was previously committed to the connection tracker via <b>ct_lb_mark(</b>...<b>)</b>, it will automatically get DNATed to the same IP address as the first packet in that connection.</dd> 
 
<dd>Processing automatically moves on to the next table, as if <b>next;</b> were specified, and later tables act on the packet as modified by the connection tracker. Connection tracking state is scoped by the logical port when the action is used in a flow for a logical switch, so overlapping addresses may be used. Connection tracking state is scoped by the logical topology when the action is used in a flow for a router.</dd></dl>
<dl> 
<dt><b>ct_lb_mark_local;</b></dt> 
<dd></dd> 
<dt><b>ct_lb_mark_local(backends=</b><i>lport_name</i><b>[</b><i>ip</i><b>[:</b><i>port</i><b>][,...][; hash_fields=</b><i>field1</i><b>,</b><i>field2</i><b>,...][; ct_flag]);</b></dt> 
<dd>Same as <b>ct_lb_mark</b>, with the key difference that it implements local-only load balancing. This mode selects backends only from those running on the current chassis, preventing traffic from being forwarded to backends on remote nodes.</dd> 
<dt><b></b><i>R</i><b> = dns_lookup();</b></dt> 
<dd><b>Parameters</b>: No parameters.</dd>
<dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd> 
 
<dd>Valid only in the ingress pipeline.</dd> 
 
<dd>When this action is applied to a valid DNS request (a UDP packet typically directed to port 53), it attempts to resolve the query using the contents of the <b>DNS</b> table. If it is successful, it changes the packet into a DNS reply and stores 1 in <i>R</i>. If the action is applied to a non-DNS packet, an invalid DNS request packet, or a valid DNS request for which the <b>DNS</b> table does not supply an answer, it leaves the packet unchanged and stores 0 in <i>R</i>.</dd> 
 
<dd>Regardless of success, the action does not make any of the changes to the flow that are necessary to direct the packet back to the requester. The logical pipeline can implement this behavior with matches and actions in later tables.</dd> 
 
<dd><b>Example:</b> <b></b> <b>reg0[3] = dns_lookup();</b> <b></b></dd> 
 
<dd><b>Prerequisite:</b> <b>udp</b></dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = put_nd_ra_opts(</b><i>D1</i><b> = </b><i>V1</i><b>, </b><i>D2</i><b> = </b><i>V2</i><b>, ..., </b><i>Dn</i><b> = </b><i>Vn</i><b>);</b></dt> 
<dd><b>Parameters</b>: The following IPv6 ND Router Advertisement option/value pairs as defined in RFC 4861.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>addr_mode</b></dd>
<dd>Mandatory parameter which specifies the address mode flag to be set in the RA flag options field. The value of this option is a string and the following values can be defined - &quot;slaac&quot;, &quot;dhcpv6_stateful&quot; and &quot;dhcpv6_stateless&quot;.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>slla</b></dd>
<dd>Mandatory parameter which specifies the link-layer address of the interface from which the Router Advertisement is sent.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>mtu</b></dd>
<dd>Optional parameter which specifies the MTU.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>prefix</b></dd>
<dd>Optional parameter which should be specified if the addr_mode is &quot;slaac&quot; or &quot;dhcpv6_stateless&quot;. The value should be an IPv6 prefix which will be used for stateless IPv6 address configuration. This option can be defined multiple times.</dd><dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd> 
 
<dd>Valid only in the ingress pipeline.</dd> 
 
<dd>When this action is applied to an IPv6 Router solicitation request packet, it changes the packet into an IPv6 Router Advertisement reply and adds the options specified in the parameters, and stores 1 in <i>R</i>.</dd> 
 
<dd>When this action is applied to a non-IPv6 Router solicitation packet or an invalid IPv6 request packet , it leaves the packet unchanged and stores 0 in <i>R</i>.</dd> 
 
<dd><b>Example:</b> <b></b> <b>reg0[3] = put_nd_ra_opts(addr_mode = &quot;slaac&quot;,</b> <b>slla = 00:00:00:00:10:02, prefix = aef0::/64, mtu = 1450);</b> <b></b></dd></dl>
<dl> 
<dt><b>set_meter(</b><i>rate</i><b>);</b></dt> 
<dd></dd> 
<dt><b>set_meter(</b><i>rate</i><b>, </b><i>burst</i><b>);</b></dt> 
<dd><b>Parameters</b>: rate limit int field <i>rate</i> in kbps, burst rate limits int field <i>burst</i> in kbps.</dd>
<dd>This action sets the rate limit for a flow.</dd> 
 
<dd><b>Example:</b> <b>set_meter(100, 1000);</b></dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = check_pkt_larger(</b><i>L</i><b>)</b></dt> 
<dd><b>Parameters</b>: packet length <i>L</i> to check for in bytes.</dd>
<dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd> 
 
<dd>This is a logical equivalent of the OpenFlow <b>check_pkt_larger</b> action. If the packet is larger than the length specified in <i>L</i>, it stores 1 in the subfield <i>R</i>.</dd> 
 
<dd><b>Example: </b><b>reg0[6] = check_pkt_larger(1000);</b></dd></dl> <dl> 
<dt><b>log(</b><i>key</i><b>=</b><i>value</i><b>, </b>...<b>);</b></dt> 
<dd>Causes <b>ovn-controller</b> to log the packet on the chassis that processes it. Packet logging currently uses the same logging mechanism as other Open vSwitch and OVN messages, which means that whether and where log messages appear depends on the local logging configuration that can be configured with <b>ovn-appctl</b>, etc.</dd>
<dd>The <b>log</b> action takes zero or more of the following key-value pair arguments that control what is logged:</dd></dl> <dl> 
<dt><b>name=</b><i>string</i></dt> 
<dd>An optional name for the ACL. The <i>string</i> is currently limited to 64 bytes.</dd> 
<dt><b>severity=</b><i>level</i></dt> 
<dd>Indicates the severity of the event. The <i>level</i> is one of following (from more to less serious): <b>alert</b>, <b>warning</b>, <b>notice</b>, <b>info</b>, or <b>debug</b>. If a severity is not provided, the default is <b>info</b>.</dd> 
<dt><b>verdict=</b><i>value</i></dt> 
<dd>The verdict for packets matching the flow. The value must be one of <b>allow</b>, <b>deny</b>, or <b>reject</b>.</dd> 
<dt><b>meter=</b><i>string</i></dt> 
<dd>An optional rate-limiting meter to be applied to the logs. The <i>string</i> should reference a <b>name</b> entry from the <b>Meter</b> table. The only meter <b>action</b> that is appropriate is <b>drop</b>.</dd>
</dl> <dl> 
<dt><b>fwd_group(liveness=</b><i>bool</i><b>, childports=</b><i>port</i><b>, ...);</b></dt> 
<dd><b>Parameters</b>: optional <b>liveness</b>, either <b>true</b> or <b>false</b>, defaulting to false; <b>childports</b>, a comma-delimited list of strings denoting logical ports to load balance across.</dd>
<dd>Load balance traffic to one or more child ports in a logical switch. <b>ovn-controller</b> translates the <b>fwd_group</b> into an OpenFlow group with one bucket for each child port. If <b>liveness=true</b> is specified, it also integrates the bucket selection with BFD status on the tunnel interface corresponding to child port.</dd> 
 
<dd><b>Example:</b> <b>fwd_group(liveness=true, childports=&quot;p1&quot;,</b> <b>&quot;p2&quot;);</b></dd></dl> <dl> 
<dt><b>icmp4 { </b><i>action</i><b>; </b>...<b> };</b></dt> 
<dd></dd> 
<dt><b>icmp4_error { </b><i>action</i><b>; </b>...<b> };</b></dt> 
<dd>Temporarily replaces the IPv4 packet being processed by an ICMPv4 packet and executes each nested <i>action</i> on the ICMPv4 packet. Actions following these actions, if any, apply to the original, unmodified packet.</dd>
<dd>The ICMPv4 packet that these actions operates on is initialized based on the IPv4 packet being processed, as follows. These are default values that the nested actions will probably want to change. Ethernet and IPv4 fields not listed here are not changed:</dd></dl> <ul> <li><b>ip.proto = 1</b> (ICMPv4)</li> <li><b>ip.frag = 0</b> (not a fragment)</li> <li><b>ip.ttl = 255</b></li> <li><b>icmp4.type = 3</b> (destination unreachable)</li> <li><b>icmp4.code = 1</b> (host unreachable)</li>
</ul> <dl> 
 
<dd><b>icmp4_error</b> action is expected to be used to generate an ICMPv4 packet in response to an error in original IP packet. When this action generates the ICMPv4 packet, it also copies the original IP datagram following the ICMPv4 header as per RFC 1122: 3.2.2.</dd> 
 
<dd><b>Prerequisite:</b> <b>ip4</b></dd>
</dl>
<dl> 
<dt><b>icmp6 { </b><i>action</i><b>; </b>...<b> };</b></dt> 
<dd></dd> 
<dt><b>icmp6_error { </b><i>action</i><b>; </b>...<b> };</b></dt> 
<dd>Temporarily replaces the IPv6 packet being processed by an ICMPv6 packet and executes each nested <i>action</i> on the ICMPv6 packet. Actions following the <i>icmp6</i> action, if any, apply to the original, unmodified packet.</dd>
<dd>The ICMPv6 packet that this action operates on is initialized based on the IPv6 packet being processed, as follows. These are default values that the nested actions will probably want to change. Ethernet and IPv6 fields not listed here are not changed:</dd></dl> <ul> <li><b>ip.proto = 58</b> (ICMPv6)</li> <li><b>ip.ttl = 255</b></li> <li><b>icmp6.type = 1</b> (destination unreachable)</li> <li><b>icmp6.code = 1</b> (administratively prohibited)</li>
</ul> <dl> 
 
<dd><b>icmp6_error</b> action is expected to be used to generate an ICMPv6 packet in response to an error in original IPv6 packet.</dd> 
 
<dd><b>Prerequisite:</b> <b>ip6</b></dd>
</dl>
<dl> 
<dt><b>tcp_reset;</b></dt> 
<dd>This action transforms the current TCP packet according to the following pseudocode:</dd>
<dd> <pre><b></b>
<b>if (tcp.ack) {</b>
<b>        tcp.seq = tcp.ack;</b>
<b>} else {</b>
<b>        tcp.ack = tcp.seq + length(tcp.payload);</b>
<b>        tcp.seq = 0;</b>
<b>}</b>
<b>tcp.flags = RST;</b>
<b></b></pre> </dd> 
 
<dd>Then, the action drops all TCP options and payload data, and updates the TCP checksum. IP ttl is set to 255.</dd> 
 
<dd><b>Prerequisite:</b> <b>tcp</b></dd></dl>
<dl> 
<dt><b>reject { </b><i>action</i><b>; </b>...<b> };</b></dt> 
<dd>If the original packet is IPv4 or IPv6 TCP packet, it replaces it with IPv4 or IPv6 TCP RST packet and executes the inner actions. Otherwise it replaces it with an ICMPv4 or ICMPv6 packet and executes the inner actions.</dd>
<dd>The inner actions should not attempt to swap eth source with eth destination and IP source with IP destination as this action implicitly does that.</dd></dl>
<dl> 
<dt><b>trigger_event;</b></dt> 
<dd>This action is used to allow ovs-vswitchd to report CMS related events writing them in <b>Controller_Event</b> table. It is possible to associate a meter to a each event in order to not overload pinctrl thread under heavy load; each meter is identified though a defined naming convention. Supported events:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>empty_lb_backends</i>. This event is raised if a received packet is destined for a load balancer VIP that has no configured backend destinations. For this event, the event info includes the load balancer VIP, the load balancer UUID, and the transport protocol. Associated meter: <b>event-elb</b></dd>
</dl> <dl> 
<dt><b>igmp;</b></dt> 
<dd>This action sends the packet to <b>ovn-controller</b> for multicast snooping.</dd>
<dd><b>Prerequisite:</b> <b>igmp</b></dd></dl>
<dl> 
<dt><b>bind_vport(</b><i>V</i><b>, </b><i>P</i><b>);</b></dt> 
<dd><b>Parameters</b>: logical port string field <i>V</i> of type <b>virtual</b>, logical port string field <i>P</i>.</dd>
<dd>Binds the virtual logical port <i>V</i> and sets the <b>chassis</b> column and <b>virtual_parent</b> of the table <b>Port_Binding</b>. <b>virtual_parent</b> is set to <i>P</i>.</dd></dl>
<dl> 
<dt><b>handle_svc_check(</b><i>P</i><b>);</b></dt> 
<dd><b>Parameters</b>: logical port string field <i>P</i>.</dd>
<dd>Handles the service monitor reply received from the VIF of the logical port <i>P</i>. <b>ovn-controller</b> periodically sends out the service monitor packets for the services configured in the <b>Service_Monitor</b> table and this action updates the status of those services.</dd> 
 
<dd><b>Example:</b> <b>handle_svc_check(inport);</b></dd></dl>
<dl> 
<dt><b>handle_dhcpv6_reply;</b></dt> 
<dd>Handle DHCPv6 prefix delegation advertisements/replies from a IPv6 delegation server. <b>ovn-controller</b> will add an entry <b>ipv6_ra_pd_list</b> in the <b>options</b> table for each prefix received from the delegation server</dd> 
<dt><b></b><i>R</i><b> = select(</b><i>N1</i><b>[=</b><i>W1</i><b>], </b><i>N2</i><b>[=</b><i>W2</i><b>], ...);</b></dt> 
<dd></dd> 
<dt><b></b><i>R</i><b> = select(values=(</b><i>N1</i><b>[=</b><i>W1</i><b>], </b><i>N2</i><b>[=</b><i>W2</i><b>], ...); hash_fields=&quot;</b><i>field1</i><b>,</b><i>field2</i><b>,...&quot;);</b></dt> 
<dd><b>Parameters</b>: Integer <i>N1</i>, <i>N2</i>..., with optional weight <i>W1</i>, <i>W2</i>, ...</dd>
<dd><b>Result</b>: stored to a logical field or subfield <i>R</i>.</dd> 
 
<dd>Select from a list of integers <i>N1</i>, <i>N2</i>..., each within the range 0 ~ 65535, and store the selected one in the field <i>R</i>. There must be 2 or more integers listed, each with an optional weight, which is an integer within the range 1 ~ 65535. If weight is not specified, it defaults to 100. The selection method is based on the 5-tuple hash of packet header.</dd> 
 
<dd>By default, <b>dp_hash</b> is used as the OpenFlow group selection method, but if <b>values</b> and <b>hash_fields</b> are specified, <b>hash</b> is used as the selection method, and the fields listed are used as the hash fields.</dd> 
 
<dd>Processing automatically moves on to the next table, as if <b>next;</b> were specified. The <b>select</b> action must be put as the last action of the logical flow when there are multiple actions (actions put after <b>select</b> will not take effect).</dd> 
 
<dd><b>Example:</b> <b>reg8[16..31] = select(1=20, 2=30, 3=50);</b> <b>Example:</b> <b>reg8[16..31] = select(values=(1=20, 2=30, 3=50); hash_fields=&quot;ip_proto,src_ip,dst_ip&quot;);</b></dd></dl>
<dl> 
<dt><b>handle_dhcpv6_reply;</b></dt> 
<dd>This action is used to parse DHCPv6 replies from IPv6 Delegation Router and managed IPv6 Prefix delegation state machine</dd> 
<dt><b></b><i>R</i><b> = chk_lb_hairpin();</b></dt> 
<dd>This action checks if the packet under consideration was destined to a load balancer VIP and it is hairpinned, i.e., after load balancing the destination IP matches the source IP. If it is so, then the 1-bit destination register <i>R</i> is set to 1.</dd> 
<dt><b></b><i>R</i><b> = chk_lb_hairpin_reply();</b></dt> 
<dd>This action checks if the packet under consideration is from one of the backend IP of a load balancer VIP and the destination IP is the load balancer VIP. If it is so, then the 1-bit destination register <i>R</i> is set to 1.</dd> 
<dt><b></b><i>R</i><b> = ct_snat_to_vip;</b></dt> 
<dd>This action sends the packet through the SNAT zone to change the source IP address of the packet to the load balancer VIP if the original destination IP was load balancer VIP and commits the connection. This action applies successfully only for the hairpinned traffic i.e if the action <b>chk_lb_hairpin</b> returned success. This action doesn’t take any arguments and it determines the SNAT IP internally. The packet is not automatically sent to the next table. The caller has to execute the <b>next;</b> action explicitly after this action to advance the packet to the next stage.</dd> 
<dt><b></b><i>R</i><b> = check_in_port_sec();</b></dt> 
<dd>This action checks if the packet under consideration passes the inport port security checks. If the packet fails the port security checks, then <b>1</b> is stored in the destination register <i>R</i>. Else 0 is stored. The port security values to check are retrieved from the the <b>inport</b> logical port.</dd>
<dd>This action should be used in the ingress logical switch pipeline.</dd> 
 
<dd><b>Example:</b> <b>reg8[0..7] = check_in_port_sec();</b></dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = check_out_port_sec();</b></dt> 
<dd>This action checks if the packet under consideration passes the outport port security checks. If the packet fails the port security checks, then <b>1</b> is stored in the destination register <i>R</i>. Else 0 is stored. The port security values to check are retrieved from the the <b>outport</b> logical port.</dd>
<dd>This action should be used in the egress logical switch pipeline.</dd> 
 
<dd><b>Example:</b> <b>reg8[0..7] = check_out_port_sec();</b></dd></dl>
<dl> 
<dt><b>commit_ecmp_nh(</b><i>ipv6</i><b>);</b></dt> 
<dd><b>Parameters</b>: IPv4/IPv6 traffic.</dd>
<dd>This action translates to an openflow &quot;learn&quot; action that inserts two new flows in tables 76 and 77.</dd></dl> <ul> <li>Match on the the 5-tuple and the expected next-hop mac address in table 76: <b>nw_src=ip0</b>, <b>nw_dst=ip1</b>, <b>ip_proto</b>,<b>tp_src=l4_port0</b>, <b>tp_dst=l4_port1</b>,<b>dl_src=ethaddr</b> and set <b>reg9[5]</b>.</li> <li>Match on the 5-tuple in table 77: <b>nw_src=ip1</b>, <b>nw_dst=ip0</b>, <b>ip_proto</b>, <b>tp_src=l4_port1</b>, <b>tp_dst=l4_port0</b> and set <b>reg9[5]</b> to 1</li>
</ul> <dl> 
 
<dd>This action is applied if the packet arrives via ECMP route or if it is routed via an ECMP route</dd>
</dl>
<dl> 
<dt><b></b><i>R</i><b> = check_ecmp_nh_mac();</b></dt> 
<dd>This action checks if the packet under consideration matches any flow in table 76. If it is so, then the 1-bit destination register <i>R</i> is set to 1.</dd> 
<dt><b></b><i>R</i><b> = check_ecmp_nh();</b></dt> 
<dd>This action checks if the packet under consideration matches the any flow in table 77. If it is so, then the 1-bit destination register <i>R</i> is set to 1.</dd> 
<dt><b></b></dt> 
<dd>commit_lb_aff(<i>vip</i><b>, </b><i>backend</i><b>,</b> <b></b><i>proto</i><b>, </b><i>timeout</i><b>);</b> <b></b> <b>Parameters</b>: load-balancer virtual ip:port <i>vip</i>, load-balancer backend ip:port <i>backend</i>, load-balancer protocol <i>proto</i>, affinity timeout <i>timeout</i>.</dd>
<dd>This action translates to an openflow &quot;learn&quot; action that inserts a new flow in table 78.</dd></dl> <dl> 
<dt>•</dt> 
<dd>Match on the 4-tuple in table 78: <b>nw_src=ip client</b>, <b>nw_dst=vip ip</b>, <b>ip_proto</b>, <b>tp_dst=vip port</b> and set <b>reg9[6]</b> to 1, <b>reg4</b> and <b>reg8</b> to backend ip and port respectively. For IPv6 register <b>xxreg1</b> is used to store the backend ip.</dd>
<dd>This action is applied for new connections received by a specific load-balacer with affinity timeout configured.</dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = chk_lb_aff();</b></dt> 
<dd>This action checks if the packet under consideration matches any flow in table 78. If it is so, then the 1-bit destination register <i>R</i> is set to 1.</dd> 
<dt><b></b><i>R</i><b> = ct_nw_dst();</b></dt> 
<dd>This action checks if the packet is tracked and stores the conntrack original destination IPv4 address in the register <i>R</i> of 32-bit size.</dd> 
<dt><b></b><i>R</i><b> = ct_ip6_dst();</b></dt> 
<dd>This action checks if the packet is tracked and stores the conntrack original destination IPv6 address in the register <i>R</i> of 128-bit size.</dd> 
<dt><b></b><i>R</i><b> = ct_tp_dst();</b></dt> 
<dd>This action checks if the packet is tracked and stores the conntrack original L4 destination port in the register <i>R</i> of 16-bit size.</dd> 
<dt><b></b><i>R</i><b> = ct_state_save();</b></dt> 
<dd>This action checks if the packet is tracked and stores the conntrack original state in the 8-bit register <i>R</i>.</dd> 
<dt><b>sample(probability=</b><i>packets</i><b>, ...)</b></dt> 
<dd>This action causes the matched traffic to be sampled using IPFIX protocol. More information about how per-flow IPFIX sampling works in OVS can be found in <b><a href="/docs/linux/man/7-ovs-actions/">ovs-actions</a></b>(7) and <b><a href="/docs/linux/man/5-ovs-vswitchd-conf-db/">ovs-vswitchd.conf.db</a></b>(5).</dd>
<dd>In order to reliably identify each sampled packet when it is received by the IPFIX collector, this action sets the content of the <b>ObservationDomainID</b> and <b>ObservationPointID</b> IPFIX fields (see argument description below).</dd> 
 
<dd>The following key-value arguments are supported:</dd></dl> <dl> 
<dt><b>probability=</b><i>packets</i></dt> 
<dd>The number of sampled packets out of 65535. It must be greater or equal to 1.</dd> 
<dt><b>collector_set=</b><i>id</i></dt> 
<dd>The unsigned 32-bit integer identifier of the sample collector to send sampled packets to. It must match the value configured in the <b>Flow_Sample_Collector_Set</b> Table in OVS. Defaults to 0.</dd> 
<dt><b>obs_domain=</b><i>id</i></dt> 
<dd>An unsigned 8-bit integer that identifies the sampling application. It will be placed in the 8 most significant bits of the <b>ObservationDomainID</b> field of IPFIX samples. The 24 less significant bits will be automatically filled in with the datapath key. Defaults to 0.</dd> 
<dt><b>obs_point=</b><i>id</i></dt> 
<dd>An unsigned 32-bit integer to be used as <b>ObsservationPointID</b> or the string <b>@cookie</b> to indicate that the first 32 bits of the <b>Logical_Flow</b>’s UUID shall be used instead.</dd>
</dl> <dl> 
<dt><b>mac_cache_use;</b></dt> 
<dd>This action resubmits to corresponding table which updates the use statistics of MAC cache.</dd> 
<dt><b></b><i>R</i><b> = dhcp_relay_req_chk(</b><i>relay-ip</i><b>,</b></dt> 
<dd><i>server-ip</i><b>);</b> <b>Parameters</b>: Logical Router Port IP <i>relay-ip</i>, DHCP Server IP <i>server-ip</i>.</dd>
<dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd> 
 
<dd>This action executes on the source node on which the DHCP request (DHCPDISCOVER or DHCPREQUEST) originated.</dd> 
 
<dd>When this action applied successfully on the DHCP request packet, it updates GIADDR in the DHCP packet with <i>relay-ip</i> and stores 1 in R.</dd> 
 
<dd>When this action failed to apply on the packet, it leaves the packet unchanged and stores 0 in R.</dd></dl>
<dl> 
<dt><b></b><i>R</i><b> = dhcp_relay_resp_chk(</b><i>relay-ip</i><b>,</b></dt> 
<dd><i>server-ip</i><b>);</b> <b>Parameters</b>: Logical Router Port IP <i>relay-ip</i>, DHCP Server IP <i>server-ip</i>.</dd>
<dd><b>Result</b>: stored to a 1-bit subfield <i>R</i>.</dd> 
 
<dd>This action executes on the first node (Redirect Chassis node) which processes the DHCP response(DHCPOFFER, DHCPACK) from the DHCP server.</dd> 
 
<dd>When this action applied successfully on the DHCP response packet, it updates the destination MAC and destination IP in the packet and stores 1 in R. <i>relay-ip</i> and <i>server-ip</i> are used to validate GIADDR and SERVER-ID in the DHCP response packet.</dd> 
 
<dd>When this action failed to apply on the packet, it leaves the packet unchanged and stores 0 in R.</dd></dl>
<dl> 
<dt><b>mirror(</b><i>P</i><b>);</b></dt> 
<dd><b>Parameters</b>: logical port string field <i>P</i> of type <b>mirror</b>.</dd>
<dd>When using an lport mirror, it clones the packet and outputs it to the local/remote chassis through the mirrored port <i>P</i> to the target port.</dd></dl> <dl> 
<dt><b>tags</b>: map of string-string pairs</dt> 
<dd>Key-value pairs that provide additional information to help ovn-controller processing the logical flow. Below are the tags used by ovn-controller.</dd>
</dl> <dl> 
<dt>in_out_port</dt> 
<dd>In the logical flow’s &quot;match&quot; column, if a logical port P is compared with &quot;inport&quot; and the logical flow is on a logical switch ingress pipeline, or if P is compared with &quot;outport&quot; and the logical flow is on a logical switch egress pipeline, and the expression is combined with other expressions (if any) using the operator &amp;&amp;, then the port P should be added as the value in this tag. If there are multiple logical ports meeting this criteria, one of them can be added. ovn-controller uses this information to skip parsing flows that are not needed on the chassis. Failing to add the tag will affect efficiency, while adding wrong value will affect correctness.</dd>
</dl> <dl> 
<dt><b>controller_meter</b>: optional string</dt> 
<dd>The name of the meter in table <b>Meter</b> to be used for all packets that the logical flow might send to <b>ovn-controller</b>.</dd> 
<dt><b>flow_desc</b>: optional string</dt> 
<dd>Human-readable explanation of the flow, this is optional and used to provide context for the given flow.</dd> 
<dt><b>external_ids : stage-name</b>: optional string</dt> 
<dd>Human-readable name for this flow’s stage in the pipeline.</dd> 
<dt><b>external_ids : stage-hint</b>: optional string, containing an uuid</dt> 
<dd>UUID of an <b>OVN_Northbound</b> record that caused this logical flow to be created.</dd> 
<dt><b>external_ids : source</b>: optional string</dt> 
<dd>Source file and line number of the code that added this flow to the pipeline.</dd>
</dl>

<p><i>Common Columns:</i></p>
<p>The overall purpose of these columns is described under <b>Common</b> <b>Columns</b> at the beginning of this document.</p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 

</dl> <h2>Logical_DP_Group TABLE</h2>
<p>Each row in this table represents a group of logical datapaths referenced by the <b>logical_dp_group</b> column in the <b>Logical_Flow</b> table.</p> <h3>Summary:</h3>
<dl> 
<dt><b>datapaths</b></dt> 
<dd>set of weak reference to <b>Datapath_Binding</b>s</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>datapaths</b>: set of weak reference to <b>Datapath_Binding</b>s</dt> 
<dd>List of <b>Datapath_Binding</b> entries.</dd>
</dl> <h2>Multicast_Group TABLE</h2>
<p>The rows in this table define multicast groups of logical ports. Multicast groups allow a single packet transmitted over a tunnel to a hypervisor to be delivered to multiple VMs on that hypervisor, which uses bandwidth more efficiently.</p>
<p>Each row in this table defines a logical multicast group numbered <b>tunnel_key</b> within <b>datapath</b>, whose logical ports are listed in the <b>ports</b> column.</p> <h3>Summary:</h3>
<dl> 
<dt><b>datapath</b></dt> 
<dd><b>Datapath_Binding</b></dd> 
<dt><b>tunnel_key</b></dt> 
<dd>integer, in range 32,768 to 65,535</dd> 
<dt><b>name</b></dt> 
<dd>string</dd> 
<dt><b>ports</b></dt> 
<dd>set of weak reference to <b>Port_Binding</b>s</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>datapath</b>: <b>Datapath_Binding</b></dt> 
<dd>The logical datapath in which the multicast group resides.</dd> 
<dt><b>tunnel_key</b>: integer, in range 32,768 to 65,535</dt> 
<dd>The value used to designate this logical egress port in tunnel encapsulations. An index forces the key to be unique within the <b>datapath</b>. The unusual range ensures that multicast group IDs do not overlap with logical port IDs.</dd> 
<dt><b>name</b>: string</dt> 
<dd>The logical multicast group’s name. An index forces the name to be unique within the <b>datapath</b>. Logical flows in the ingress pipeline may output to the group just as for individual logical ports, by assigning the group’s name to <b>outport</b> and executing an <b>output</b> action.</dd> 
 
<dd>Multicast group names and logical port names share a single namespace and thus should not overlap (but the database schema cannot enforce this). To try to avoid conflicts, <b>ovn-northd</b> uses names that begin with <b>_MC_</b>.</dd> 
<dt><b>ports</b>: set of weak reference to <b>Port_Binding</b>s</dt> 
<dd>The logical ports included in the multicast group. All of these ports must be in the <b>datapath</b> logical datapath (but the database schema cannot enforce this).</dd>
</dl> <h2>Mirror TABLE</h2>
<p>Each row in this table represents a mirror that can be used for port mirroring. These mirrors are referenced by the <b>mirror_rules</b> column in the <b>Port_Binding</b> table.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>filter</b></dt> 
<dd>string, one of <b>both</b>, <b>from-lport</b>, or <b>to-lport</b></dd> 
<dt><b>sink</b></dt> 
<dd>string</dd> 
<dt><b>type</b></dt> 
<dd>string, one of <b>erspan</b>, <b>gre</b>, <b>local</b>, or <b>lport</b></dd> 
<dt><b>index</b></dt> 
<dd>integer</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>Represents the name of the mirror.</dd> 
<dt><b>filter</b>: string, one of <b>both</b>, <b>from-lport</b>, or <b>to-lport</b></dt> 
<dd>The value of this field represents selection criteria of the mirror. <b>to-lport</b> mirrors the packets coming into logical port. <b>from-lport</b> mirrors the packets going out of logical port. <b>both</b> mirrors for both directions.</dd> 
<dt><b>sink</b>: string</dt> 
<dd>The value of this field represents the destination/sink of the mirror. If the <i>type</i> is <b>gre</b> or <b>erspan</b>, the value indicates the tunnel remote IP (either IPv4 or IPv6). For a <i>type</i> of <b>local</b>, this field defines a local interface on the OVS integration bridge to be used as the mirror destination. The interface must possess external-ids:mirror-id that matches this string.</dd> 
<dt><b>type</b>: string, one of <b>erspan</b>, <b>gre</b>, <b>local</b>, or <b>lport</b></dt> 
<dd>The value of this field specifies the mirror type - <b>gre</b>, <b>erspan</b>, <b>local</b> or <b>lport</b>.</dd> 
<dt><b>index</b>: integer</dt> 
<dd>The value of this field represents the tunnel ID. If the configured tunnel type is <b>gre</b>, this field represents the <b>GRE</b> key value and if the configured tunnel type is <b>erspan</b> it represents the <b>erspan_idx</b> value. It is ignored if the type is <b>local</b>.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Meter TABLE</h2>
<p>Each row in this table represents a meter that can be used for QoS or rate-limiting.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>unit</b></dt> 
<dd>string, either <b>kbps</b> or <b>pktps</b></dd> 
<dt><b>bands</b></dt> 
<dd>set of 1 or more <b>Meter_Band</b>s</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>A name for this meter.</dd> 
 
<dd>Names that begin with &quot;__&quot; (two underscores) are reserved for OVN internal use and should not be added manually.</dd> 
<dt><b>unit</b>: string, either <b>kbps</b> or <b>pktps</b></dt> 
<dd>The unit for <b>rate</b> and <b>burst_rate</b> parameters in the <b>bands</b> entry. <b>kbps</b> specifies kilobits per second, and <b>pktps</b> specifies packets per second.</dd> 
<dt><b>bands</b>: set of 1 or more <b>Meter_Band</b>s</dt> 
<dd>The bands associated with this meter. Each band specifies a rate above which the band is to take the action <b>action</b>. If multiple bands’ rates are exceeded, then the band with the highest rate among the exceeded bands is selected.</dd>
</dl> <h2>Meter_Band TABLE</h2>
<p>Each row in this table represents a meter band which specifies the rate above which the configured action should be applied. These bands are referenced by the <b>bands</b> column in the <b>Meter</b> table.</p> <h3>Summary:</h3>
<dl> 
<dt><b>action</b></dt> 
<dd>string, must be <b>drop</b></dd> 
<dt><b>rate</b></dt> 
<dd>integer, in range 1 to 4,294,967,295</dd> 
<dt><b>burst_size</b></dt> 
<dd>integer, in range 0 to 4,294,967,295</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>action</b>: string, must be <b>drop</b></dt> 
<dd>The action to execute when this band matches. The only supported action is <b>drop</b>.</dd> 
<dt><b>rate</b>: integer, in range 1 to 4,294,967,295</dt> 
<dd>The rate limit for this band, in kilobits per second or bits per second, depending on whether the parent <b>Meter</b> entry’s <b>unit</b> column specified <b>kbps</b> or <b>pktps</b>.</dd> 
<dt><b>burst_size</b>: integer, in range 0 to 4,294,967,295</dt> 
<dd>The maximum burst allowed for the band in kilobits or packets, depending on whether <b>kbps</b> or <b>pktps</b> was selected in the parent <b>Meter</b> entry’s <b>unit</b> column. If the size is zero, the switch is free to select some reasonable value depending on its configuration.</dd>
</dl> <h2>Datapath_Binding TABLE</h2>
<p>Each row in this table represents a logical datapath, which implements a logical pipeline among the ports in the <b>Port_Binding</b> table associated with it. In practice, the pipeline in a given logical datapath implements either a logical switch or a logical router.</p>
<p>The main purpose of a row in this table is provide a physical binding for a logical datapath. A logical datapath does not have a physical location, so its physical binding information is limited: just <b>tunnel_key</b>. The rest of the data in this table does not affect packet forwarding.</p> <h3>Summary:</h3>
<dl> 
<dt><b>tunnel_key</b></dt> 
<dd>integer, in range 1 to 16,777,215 (must be unique within table)</dd> 
<dt><b>load_balancers</b></dt> 
<dd>set of uuids</dd> 
<dt><i>OVN_Northbound Relationship:</i></dt> 

</dl>
<dl> 
<dt><b>type</b></dt> 
<dd>optional string, either <b>logical-router</b> or <b>logical-switch</b></dd> 
<dt><b>nb_uuid</b></dt> 
<dd>optional uuid</dd> 
<dt><b>external_ids : interconn-ts</b></dt> 
<dd>optional string</dd> 
<dt><i>Naming:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids : name</b></dt> 
<dd>optional string</dd> 
<dt><b>external_ids : name2</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>tunnel_key</b>: integer, in range 1 to 16,777,215 (must be unique within table)</dt> 
<dd>The tunnel key value to which the logical datapath is bound. The <b>Tunnel Encapsulation</b> section in <b>ovn-architecture</b>(7) describes how tunnel keys are constructed for each supported encapsulation.</dd> 
<dt><b>load_balancers</b>: set of uuids</dt> 
<dd>Not used anymore; kept for backwards compatibility of the schema.</dd>
</dl>

<p><i>OVN_Northbound Relationship:</i></p>
<p>Each row in <b>Datapath_Binding</b> is associated with some logical datapath. <b>ovn-northd</b> uses these keys to track the association of a logical datapath with concepts in the <b>OVN_Northbound</b> database.</p>
<dl> 
<dt><b>type</b>: optional string, either <b>logical-router</b> or <b>logical-switch</b></dt> 
<dd>This represents the type of the northbound logical datapath that is represented by this southbound <b>Datapath_Binding</b>. The possible values for this are:</dd>
</dl> <ul> <li><b>logical-switch</b></li> <li><b>logical-router</b></li>
</ul> <dl> 
<dt><b>nb_uuid</b>: optional uuid</dt> 
<dd>This is the UUID of the corresponding northbound logical datapath represented by this southbound <b>Datapath_Binding</b>.</dd> 
<dt><b>external_ids : interconn-ts</b>: optional string</dt> 
<dd>For a logical datapath that represents a logical switch that represents a transit switch for interconnection, <b>ovn-northd</b> stores in this key the value of the same <b>interconn-ts</b> key of the <b>external_ids</b> column of the corresponding <b>Logical_Switch</b> row in the <b>OVN_Northbound</b> database.</dd>
</dl>

<p><i>Naming:</i></p>
<p><b>ovn-northd</b> copies these from the name fields in the <b>OVN_Northbound</b> database, either from <b>name</b> and <b>external_ids:neutron:router_name</b> in the <b>Logical_Router</b> table or from <b>name</b> and <b>external_ids:neutron:network_name</b> in the <b>Logical_Switch</b> table.</p>
<dl> 
<dt><b>external_ids : name</b>: optional string</dt> 
<dd>A name for the logical datapath.</dd> 
<dt><b>external_ids : name2</b>: optional string</dt> 
<dd>Another name for the logical datapath.</dd>
</dl>

<p><i>Common Columns:</i></p>
<p>The overall purpose of these columns is described under <b>Common</b> <b>Columns</b> at the beginning of this document.</p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 

</dl> <h2>Port_Binding TABLE</h2>
<p>Each row in this table binds a logical port to a realization. For most logical ports, this means binding to some physical location, for example by binding a logical port to a VIF that belongs to a VM running on a particular hypervisor. Other logical ports, such as logical patch ports, can be realized without a specific physical location, but their bindings are still expressed through rows in this table.</p>
<p>For every <b>Logical_Switch_Port</b> record in <b>OVN_Northbound</b> database, <b>ovn-northd</b> creates a record in this table. <b>ovn-northd</b> populates and maintains every column except the <b>chassis</b> and <b>virtual_parent</b> columns, which it leaves empty in new records.</p>
<p><b>ovn-controller</b>/<b>ovn-controller-vtep</b> populates the <b>chassis</b> column for the records that identify the logical ports that are located on its hypervisor/gateway, which <b>ovn-controller</b>/<b>ovn-controller-vtep</b> in turn finds out by monitoring the local hypervisor’s Open_vSwitch database, which identifies logical ports via the conventions described in <b>IntegrationGuide.rst</b>. (The exceptions are for <b>Port_Binding</b> records with <b>type</b> of <b>l3gateway</b>, whose locations are identified by <b>ovn-northd</b> via the <b>options:l3gateway-chassis</b> column in this table. <b>ovn-controller</b> is still responsible to populate the <b>chassis</b> column.)</p>
<p><b>ovn-controller</b> also populates the <b>virtual_parent</b> column of records whose <b>type</b> is <b>virtual</b>.</p>
<p>When a chassis shuts down gracefully, it should clean up the <b>chassis</b> column that it previously had populated. (This is not critical because resources hosted on the chassis are equally unreachable regardless of whether their rows are present.) To handle the case where a VM is shut down abruptly on one chassis, then brought up again on a different one, <b>ovn-controller</b>/<b>ovn-controller-vtep</b> must overwrite the <b>chassis</b> column with new information.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Core Features:</i></dt> 

</dl>
<dl> 
<dt><b>datapath</b></dt> 
<dd><b>Datapath_Binding</b></dd> 
<dt><b>logical_port</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>encap</b></dt> 
<dd>optional weak reference to <b>Encap</b></dd> 
<dt><b>additional_encap</b></dt> 
<dd>set of weak reference to <b>Encap</b>s</dd> 
<dt><b>chassis</b></dt> 
<dd>optional weak reference to <b>Chassis</b></dd> 
<dt><b>additional_chassis</b></dt> 
<dd>set of weak reference to <b>Chassis</b></dd> 
<dt><b>gateway_chassis</b></dt> 
<dd>set of <b>Gateway_Chassis</b>es</dd> 
<dt><b>ha_chassis_group</b></dt> 
<dd>optional <b>HA_Chassis_Group</b></dd> 
<dt><b>up</b></dt> 
<dd>optional boolean</dd> 
<dt><b>tunnel_key</b></dt> 
<dd>integer, in range 1 to 32,767</dd> 
<dt><b>mac</b></dt> 
<dd>set of strings</dd> 
<dt><b>port_security</b></dt> 
<dd>set of strings</dd> 
<dt><b>mirror_port</b></dt> 
<dd>optional string</dd> 
<dt><b>type</b></dt> 
<dd>string</dd> 
<dt><b>requested_chassis</b></dt> 
<dd>optional weak reference to <b>Chassis</b></dd> 
<dt><b>requested_additional_chassis</b></dt> 
<dd>set of weak reference to <b>Chassis</b></dd>
</dl><dl> 
<dt><b>mirror_rules</b></dt> 
<dd>set of weak reference to <b>Mirror</b>s</dd> 
<dt><i>Patch Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : peer</b></dt> 
<dd>optional string</dd> 
<dt><b>nat_addresses</b></dt> 
<dd>set of strings</dd>
</dl><dl> 
<dt><i>L3 Gateway Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : peer</b></dt> 
<dd>optional string</dd> 
<dt><b>options : l3gateway-chassis</b></dt> 
<dd>optional string</dd> 
<dt><b>nat_addresses</b></dt> 
<dd>set of strings</dd>
</dl><dl> 
<dt><i>Localnet Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : network_name</b></dt> 
<dd>optional string</dd> 
<dt><b>tag</b></dt> 
<dd>optional integer, in range 1 to 4,095</dd>
</dl><dl> 
<dt><i>L2 Gateway Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : network_name</b></dt> 
<dd>optional string</dd> 
<dt><b>options : l2gateway-chassis</b></dt> 
<dd>optional string</dd> 
<dt><b>tag</b></dt> 
<dd>optional integer, in range 1 to 4,095</dd>
</dl><dl> 
<dt><i>VTEP Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : vtep-physical-switch</b></dt> 
<dd>optional string</dd> 
<dt><b>options : vtep-logical-switch</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>VMI (or VIF) Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : requested-chassis</b></dt> 
<dd>optional string</dd> 
<dt><b>options : requested-encap-ip</b></dt> 
<dd>optional string</dd> 
<dt><b>options : activation-strategy</b></dt> 
<dd>optional string</dd> 
<dt><b>options : additional-chassis-activated</b></dt> 
<dd>optional string</dd> 
<dt><b>options : iface-id-ver</b></dt> 
<dd>optional string</dd> 
<dt><b>options : qos_min_rate</b></dt> 
<dd>optional string</dd> 
<dt><b>options : qos_max_rate</b></dt> 
<dd>optional string</dd> 
<dt><b>options : qos_burst</b></dt> 
<dd>optional string</dd> 
<dt><b>options : qos_physical_network</b></dt> 
<dd>optional string</dd> 
<dt><b>options : qdisc_queue_id</b></dt> 
<dd>optional string, containing an integer, in range 1 to 61,440</dd> 
<dt><b>options : dynamic-routing-advertise</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Distributed Gateway Port Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : chassis-redirect-port</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Chassis Redirect Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : distributed-port</b></dt> 
<dd>optional string</dd> 
<dt><b>options : redirect-type</b></dt> 
<dd>optional string</dd> 
<dt><b>options : always-redirect</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Dynamic Routing:</i></dt> 

</dl>
<dl> 
<dt><b>options : dynamic-routing-redistribute-local-only</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : dynamic-routing-no-learning</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd>
</dl><dl> 
<dt><i>Nested Containers:</i></dt> 

</dl>
<dl> 
<dt><b>parent_port</b></dt> 
<dd>optional string</dd> 
<dt><b>tag</b></dt> 
<dd>optional integer, in range 1 to 4,095</dd>
</dl><dl> 
<dt><i>Virtual ports:</i></dt> 

</dl>
<dl> 
<dt><b>virtual_parent</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Naming:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids : name</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<p><i>Core Features:</i></p>
<dl> 
<dt><b>datapath</b>: <b>Datapath_Binding</b></dt> 
<dd>The logical datapath to which the logical port belongs.</dd> 
<dt><b>logical_port</b>: string (must be unique within table)</dt> 
<dd>A logical port. For a logical switch port, this is taken from <b>name</b> in the OVN_Northbound database’s <b>Logical_Switch_Port</b> table. For a logical router port, this is taken from <b>name</b> in the OVN_Northbound database’s <b>Logical_Router_port</b> table. (This means that logical switch ports and router port names must not share names in an OVN deployment.) OVN does not prescribe a particular format for the logical port ID.</dd> 
<dt><b>encap</b>: optional weak reference to <b>Encap</b></dt> 
<dd>Points to preferred encapsulation configuration to transmit logical dataplane packets to this chassis. The entry is reference to a <b>Encap</b> record.</dd> 
<dt><b>additional_encap</b>: set of weak reference to <b>Encap</b>s</dt> 
<dd>Points to preferred encapsulation configuration to transmit logical dataplane packets to this additional chassis. The entry is reference to a <b>Encap</b> record. See also <b>additional_chassis</b>.</dd> 
<dt><b>chassis</b>: optional weak reference to <b>Chassis</b></dt> 
<dd>The meaning of this column depends on the value of the <b>type</b> column. This is the meaning for each <b>type</b></dd>
</dl> <dl> 
<dt>(empty string)</dt> 
<dd>The physical location of the logical port. To successfully identify a chassis, this column must be a <b>Chassis</b> record. This is populated by <b>ovn-controller</b>.</dd> 
<dt>vtep</dt> 
<dd>The physical location of the hardware_vtep gateway. To successfully identify a chassis, this column must be a <b>Chassis</b> record. This is populated by <b>ovn-controller-vtep</b>.</dd> 
<dt>localnet</dt> 
<dd>Always empty. A localnet port is realized on every chassis that has connectivity to the corresponding physical network.</dd> 
<dt>localport</dt> 
<dd>Always empty. A localport port is present on every chassis.</dd> 
<dt>l3gateway</dt> 
<dd>The physical location of the L3 gateway. To successfully identify a chassis, this column must be a <b>Chassis</b> record. This is populated by <b>ovn-controller</b> based on the value of the <b>options:l3gateway-chassis</b> column in this table.</dd> 
<dt>l2gateway</dt> 
<dd>The physical location of this L2 gateway. To successfully identify a chassis, this column must be a <b>Chassis</b> record. This is populated by <b>ovn-controller</b> based on the value of the <b>options:l2gateway-chassis</b> column in this table.</dd>
</dl> <dl> 
<dt><b>additional_chassis</b>: set of weak reference to <b>Chassis</b></dt> 
<dd>The meaning of this column is the same as for the <b>chassis</b>. The column is used to track an additional physical location of the logical port. Used with regular (empty <b>type</b>) port bindings.</dd> 
<dt><b>gateway_chassis</b>: set of <b>Gateway_Chassis</b>es</dt> 
<dd>A list of <b>Gateway_Chassis</b>.</dd> 
 
<dd>This should only be populated for ports with <b>type</b> set to <b>chassisredirect</b>. This column defines the list of chassis used as gateways where traffic will be redirected through.</dd> 
<dt><b>ha_chassis_group</b>: optional <b>HA_Chassis_Group</b></dt> 
<dd>This should only be populated for ports with <b>type</b> set to <b>chassisredirect</b>. This column defines the HA chassis group with a list of HA chassis used as gateways where traffic will be redirected through.</dd> 
<dt><b>up</b>: optional boolean</dt> 
<dd>This is set to <b>true</b> whenever all OVS flows required by this Port_Binding have been installed. This is populated by <b>ovn-controller</b>.</dd> 
<dt><b>tunnel_key</b>: integer, in range 1 to 32,767</dt> 
<dd>A number that represents the logical port in the key (e.g. Geneve TLV) field carried within tunnel protocol packets.</dd> 
 
<dd>The tunnel ID must be unique within the scope of a logical datapath.</dd> 
<dt><b>mac</b>: set of strings</dt> 
<dd>This column is a misnomer as it may contain MAC addresses and IP addresses. It is copied from the <b>addresses</b> column in the <b>Logical_Switch_Port</b> table in the Northbound database. It follows the same format as that column.</dd> 
<dt><b>port_security</b>: set of strings</dt> 
<dd>This column controls the addresses from which the host attached to the logical port (``the host’’) is allowed to send packets and to which it is allowed to receive packets. If this column is empty, all addresses are permitted.</dd> 
 
<dd>It is copied from the <b>port_security</b> column in the <b>Logical_Switch_Port</b> table in the Northbound database. It follows the same format as that column.</dd> 
<dt><b>mirror_port</b>: optional string</dt> 
<dd>Points to mirror target port fot lport mirror type.</dd> 
<dt><b>type</b>: string</dt> 
<dd>A type for this logical port. Logical ports can be used to model other types of connectivity into an OVN logical switch. The following types are defined:</dd>
</dl> <dl> 
<dt>(empty string)</dt> 
<dd>VM (or VIF) interface.</dd> 
<dt><b>patch</b></dt> 
<dd>One of a pair of logical ports that act as if connected by a patch cable. Useful for connecting two logical datapaths, e.g. to connect a logical router to a logical switch or to another logical router.</dd> 
<dt><b>l3gateway</b></dt> 
<dd>One of a pair of logical ports that act as if connected by a patch cable across multiple chassis. Useful for connecting a logical switch with a Gateway router (which is only resident on a particular chassis).</dd> 
<dt><b>localnet</b></dt> 
<dd>A connection to a locally accessible network from <b>ovn-controller</b> instances that have a corresponding bridge mapping. A logical switch can have multiple <b>localnet</b> ports attached. This type is used to model direct connectivity to existing networks. In this case, each chassis should have a mapping for one of the physical networks only. Note: nothing said above implies that a chassis cannot be plugged to multiple physical networks as long as they belong to different switches.</dd> 
<dt><b>localport</b></dt> 
<dd>A connection to a local VIF. Traffic that arrives on a <b>localport</b> is never forwarded over a tunnel to another chassis. These ports are present on every chassis and have the same address in all of them. This is used to model connectivity to local services that run on every hypervisor.</dd> 
<dt><b>l2gateway</b></dt> 
<dd>An L2 connection to a physical network. The chassis this <b>Port_Binding</b> is bound to will serve as an L2 gateway to the network named by <b>options</b>:<b>network_name</b>.</dd> 
<dt><b>vtep</b></dt> 
<dd>A port to a logical switch on a VTEP gateway chassis. In order to get this port correctly recognized by the OVN controller, the <b>options</b>:<b>vtep-physical-switch</b> and <b>options</b>:<b>vtep-logical-switch</b> must also be defined.</dd> 
<dt><b>chassisredirect</b></dt> 
<dd>A logical port that represents a particular instance, bound to a specific chassis, of an otherwise distributed parent port (e.g. of type <b>patch</b>). A <b>chassisredirect</b> port should never be used as an <b>inport</b>. When an ingress pipeline sets the <b>outport</b>, it may set the value to a logical port of type <b>chassisredirect</b>. This will cause the packet to be directed to a specific chassis to carry out the egress pipeline. At the beginning of the egress pipeline, the <b>outport</b> will be reset to the value of the distributed port.</dd> 
<dt><b>virtual</b></dt> 
<dd>Represents a logical port with an <b>virtual ip</b>. This <b>virtual ip</b> can be configured on a logical port (which is referred as virtual parent).</dd>
</dl> <dl> 
<dt><b>requested_chassis</b>: optional weak reference to <b>Chassis</b></dt> 
<dd>This column exists so that the ovn-controller can effectively monitor all <b>Port_Binding</b> records destined for it, and is a supplement to the <b>options:requested-chassis</b> option. The option is still required so that the ovn-controller can check the CMS intent when the chassis pointed to does not currently exist, which for example occurs when the ovn-controller is stopped without passing the -restart argument. This column must be a <b>Chassis</b> record. This is populated by <b>ovn-northd</b> when the <b>options:requested-chassis</b> is defined and contains a string matching the name or hostname of an existing chassis. See also <b>requested_additional_chassis</b>.</dd> 
<dt><b>requested_additional_chassis</b>: set of weak reference to <b>Chassis</b></dt> 
<dd>This column exists so that the ovn-controller can effectively monitor all <b>Port_Binding</b> records destined for it, and is a supplement to the <b>options:requested-chassis</b> option when multiple chassis are listed. This column must be a list of <b>Chassis</b> records. This is populated by <b>ovn-northd</b> when the <b>options:requested-chassis</b> is defined as a list of chassis names or hostnames. See also <b>requested_chassis</b>.</dd> 
<dt><b>mirror_rules</b>: set of weak reference to <b>Mirror</b>s</dt> 
<dd>Mirror rules that apply to the port binding. Please see the <b>Mirror</b> table.</dd>
</dl>

<p><i>Patch Options:</i></p>
<p>These options apply to logical ports with <b>type</b> of <b>patch</b>.</p>
<dl> 
<dt><b>options : peer</b>: optional string</dt> 
<dd>The <b>logical_port</b> in the <b>Port_Binding</b> record for the other side of the patch. The named <b>logical_port</b> must specify this <b>logical_port</b> in its own <b>peer</b> option. That is, the two patch logical ports must have reversed <b>logical_port</b> and <b>peer</b> values.</dd> 
<dt><b>nat_addresses</b>: set of strings</dt> 
<dd>MAC address followed by a list of SNAT and DNAT external IP addresses, followed by <b>is_chassis_resident(&quot;</b><i>lport</i><b>&quot;)</b>, where <i>lport</i> is the name of a logical port on the same chassis where the corresponding NAT rules are applied. This is used to send gratuitous ARPs for SNAT and DNAT external IP addresses via <b>localnet</b>, from the chassis where <i>lport</i> resides. Example: <b>80:fa:5b:06:72:b7 158.36.44.22</b> <b>158.36.44.24 is_chassis_resident(&quot;foo1&quot;)</b>. This would result in generation of gratuitous ARPs for IP addresses 158.36.44.22 and 158.36.44.24 with a MAC address of 80:fa:5b:06:72:b7 from the chassis where the logical port &quot;foo1&quot; resides.</dd>
</dl>

<p><i>L3 Gateway Options:</i></p>
<p>These options apply to logical ports with <b>type</b> of <b>l3gateway</b>.</p>
<dl> 
<dt><b>options : peer</b>: optional string</dt> 
<dd>The <b>logical_port</b> in the <b>Port_Binding</b> record for the other side of the ’l3gateway’ port. The named <b>logical_port</b> must specify this <b>logical_port</b> in its own <b>peer</b> option. That is, the two ’l3gateway’ logical ports must have reversed <b>logical_port</b> and <b>peer</b> values.</dd> 
<dt><b>options : l3gateway-chassis</b>: optional string</dt> 
<dd>The <b>chassis</b> in which the port resides.</dd> 
<dt><b>nat_addresses</b>: set of strings</dt> 
<dd>MAC address of the <b>l3gateway</b> port followed by a list of SNAT and DNAT external IP addresses. This is used to send gratuitous ARPs for SNAT and DNAT external IP addresses via <b>localnet</b>. Example: <b>80:fa:5b:06:72:b7 158.36.44.22 158.36.44.24</b>. This would result in generation of gratuitous ARPs for IP addresses 158.36.44.22 and 158.36.44.24 with a MAC address of 80:fa:5b:06:72:b7. This is used in OVS version 2.8 and later versions.</dd>
</dl>

<p><i>Localnet Options:</i></p>
<p>These options apply to logical ports with <b>type</b> of <b>localnet</b>.</p>
<dl> 
<dt><b>options : network_name</b>: optional string</dt> 
<dd>Required. <b>ovn-controller</b> uses the configuration entry <b>ovn-bridge-mappings</b> to determine how to connect to this network. <b>ovn-bridge-mappings</b> is a list of network names mapped to a local OVS bridge that provides access to that network. An example of configuring <b>ovn-bridge-mappings</b> would be: .IP <pre><b>$ ovs-vsctl set open . external-ids:ovn-bridge-mappings=physnet1:br-eth0,physnet2:br-eth1</b></pre> </dd> 
 
<dd>When a logical switch has a <b>localnet</b> port attached, every chassis that may have a local vif attached to that logical switch must have a bridge mapping configured to reach that <b>localnet</b>. Traffic that arrives on a <b>localnet</b> port is never forwarded over a tunnel to another chassis. If there are multiple <b>localnet</b> ports in a logical switch, each chassis should only have a single bridge mapping for one of the physical networks. Note: In case of multiple <b>localnet</b> ports, to provide interconnectivity between all VIFs located on different chassis with different fabric connectivity, the fabric should implement some form of routing between the segments.</dd> 
<dt><b>tag</b>: optional integer, in range 1 to 4,095</dt> 
<dd>If set, indicates that the port represents a connection to a specific VLAN on a locally accessible network. The VLAN ID is used to match incoming traffic and is also added to outgoing traffic.</dd>
</dl>

<p><i>L2 Gateway Options:</i></p>
<p>These options apply to logical ports with <b>type</b> of <b>l2gateway</b>.</p>
<dl> 
<dt><b>options : network_name</b>: optional string</dt> 
<dd>Required. <b>ovn-controller</b> uses the configuration entry <b>ovn-bridge-mappings</b> to determine how to connect to this network. <b>ovn-bridge-mappings</b> is a list of network names mapped to a local OVS bridge that provides access to that network. An example of configuring <b>ovn-bridge-mappings</b> would be: .IP <pre><b>$ ovs-vsctl set open . external-ids:ovn-bridge-mappings=physnet1:br-eth0,physnet2:br-eth1</b></pre> </dd> 
 
<dd>When a logical switch has a <b>l2gateway</b> port attached, the chassis that the <b>l2gateway</b> port is bound to must have a bridge mapping configured to reach the network identified by <b>network_name</b>.</dd> 
<dt><b>options : l2gateway-chassis</b>: optional string</dt> 
<dd>Required. The <b>chassis</b> in which the port resides.</dd> 
<dt><b>tag</b>: optional integer, in range 1 to 4,095</dt> 
<dd>If set, indicates that the gateway is connected to a specific VLAN on the physical network. The VLAN ID is used to match incoming traffic and is also added to outgoing traffic.</dd>
</dl>

<p><i>VTEP Options:</i></p>
<p>These options apply to logical ports with <b>type</b> of <b>vtep</b>.</p>
<dl> 
<dt><b>options : vtep-physical-switch</b>: optional string</dt> 
<dd>Required. The name of the VTEP gateway.</dd> 
<dt><b>options : vtep-logical-switch</b>: optional string</dt> 
<dd>Required. A logical switch name connected by the VTEP gateway. Must be set when <b>type</b> is <b>vtep</b>.</dd>
</dl>

<p><i>VMI (or VIF) Options:</i></p>
<p>These options apply to logical ports with <b>type</b> having (empty string)</p>
<dl> 
<dt><b>options : requested-chassis</b>: optional string</dt> 
<dd>If set, identifies a specific chassis (by name or hostname) that is allowed to bind this port. Using this option will prevent thrashing between two chassis trying to bind the same port during a live migration. It can also prevent similar thrashing due to a mis-configuration, if a port is accidentally created on more than one chassis.</dd> 
 
<dd>If set to a comma separated list, the first entry identifies the main chassis and the rest are one or more additional chassis that are allowed to bind the same port.</dd> 
 
<dd>When multiple chassis are set for the port, and the logical switch is connected to an external network through a <b>localnet</b> port, tunneling is enforced for the port to guarantee delivery of packets directed to the port to all its locations. This has MTU implications because the network used for tunneling must have MTU larger than <b>localnet</b> for stable connectivity.</dd> 
<dt><b>options : requested-encap-ip</b>: optional string</dt> 
<dd>If set, <b>ovn-northd</b> resolves and sets <b>encap</b> for this port based on the requested tunnel endpoint IP. If absent, <b>ovn-controller</b> may manage <b>encap</b> from local interface <b>external_ids:encap-ip</b>.</dd> 
<dt><b>options : activation-strategy</b>: optional string</dt> 
<dd>If used with multiple chassis set in <b>requested-chassis</b>, specifies an activation strategy for all additional chassis. By default, no activation strategy is used, meaning additional port locations are immediately available for use. The option supports a comma separated list where you can combine 3 protocols, &quot;rarp&quot;, &quot;garp&quot; and &quot;na&quot;. When any of the protocols is set, the port is blocked for ingress and egress communication until a specified protocol packet is sent from a new location. The activation strategy is useful in live migration scenarios for virtual machines.</dd> 
<dt><b>options : additional-chassis-activated</b>: optional string</dt> 
<dd>When <b>activation-strategy</b> is set, this option indicates that the port was activated using the strategy specified.</dd> 
<dt><b>options : iface-id-ver</b>: optional string</dt> 
<dd>If set, this port will be bound by <b>ovn-controller</b> only if this same key and value is configured in the <b>external_ids</b> column in the Open_vSwitch database’s <b>Interface</b> table.</dd> 
<dt><b>options : qos_min_rate</b>: optional string</dt> 
<dd>If set, indicates the minimum guaranteed rate available for data sent from this interface, in bit/s.</dd> 
<dt><b>options : qos_max_rate</b>: optional string</dt> 
<dd>If set, indicates the maximum rate for data sent from this interface, in bit/s. The traffic will be shaped according to this limit.</dd> 
<dt><b>options : qos_burst</b>: optional string</dt> 
<dd>If set, indicates the maximum burst size for data sent from this interface, in bits.</dd> 
<dt><b>options : qos_physical_network</b>: optional string</dt> 
<dd>If set, indicates the name of the egress network name where traffic shaping will be applied.</dd> 
<dt><b>options : qdisc_queue_id</b>: optional string, containing an integer, in range 1 to 61,440</dt> 
<dd>Indicates the queue number on the physical device. This is same as the <b>queue_id</b> used in OpenFlow in <b>struct</b> <b>ofp_action_enqueue</b>.</dd> 
<dt><b>options : dynamic-routing-advertise</b>: optional string</dt> 
<dd>If the CMS sets <b>other_config:dynamic-routing-redistribute</b> to <b>fdb</b> and/or <b>ip</b>, this parameter is used by the CMS to enable/disable the advertisement of LSP IPs/MAC binding. Default: <b>true</b>.</dd>
</dl>

<p><i>Distributed Gateway Port Options:</i></p>
<p>These options apply to the distributed parent ports of logical ports with <b>type</b> of <b>chasssisredirect</b>.</p>
<dl> 
<dt><b>options : chassis-redirect-port</b>: optional string</dt> 
<dd>The name of the chassis redirect port derived from this port if this port is a distributed parent of a chassis redirect port.</dd>
</dl>

<p><i>Chassis Redirect Options:</i></p>
<p>These options apply to logical ports with <b>type</b> of <b>chassisredirect</b>.</p>
<dl> 
<dt><b>options : distributed-port</b>: optional string</dt> 
<dd>The name of the distributed port for which this <b>chassisredirect</b> port represents a particular instance.</dd> 
<dt><b>options : redirect-type</b>: optional string</dt> 
<dd>The value is copied from the column <b>options</b> in the OVN_Northbound database’s <b>Logical_Router_Port</b> table for the distributed parent of this port.</dd> 
<dt><b>options : always-redirect</b>: optional string</dt> 
<dd>A boolean option that is set to true if the distributed parent of this chassis redirect port does not need distributed processing.</dd>
</dl>

<p><i>Dynamic Routing:</i></p>
<dl> 
<dt><b>options : dynamic-routing-redistribute-local-only</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> is set to <b>true</b>.</dd> 
 
<dd>This controls whether <b>ovn-controller</b> will advertise <b>Advertised_Route</b> records only on the chassis where their <b>tracked_port</b> is bound. Default: <b>false</b>.</dd> 
<dt><b>options : dynamic-routing-no-learning</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> is set to <b>true</b>.</dd> 
 
<dd>This option disables adding routes to <b>Learned_Route</b> and will also remove learned routes.</dd>
</dl>

<p><i>Nested Containers:</i></p>
<p>These columns support containers nested within a VM. Specifically, they are used when <b>type</b> is empty and <b>logical_port</b> identifies the interface of a container spawned inside a VM. They are empty for containers or VMs that run directly on a hypervisor.</p>
<dl> 
<dt><b>parent_port</b>: optional string</dt> 
<dd>This is taken from <b>parent_name</b> in the OVN_Northbound database’s <b>Logical_Switch_Port</b> table.</dd> 
<dt><b>tag</b>: optional integer, in range 1 to 4,095</dt> 
<dd>Identifies the VLAN tag in the network traffic associated with that container’s network interface.</dd> 
 
<dd>This column is used for a different purpose when <b>type</b> is <b>localnet</b> (see <b>Localnet Options</b>, above) or <b>l2gateway</b> (see <b>L2 Gateway Options</b>, above).</dd>
</dl>

<p><i>Virtual ports:</i></p>
<dl> 
<dt><b>virtual_parent</b>: optional string</dt> 
<dd>This column is set by <b>ovn-controller</b> with one of the value from the <b>options:virtual-parents</b> in the OVN_Northbound database’s <b>Logical_Switch_Port</b> table when the OVN action <b>bind_vport</b> is executed. <b>ovn-controller</b> also sets the <b>chassis</b> column when it executes this action with its chassis id.</dd> 
 
<dd><b>ovn-controller</b> sets this column only if the <b>type</b> is &quot;virtual&quot;.</dd>
</dl>

<p><i>Naming:</i></p>
<dl> 
<dt><b>external_ids : name</b>: optional string</dt> 
<dd>For a logical switch port, <b>ovn-northd</b> copies this from <b>external_ids:neutron:port_name</b> in the <b>Logical_Switch_Port</b> table in the OVN_Northbound database, if it is a nonempty string.</dd> 
 
<dd>For a logical switch port, <b>ovn-northd</b> does not currently set this key.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd> 
 
<dd>The <b>ovn-northd</b> program populates this column with all entries into the <b>external_ids</b> column of the <b>Logical_Switch_Port</b> and <b>Logical_Router_Port</b> tables of the <b>OVN_Northbound</b> database.</dd>
</dl> <h2>MAC_Binding TABLE</h2>
<p>Each row in this table specifies a binding from an IP address to an Ethernet address that has been discovered through ARP (for IPv4) or neighbor discovery (for IPv6). This table is primarily used to discover bindings on physical networks, because IP-to-MAC bindings for virtual machines are usually populated statically into the <b>Port_Binding</b> table.</p>
<p>This table expresses a functional relationship: <b>MAC_Binding</b>(<b>logical_port</b>, <b>ip</b>) = <b>mac</b>.</p>
<p>In outline, the lifetime of a logical router’s MAC binding looks like this:</p> <dl> 
<dt>1.</dt> 
<dd>On hypervisor 1, a logical router determines that a packet should be forwarded to IP address <i>A</i> on one of its router ports. It uses its logical flow table to determine that <i>A</i> lacks a static IP-to-MAC binding and the <b>get_arp</b> action to determine that it lacks a dynamic IP-to-MAC binding.</dd> 
<dt>2.</dt> 
<dd>Using an OVN logical <b>arp</b> action, the logical router generates and sends a broadcast ARP request to the router port. It drops the IP packet.</dd> 
<dt>3.</dt> 
<dd>The logical switch attached to the router port delivers the ARP request to all of its ports. (It might make sense to deliver it only to ports that have no static IP-to-MAC bindings, but this could also be surprising behavior.)</dd> 
<dt>4.</dt> 
<dd>A host or VM on hypervisor 2 (which might be the same as hypervisor 1) attached to the logical switch owns the IP address in question. It composes an ARP reply and unicasts it to the logical router port’s Ethernet address.</dd> 
<dt>5.</dt> 
<dd>The logical switch delivers the ARP reply to the logical router port.</dd> 
<dt>6.</dt> 
<dd>The logical router flow table executes a <b>put_arp</b> action. To record the IP-to-MAC binding, <b>ovn-controller</b> adds a row to the <b>MAC_Binding</b> table.</dd> 
<dt>7.</dt> 
<dd>On hypervisor 1, <b>ovn-controller</b> receives the updated <b>MAC_Binding</b> table from the OVN southbound database. The next packet destined to <i>A</i> through the logical router is sent directly to the bound Ethernet address.</dd>
</dl> <p>In EVPN deployments, <b>ovn-controller</b> also writes rows to this table for MAC bindings learned through EVPN Type-2 routes (via FRR and the kernel neighbor table). These entries are keyed by the router port connected to the EVPN logical switch and behave identically to ARP/ND-learned bindings for consumption and aging purposes.</p> <h3>Summary:</h3>
<dl> 
<dt><b>logical_port</b></dt> 
<dd>string</dd> 
<dt><b>ip</b></dt> 
<dd>string</dd> 
<dt><b>mac</b></dt> 
<dd>string</dd> 
<dt><b>timestamp</b></dt> 
<dd>integer</dd> 
<dt><b>datapath</b></dt> 
<dd><b>Datapath_Binding</b></dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>logical_port</b>: string</dt> 
<dd>The logical port on which the binding was discovered.</dd> 
<dt><b>ip</b>: string</dt> 
<dd>The bound IP address.</dd> 
<dt><b>mac</b>: string</dt> 
<dd>The Ethernet address to which the IP is bound.</dd> 
<dt><b>timestamp</b>: integer</dt> 
<dd>The timestamp in msec when the MAC binding was added or updated. Records that existed before this column will have 0.</dd> 
<dt><b>datapath</b>: <b>Datapath_Binding</b></dt> 
<dd>The logical datapath to which the logical port belongs.</dd>
</dl> <h2>DHCP_Options TABLE</h2>
<p>Each row in this table stores the DHCP Options supported by native OVN DHCP. <b>ovn-northd</b> populates this table with the supported DHCP options. <b>ovn-controller</b> looks up this table to get the DHCP codes of the DHCP options defined in the &quot;put_dhcp_opts&quot; action. Please refer to the RFC 2132 <b>&quot;https://tools.ietf.org/html/rfc2132&quot;</b> for the possible list of DHCP options that can be defined here.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string</dd> 
<dt><b>code</b></dt> 
<dd>integer, in range 0 to 254</dd> 
<dt><b>type</b></dt> 
<dd>string, one of <b>bool</b>, <b>domains</b>, <b>host_id</b>, <b>ipv4</b>, <b>static_routes</b>, <b>str</b>, <b>uint16</b>, <b>uint32</b>, or <b>uint8</b></dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string</dt> 
<dd>Name of the DHCP option.</dd> 
 
<dd>Example. name=&quot;router&quot;</dd> 
<dt><b>code</b>: integer, in range 0 to 254</dt> 
<dd>DHCP option code for the DHCP option as defined in the RFC 2132.</dd> 
 
<dd>Example. code=3</dd> 
<dt><b>type</b>: string, one of <b>bool</b>, <b>domains</b>, <b>host_id</b>, <b>ipv4</b>, <b>static_routes</b>, <b>str</b>, <b>uint16</b>, <b>uint32</b>, or <b>uint8</b></dt> 
<dd>Data type of the DHCP option code.</dd>
</dl> <dl> 
<dt><b>value: bool</b></dt> 
<dd>This indicates that the value of the DHCP option is a bool.</dd>
<dd>Example. &quot;name=ip_forward_enable&quot;, &quot;code=19&quot;, &quot;type=bool&quot;.</dd> 
 
<dd>put_dhcp_opts(..., ip_forward_enable = 1,...)</dd></dl>
<dl> 
<dt><b>value: uint8</b></dt> 
<dd>This indicates that the value of the DHCP option is an unsigned int8 (8 bits)</dd>
<dd>Example. &quot;name=default_ttl&quot;, &quot;code=23&quot;, &quot;type=uint8&quot;.</dd> 
 
<dd>put_dhcp_opts(..., default_ttl = 50,...)</dd></dl>
<dl> 
<dt><b>value: uint16</b></dt> 
<dd>This indicates that the value of the DHCP option is an unsigned int16 (16 bits).</dd>
<dd>Example. &quot;name=mtu&quot;, &quot;code=26&quot;, &quot;type=uint16&quot;.</dd> 
 
<dd>put_dhcp_opts(..., mtu = 1450,...)</dd></dl>
<dl> 
<dt><b>value: uint32</b></dt> 
<dd>This indicates that the value of the DHCP option is an unsigned int32 (32 bits).</dd>
<dd>Example. &quot;name=lease_time&quot;, &quot;code=51&quot;, &quot;type=uint32&quot;.</dd> 
 
<dd>put_dhcp_opts(..., lease_time = 86400,...)</dd></dl>
<dl> 
<dt><b>value: ipv4</b></dt> 
<dd>This indicates that the value of the DHCP option is an IPv4 address or addresses.</dd>
<dd>Example. &quot;name=router&quot;, &quot;code=3&quot;, &quot;type=ipv4&quot;.</dd> 
 
<dd>put_dhcp_opts(..., router = 10.0.0.1,...)</dd> 
 
<dd>Example. &quot;name=dns_server&quot;, &quot;code=6&quot;, &quot;type=ipv4&quot;.</dd> 
 
<dd>put_dhcp_opts(..., dns_server = {8.8.8.8 7.7.7.7},...)</dd></dl>
<dl> 
<dt><b>value: static_routes</b></dt> 
<dd>This indicates that the value of the DHCP option contains a pair of IPv4 route and next hop addresses.</dd>
<dd>Example. &quot;name=classless_static_route&quot;, &quot;code=121&quot;, &quot;type=static_routes&quot;.</dd> 
 
<dd>put_dhcp_opts(..., classless_static_route = {30.0.0.0/24,10.0.0.4,0.0.0.0/0,10.0.0.1}...)</dd></dl>
<dl> 
<dt><b>value: str</b></dt> 
<dd>This indicates that the value of the DHCP option is a string.</dd>
<dd>Example. &quot;name=host_name&quot;, &quot;code=12&quot;, &quot;type=str&quot;.</dd></dl>
<dl> 
<dt><b>value: host_id</b></dt> 
<dd>This indicates that the value of the DHCP option is a host_id. It can either be a host_name or an IP address.</dd>
<dd>Example. &quot;name=tftp_server&quot;, &quot;code=66&quot;, &quot;type=host_id&quot;.</dd></dl>
<dl> 
<dt><b>value: domains</b></dt> 
<dd>This indicates that the value of the DHCP option is a domain name or a comma separated list of domain names.</dd>
<dd>Example. &quot;name=domain_search_list&quot;, &quot;code=119&quot;, &quot;type=domains&quot;.</dd></dl> <h2>DHCPv6_Options TABLE</h2>
<p>Each row in this table stores the DHCPv6 Options supported by native OVN DHCPv6. <b>ovn-northd</b> populates this table with the supported DHCPv6 options. <b>ovn-controller</b> looks up this table to get the DHCPv6 codes of the DHCPv6 options defined in the <b>put_dhcpv6_opts</b> action. Please refer to RFC 3315 and RFC 3646 for the list of DHCPv6 options that can be defined here.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string</dd> 
<dt><b>code</b></dt> 
<dd>integer, in range 0 to 254</dd> 
<dt><b>type</b></dt> 
<dd>string, one of <b>domain</b>, <b>ipv6</b>, <b>mac</b>, or <b>str</b></dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string</dt> 
<dd>Name of the DHCPv6 option.</dd> 
 
<dd>Example. name=&quot;ia_addr&quot;</dd> 
<dt><b>code</b>: integer, in range 0 to 254</dt> 
<dd>DHCPv6 option code for the DHCPv6 option as defined in the appropriate RFC.</dd> 
 
<dd>Example. code=3</dd> 
<dt><b>type</b>: string, one of <b>domain</b>, <b>ipv6</b>, <b>mac</b>, or <b>str</b></dt> 
<dd>Data type of the DHCPv6 option code.</dd>
</dl> <dl> 
<dt><b>value: ipv6</b></dt> 
<dd>This indicates that the value of the DHCPv6 option is an IPv6 address(es).</dd>
<dd>Example. &quot;name=ia_addr&quot;, &quot;code=5&quot;, &quot;type=ipv6&quot;.</dd> 
 
<dd>put_dhcpv6_opts(..., ia_addr = ae70::4,...)</dd></dl>
<dl> 
<dt><b>value: str</b></dt> 
<dd>This indicates that the value of the DHCPv6 option is a string.</dd>
<dd>Example. &quot;name=domain_search&quot;, &quot;code=24&quot;, &quot;type=str&quot;.</dd> 
 
<dd>put_dhcpv6_opts(..., domain_search = ovn.domain,...)</dd></dl>
<dl> 
<dt><b>value: mac</b></dt> 
<dd>This indicates that the value of the DHCPv6 option is a MAC address.</dd>
<dd>Example. &quot;name=server_id&quot;, &quot;code=2&quot;, &quot;type=mac&quot;.</dd> 
 
<dd>put_dhcpv6_opts(..., server_id = 01:02:03:04L05:06,...)</dd></dl> <h2>Connection TABLE</h2>
<p>Configuration for a database connection to an Open vSwitch database (OVSDB) client.</p>
<p>This table primarily configures the Open vSwitch database server (<b>ovsdb-server</b>).</p>
<p>The Open vSwitch database server can initiate and maintain active connections to remote clients. It can also listen for database connections.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Core Features:</i></dt> 

</dl>
<dl> 
<dt><b>target</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>read_only</b></dt> 
<dd>boolean</dd> 
<dt><b>role</b></dt> 
<dd>string</dd>
</dl><dl> 
<dt><i>Client Failure Detection and Handling:</i></dt> 

</dl>
<dl> 
<dt><b>max_backoff</b></dt> 
<dd>optional integer, at least 1,000</dd> 
<dt><b>inactivity_probe</b></dt> 
<dd>optional integer</dd>
</dl><dl> 
<dt><i>Status:</i></dt> 

</dl>
<dl> 
<dt><b>is_connected</b></dt> 
<dd>boolean</dd> 
<dt><b>status : last_error</b></dt> 
<dd>optional string</dd> 
<dt><b>status : state</b></dt> 
<dd>optional string, one of <b>ACTIVE</b>, <b>BACKOFF</b>, <b>CONNECTING</b>, <b>IDLE</b>, or <b>VOID</b></dd> 
<dt><b>status : sec_since_connect</b></dt> 
<dd>optional string, containing an integer, at least 0</dd> 
<dt><b>status : sec_since_disconnect</b></dt> 
<dd>optional string, containing an integer, at least 0</dd> 
<dt><b>status : locks_held</b></dt> 
<dd>optional string</dd> 
<dt><b>status : locks_waiting</b></dt> 
<dd>optional string</dd> 
<dt><b>status : locks_lost</b></dt> 
<dd>optional string</dd> 
<dt><b>status : n_connections</b></dt> 
<dd>optional string, containing an integer, at least 2</dd> 
<dt><b>status : bound_port</b></dt> 
<dd>optional string, containing an integer</dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>other_config</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<p><i>Core Features:</i></p>
<dl> 
<dt><b>target</b>: string (must be unique within table)</dt> 
<dd>Connection methods for clients.</dd> 
 
<dd>The following connection methods are currently supported:</dd>
</dl> <dl> 
<dt><b>ssl:</b><i>host</i><b></b>[<b>:</b><i>port</i><b></b>]</dt> 
<dd>The specified SSL/TLS <i>port</i> on the given <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address. A valid SSL configuration must be provided when this form is used, this configuration can be specified via command-line options or the <b>SSL</b> table.</dd>
<dd>If <i>port</i> is not specified, it defaults to 6640.</dd> 
 
<dd>SSL/TLS support is an optional feature that is not always built as part of OVN or Open vSwitch.</dd></dl>
<dl> 
<dt><b>tcp:</b><i>host</i><b></b>[<b>:</b><i>port</i><b></b>]</dt> 
<dd>The specified TCP <i>port</i> on the given <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address (IPv4 or IPv6). If <i>host</i> is an IPv6 address, wrap it in square brackets, e.g. <b>tcp:[::1]:6640</b>.</dd>
<dd>If <i>port</i> is not specified, it defaults to 6640.</dd></dl>
<dl> 
<dt><b>pssl:</b>[<i>port</i>][<b>:</b><i>host</i><b></b>]</dt> 
<dd>Listens for SSL/TLS connections on the specified TCP <i>port</i>. Specify 0 for <i>port</i> to have the kernel automatically choose an available port. If <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address, is specified, then connections are restricted to the resolved or specified local IP address (either IPv4 or IPv6 address). If <i>host</i> is an IPv6 address, wrap in square brackets, e.g. <b>pssl:6640:[::1]</b>. If <i>host</i> is not specified then it listens only on IPv4 (but not IPv6) addresses. A valid SSL/TLS configuration must be provided when this form is used, this can be specified either via command-line options or the <b>SSL</b> table.</dd>
<dd>If <i>port</i> is not specified, it defaults to 6640.</dd> 
 
<dd>SSL/TLS support is an optional feature that is not always built as part of OVN or Open vSwitch.</dd></dl>
<dl> 
<dt><b>ptcp:</b>[<i>port</i>][<b>:</b><i>host</i><b></b>]</dt> 
<dd>Listens for connections on the specified TCP <i>port</i>. Specify 0 for <i>port</i> to have the kernel automatically choose an available port. If <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address, is specified, then connections are restricted to the resolved or specified local IP address (either IPv4 or IPv6 address). If <i>host</i> is an IPv6 address, wrap it in square brackets, e.g. <b>ptcp:6640:[::1]</b>. If <i>host</i> is not specified then it listens only on IPv4 addresses.</dd>
<dd>If <i>port</i> is not specified, it defaults to 6640.</dd></dl> <dl> 
 
<dd>When multiple clients are configured, the <b>target</b> values must be unique. Duplicate <b>target</b> values yield unspecified results.</dd> 
<dt><b>read_only</b>: boolean</dt> 
<dd><b>true</b> to restrict these connections to read-only transactions, <b>false</b> to allow them to modify the database.</dd> 
<dt><b>role</b>: string</dt> 
<dd>String containing role name for this connection entry.</dd>
</dl>

<p><i>Client Failure Detection and Handling:</i></p>
<dl> 
<dt><b>max_backoff</b>: optional integer, at least 1,000</dt> 
<dd>Maximum number of milliseconds to wait between connection attempts. Default is implementation-specific.</dd> 
<dt><b>inactivity_probe</b>: optional integer</dt> 
<dd>Maximum number of milliseconds of idle time on connection to the client before sending an inactivity probe message. If Open vSwitch does not communicate with the client for the specified number of seconds, it will send a probe. If a response is not received for the same additional amount of time, Open vSwitch assumes the connection has been broken and attempts to reconnect. Default is implementation-specific. A value of 0 disables inactivity probes.</dd>
</dl>

<p><i>Status:</i></p>
<p>Key-value pair of <b>is_connected</b> is always updated. Other key-value pairs in the status columns may be updated depends on the <b>target</b> type.</p>
<p>When <b>target</b> specifies a connection method that listens for inbound connections (e.g. <b>ptcp:</b> or <b>punix:</b>), both <b>n_connections</b> and <b>is_connected</b> may also be updated while the remaining key-value pairs are omitted.</p>
<p>On the other hand, when <b>target</b> specifies an outbound connection, all key-value pairs may be updated, except the above-mentioned two key-value pairs associated with inbound connection targets. They are omitted.</p>
<dl> 
<dt><b>is_connected</b>: boolean</dt> 
<dd><b>true</b> if currently connected to this client, <b>false</b> otherwise.</dd> 
<dt><b>status : last_error</b>: optional string</dt> 
<dd>A human-readable description of the last error on the connection to the manager; i.e. <b>strerror(errno)</b>. This key will exist only if an error has occurred.</dd> 
<dt><b>status : state</b>: optional string, one of <b>ACTIVE</b>, <b>BACKOFF</b>, <b>CONNECTING</b>, <b>IDLE</b>, or <b>VOID</b></dt> 
<dd>The state of the connection to the manager:</dd>
</dl> <dl> 
<dt><b>VOID</b></dt> 
<dd>Connection is disabled.</dd> 
<dt><b>BACKOFF</b></dt> 
<dd>Attempting to reconnect at an increasing period.</dd> 
<dt><b>CONNECTING</b></dt> 
<dd>Attempting to connect.</dd> 
<dt><b>ACTIVE</b></dt> 
<dd>Connected, remote host responsive.</dd> 
<dt><b>IDLE</b></dt> 
<dd>Connection is idle. Waiting for response to keep-alive.</dd>
</dl> <dl> 
 
<dd>These values may change in the future. They are provided only for human consumption.</dd> 
<dt><b>status : sec_since_connect</b>: optional string, containing an integer, at least 0</dt> 
<dd>The amount of time since this client last successfully connected to the database (in seconds). Value is empty if client has never successfully been connected.</dd> 
<dt><b>status : sec_since_disconnect</b>: optional string, containing an integer, at least 0</dt> 
<dd>The amount of time since this client last disconnected from the database (in seconds). Value is empty if client has never disconnected.</dd> 
<dt><b>status : locks_held</b>: optional string</dt> 
<dd>Space-separated list of the names of OVSDB locks that the connection holds. Omitted if the connection does not hold any locks.</dd> 
<dt><b>status : locks_waiting</b>: optional string</dt> 
<dd>Space-separated list of the names of OVSDB locks that the connection is currently waiting to acquire. Omitted if the connection is not waiting for any locks.</dd> 
<dt><b>status : locks_lost</b>: optional string</dt> 
<dd>Space-separated list of the names of OVSDB locks that the connection has had stolen by another OVSDB client. Omitted if no locks have been stolen from this connection.</dd> 
<dt><b>status : n_connections</b>: optional string, containing an integer, at least 2</dt> 
<dd>When <b>target</b> specifies a connection method that listens for inbound connections (e.g. <b>ptcp:</b> or <b>pssl:</b>) and more than one connection is actually active, the value is the number of active connections. Otherwise, this key-value pair is omitted.</dd> 
<dt><b>status : bound_port</b>: optional string, containing an integer</dt> 
<dd>When <b>target</b> is <b>ptcp:</b> or <b>pssl:</b>, this is the TCP port on which the OVSDB server is listening. (This is particularly useful when <b>target</b> specifies a port of 0, allowing the kernel to choose any available port.)</dd>
</dl>

<p><i>Common Columns:</i></p>
<p>The overall purpose of these columns is described under <b>Common</b> <b>Columns</b> at the beginning of this document.</p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
 
<dt><b>other_config</b>: map of string-string pairs</dt> 

</dl> <h2>SSL TABLE</h2>
<p>SSL/TLS configuration for ovn-sb database access.</p> <h3>Summary:</h3>
<dl> 
<dt><b>private_key</b></dt> 
<dd>string</dd> 
<dt><b>certificate</b></dt> 
<dd>string</dd> 
<dt><b>ca_cert</b></dt> 
<dd>string</dd> 
<dt><b>bootstrap_ca_cert</b></dt> 
<dd>boolean</dd> 
<dt><b>ssl_protocols</b></dt> 
<dd>string</dd> 
<dt><b>ssl_ciphers</b></dt> 
<dd>string</dd> 
<dt><b>ssl_ciphersuites</b></dt> 
<dd>string</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>private_key</b>: string</dt> 
<dd>Name of a PEM file containing the private key used as the switch’s identity for SSL/TLS connections to the controller.</dd> 
<dt><b>certificate</b>: string</dt> 
<dd>Name of a PEM file containing a certificate, signed by the certificate authority (CA) used by the controller and manager, that certifies the switch’s private key, identifying a trustworthy switch.</dd> 
<dt><b>ca_cert</b>: string</dt> 
<dd>Name of a PEM file containing the CA certificate used to verify that the switch is connected to a trustworthy controller.</dd> 
<dt><b>bootstrap_ca_cert</b>: boolean</dt> 
<dd>If set to <b>true</b>, then Open vSwitch will attempt to obtain the CA certificate from the controller on its first SSL/TLS connection and save it to the named PEM file. If it is successful, it will immediately drop the connection and reconnect, and from then on all SSL/TLS connections must be authenticated by a certificate signed by the CA certificate thus obtained. <b>This option exposes the</b> <b>SSL/TLS connection to a man-in-the-middle attack obtaining the initial</b> <b>CA certificate.</b> It may still be useful for bootstrapping.</dd> 
<dt><b>ssl_protocols</b>: string</dt> 
<dd>Range or a comma- or space-delimited list of the SSL/TLS protocols to enable for SSL/TLS connections.</dd> 
 
<dd>Supported protocols include <b>TLSv1.2</b> and <b>TLSv1.3</b>. Ranges can be provided in a form of two protocol names separated with a dash (<b>TLSv1.2-TLSv1.3</b>), or as a single protocol name with a plus sign (<b>TLSv1.2+</b>). The value can be a list of protocols or exactly one range. The range is a preferred way of specifying protocols and the configuration always behaves as if the range between the minimum and the maximum specified version is provided, i.e., if the value is set to <b>TLSv1.X,TLSv1.(X+2)</b>, the <b>TLSv1.(X+1)</b> will also be enabled as if it was a range. Regardless of order, the highest protocol supported by both sides will be chosen when making the connection.</dd> 
 
<dd>The default when this option is omitted is <b>TLSv1.2+</b>.</dd> 
<dt><b>ssl_ciphers</b>: string</dt> 
<dd>List of ciphers (in OpenSSL cipher string format) to be supported for SSL/TLS connections with TLSv1.2. The default when this option is omitted is <b>DEFAULT:@SECLEVEL=2</b>.</dd> 
<dt><b>ssl_ciphersuites</b>: string</dt> 
<dd>List of ciphersuites (in OpenSSL ciphersuites string format) to be supported for SSL/TLS connections with TLSv1.3 and later. Default value from OpenSSL will be used when this option is omitted.</dd>
</dl>

<p><i>Common Columns:</i></p>
<p>The overall purpose of these columns is described under <b>Common</b> <b>Columns</b> at the beginning of this document.</p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 

</dl> <h2>DNS TABLE</h2>
<p>Each row in this table stores the DNS records. The OVN action <b>dns_lookup</b> uses this table for DNS resolution.</p> <h3>Summary:</h3>
<dl> 
<dt><b>records</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>datapaths</b></dt> 
<dd>set of 1 or more <b>Datapath_Binding</b>s</dd> 
<dt><b>options : ovn-owned</b></dt> 
<dd>optional string</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>records</b>: map of string-string pairs</dt> 
<dd>Key-value pair of DNS records with <b>DNS query name</b> as the key and a string of IP address(es) separated by comma or space as the value. ovn-northd stores the DNS query name in all lowercase in order to facilitate case-insensitive lookups.</dd> 
 
<dd><b>Example: </b> &quot;vm1.ovn.org&quot; = &quot;10.0.0.4 aef0::4&quot;</dd> 
<dt><b>datapaths</b>: set of 1 or more <b>Datapath_Binding</b>s</dt> 
<dd>The DNS records defined in the column <b>records</b> will be applied only to the DNS queries originating from the datapaths defined in this column.</dd> 
<dt><b>options : ovn-owned</b>: optional string</dt> 
<dd>This column indicates that all the <b>Domains</b> in this table are owned by OVN, and all <b>DNS queries</b> for those domains will be answered locally by either an IP address or <b>DNS rejection</b>.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>RBAC_Role TABLE</h2>
<p>Role table for role-based access controls.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string</dd> 
<dt><b>permissions</b></dt> 
<dd>map of string-weak reference to <b>RBAC_Permission</b> pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string</dt> 
<dd>The role name, corresponding to the <b>role</b> column in the <b>Connection</b> table.</dd> 
<dt><b>permissions</b>: map of string-weak reference to <b>RBAC_Permission</b> pairs</dt> 
<dd>A mapping of table names to rows in the <b>RBAC_Permission</b> table.</dd>
</dl> <h2>RBAC_Permission TABLE</h2>
<p>Permissions table for role-based access controls.</p> <h3>Summary:</h3>
<dl> 
<dt><b>table</b></dt> 
<dd>string</dd> 
<dt><b>authorization</b></dt> 
<dd>set of strings</dd> 
<dt><b>insert_delete</b></dt> 
<dd>boolean</dd> 
<dt><b>update</b></dt> 
<dd>set of strings</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>table</b>: string</dt> 
<dd>Name of table to which this row applies.</dd> 
<dt><b>authorization</b>: set of strings</dt> 
<dd>Set of strings identifying columns and column:key pairs to be compared with client ID. At least one match is required in order to be authorized. A zero-length string is treated as a special value indicating all clients should be considered authorized.</dd> 
<dt><b>insert_delete</b>: boolean</dt> 
<dd>When &quot;true&quot;, row insertions and authorized row deletions are permitted.</dd> 
<dt><b>update</b>: set of strings</dt> 
<dd>Set of strings identifying columns and column:key pairs that authorized clients are allowed to modify.</dd>
</dl> <h2>Gateway_Chassis TABLE</h2>
<p>Association of <b>Port_Binding</b> rows of <b>type</b> <b>chassisredirect</b> to a <b>Chassis</b>. The traffic going out through a specific <b>chassisredirect</b> port will be redirected to a chassis, or a set of them in high availability configurations.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>chassis</b></dt> 
<dd>optional weak reference to <b>Chassis</b></dd> 
<dt><b>priority</b></dt> 
<dd>integer, in range 0 to 32,767</dd> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>Name of the <b>Gateway_Chassis</b>.</dd> 
 
<dd>A suggested, but not required naming convention is <b>${port_name}_${chassis_name}</b>.</dd> 
<dt><b>chassis</b>: optional weak reference to <b>Chassis</b></dt> 
<dd>The <b>Chassis</b> to which we send the traffic.</dd> 
<dt><b>priority</b>: integer, in range 0 to 32,767</dt> 
<dd>This is the priority the specific <b>Chassis</b> among all Gateway_Chassis belonging to the same <b>Port_Binding</b>.</dd> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>Reserved for future use.</dd>
</dl>

<p><i>Common Columns:</i></p>
<p>The overall purpose of these columns is described under <b>Common</b> <b>Columns</b> at the beginning of this document.</p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 

</dl> <h2>HA_Chassis TABLE</h2> <h3>Summary:</h3>
<dl> 
<dt><b>chassis</b></dt> 
<dd>optional weak reference to <b>Chassis</b></dd> 
<dt><b>priority</b></dt> 
<dd>integer, in range 0 to 32,767</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>chassis</b>: optional weak reference to <b>Chassis</b></dt> 
<dd>The <b>Chassis</b> which provides the HA functionality.</dd> 
<dt><b>priority</b>: integer, in range 0 to 32,767</dt> 
<dd>Priority of the HA chassis. Chassis with highest priority will be the active chassis in the HA chassis group.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>HA_Chassis_Group TABLE</h2>
<p>Table representing a group of chassis which can provide High availability services. Each chassis in the group is represented by the table <b>HA_Chassis</b>. The HA chassis with highest priority will be the active chassis of this group. If the active chassis failover is detected, the HA chassis with the next higher priority takes over the responsibility of providing the HA. If <b>ha_chassis_group</b> column of the table <b>Port_Binding</b> references this table, then this HA chassis group provides the gateway functionality and redirects the gateway traffic to the active chassis of this group.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>ha_chassis</b></dt> 
<dd>set of <b>HA_Chassis</b>es</dd> 
<dt><b>ref_chassis</b></dt> 
<dd>set of weak reference to <b>Chassis</b></dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>Name of the <b>HA_Chassis_Group</b>. Name should be unique.</dd> 
<dt><b>ha_chassis</b>: set of <b>HA_Chassis</b>es</dt> 
<dd>A list of <b>HA_Chassis</b> which belongs to this group.</dd> 
<dt><b>ref_chassis</b>: set of weak reference to <b>Chassis</b></dt> 
<dd>The set of <b>Chassis</b> that reference this HA chassis group. To determine the correct <b>Chassis</b>, find the <b>chassisredirect</b> type <b>Port_Binding</b> that references this <b>HA_Chassis_Group</b>. This <b>Port_Binding</b> is derived from some particular logical router. Starting from that LR, find the set of all logical switches and routers connected to it, directly or indirectly, across router ports that link one LRP to another or to a LSP. For each LSP in these logical switches, find the corresponding <b>Port_Binding</b> and add its bound <b>Chassis</b> (if any) to <b>ref_chassis</b>.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Controller_Event TABLE</h2>
<p>Database table used by <b>ovn-controller</b> to report CMS related events. Please note there is no guarantee a given event is written exactly once in the db. It is CMS responsibility to squash duplicated lines or to filter out duplicated events</p> <h3>Summary:</h3>
<dl> 
<dt><b>event_type</b></dt> 
<dd>string, must be <b>empty_lb_backends</b></dd> 
<dt><b>event_info</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>chassis</b></dt> 
<dd>optional weak reference to <b>Chassis</b></dd> 
<dt><b>seq_num</b></dt> 
<dd>integer</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>event_type</b>: string, must be <b>empty_lb_backends</b></dt> 
<dd>Event type occurred</dd> 
<dt><b>event_info</b>: map of string-string pairs</dt> 
<dd>Key-value pairs used to specify event info to the CMS. Possible values are:</dd>
</dl> <ul> <li><b>vip</b>: VIP reported for the <b>empty_lb_backends</b> event</li> <li><b>protocol</b>: Transport protocol reported for the <b>empty_lb_backends</b> event</li> <li><b>load_balancer</b>: UUID of the load balancer reported for the <b>empty_lb_backends</b> event</li>
</ul> <dl> 
<dt><b>chassis</b>: optional weak reference to <b>Chassis</b></dt> 
<dd>This column is a <b>Chassis</b> record to identify the chassis that has managed a given event.</dd> 
<dt><b>seq_num</b>: integer</dt> 
<dd>Event sequence number. Global counter for controller generated events. It can be used by the CMS to detect possible duplication of the same event.</dd>
</dl> <h2>IP_Multicast TABLE</h2>
<p>IP Multicast configuration options. For now only applicable to IGMP.</p> <h3>Summary:</h3>
<dl> 
<dt><b>datapath</b></dt> 
<dd>weak reference to <b>Datapath_Binding</b> (must be unique within table)</dd> 
<dt><b>enabled</b></dt> 
<dd>optional boolean</dd> 
<dt><b>querier</b></dt> 
<dd>optional boolean</dd> 
<dt><b>table_size</b></dt> 
<dd>optional integer</dd> 
<dt><b>idle_timeout</b></dt> 
<dd>optional integer</dd> 
<dt><b>query_interval</b></dt> 
<dd>optional integer</dd> 
<dt><b>seq_no</b></dt> 
<dd>integer</dd> 
<dt><i>Querier configuration options:</i></dt> 

</dl>
<dl> 
<dt><b>eth_src</b></dt> 
<dd>string</dd> 
<dt><b>ip4_src</b></dt> 
<dd>string</dd> 
<dt><b>ip6_src</b></dt> 
<dd>string</dd> 
<dt><b>query_max_resp</b></dt> 
<dd>optional integer</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>datapath</b>: weak reference to <b>Datapath_Binding</b> (must be unique within table)</dt> 
<dd><b>Datapath_Binding</b> entry for which these configuration options are defined.</dd> 
<dt><b>enabled</b>: optional boolean</dt> 
<dd>Enables/disables multicast snooping. Default: disabled.</dd> 
<dt><b>querier</b>: optional boolean</dt> 
<dd>Enables/disables multicast querying. If <b>enabled</b> then multicast querying is enabled by default.</dd> 
<dt><b>table_size</b>: optional integer</dt> 
<dd>Limits the number of multicast groups that can be learned. Default: 2048 groups per datapath.</dd> 
<dt><b>idle_timeout</b>: optional integer</dt> 
<dd>Configures the idle timeout (in seconds) for IP multicast groups if multicast snooping is enabled. Default: 300 seconds.</dd> 
<dt><b>query_interval</b>: optional integer</dt> 
<dd>Configures the interval (in seconds) for sending multicast queries if snooping and querier are enabled. Default: <b>idle_timeout</b>/2 seconds.</dd> 
<dt><b>seq_no</b>: integer</dt> 
<dd><b>ovn-controller</b> reads this value and flushes all learned multicast groups when it detects that <b>seq_no</b> was changed.</dd>
</dl>

<p><i>Querier configuration options:</i></p>
<p>The <b>ovn-controller</b> process that runs on OVN hypervisor nodes uses the following columns to determine field values in IGMP/MLD queries that it originates:</p>
<dl> 
<dt><b>eth_src</b>: string</dt> 
<dd>Source Ethernet address.</dd> 
<dt><b>ip4_src</b>: string</dt> 
<dd>Source IPv4 address.</dd> 
<dt><b>ip6_src</b>: string</dt> 
<dd>Source IPv6 address.</dd> 
<dt><b>query_max_resp</b>: optional integer</dt> 
<dd>Value (in seconds) to be used as &quot;max-response&quot; field in multicast queries. Default: 1 second.</dd>
</dl> <h2>IGMP_Group TABLE</h2>
<p>Contains learned IGMP groups indexed by address/datapath/chassis.</p> <h3>Summary:</h3>
<dl> 
<dt><b>address</b></dt> 
<dd>string</dd> 
<dt><b>protocol</b></dt> 
<dd>string</dd> 
<dt><b>datapath</b></dt> 
<dd>optional weak reference to <b>Datapath_Binding</b></dd> 
<dt><b>chassis</b></dt> 
<dd>optional weak reference to <b>Chassis</b></dd> 
<dt><b>ports</b></dt> 
<dd>set of weak reference to <b>Port_Binding</b>s</dd> 
<dt><b>chassis_name</b></dt> 
<dd>string</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>address</b>: string</dt> 
<dd>Destination IPv4 address for the IGMP group.</dd> 
<dt><b>protocol</b>: string</dt> 
<dd>Group protocol version either IGMPv1,v2,v3 or MLDv1,v2.</dd> 
<dt><b>datapath</b>: optional weak reference to <b>Datapath_Binding</b></dt> 
<dd>Datapath to which this IGMP group belongs.</dd> 
<dt><b>chassis</b>: optional weak reference to <b>Chassis</b></dt> 
<dd>Chassis to which this IGMP group belongs.</dd> 
<dt><b>ports</b>: set of weak reference to <b>Port_Binding</b>s</dt> 
<dd>The destination port bindings for this IGMP group.</dd> 
<dt><b>chassis_name</b>: string</dt> 
<dd>The chassis that inserted this record. This column is used for RBAC purposes only.</dd>
</dl> <h2>Service_Monitor TABLE</h2>
<p>Each row in this table configures monitoring a service for its liveness. The service can be an IPv4 TCP or UDP service. <b>ovn-controller</b> periodically sends out service monitor packets and updates the status of the service. If the service monitor is not local, then ovn-ic creates a record about it in the SBDB database, after which another OVN deployment creates a record about the Service Monitor in its SBDB and the status is propagated back to the initial record in the original availability zone.</p>
<p><b>ovn-northd</b> uses this feature to implement the load balancer health check feature offered to the CMS through the northbound database.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Configuration:</i></dt> 

</dl>
<dl> 
<dt><b>type</b></dt> 
<dd>optional string, one of <b>load-balancer</b>, <b>logical-switch-port</b>, or <b>network-function</b></dd> 
<dt><b>ip</b></dt> 
<dd>string</dd> 
<dt><b>mac</b></dt> 
<dd>string</dd> 
<dt><b>protocol</b></dt> 
<dd>optional string, one of <b>icmp</b>, <b>tcp</b>, or <b>udp</b></dd> 
<dt><b>port</b></dt> 
<dd>integer, in range 0 to 65,535</dd> 
<dt><b>logical_input_port</b></dt> 
<dd>string</dd> 
<dt><b>logical_port</b></dt> 
<dd>string</dd> 
<dt><b>src_mac</b></dt> 
<dd>string</dd> 
<dt><b>src_ip</b></dt> 
<dd>string</dd> 
<dt><b>chassis_name</b></dt> 
<dd>string</dd> 
<dt><b>remote</b></dt> 
<dd>boolean</dd> 
<dt><b>ic_learned</b></dt> 
<dd>boolean</dd> 
<dt><b>options : interval</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>options : timeout</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>options : success_count</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>options : failure_count</b></dt> 
<dd>optional string, containing an integer</dd>
</dl><dl> 
<dt><i>Status Reporting:</i></dt> 

</dl>
<dl> 
<dt><b>status</b></dt> 
<dd>optional string, one of <b>error</b>, <b>offline</b>, or <b>online</b></dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<p><i>Configuration:</i></p>
<p><b>ovn-northd</b> sets these columns and values to configure the service monitor.</p>
<dl> 
<dt><b>type</b>: optional string, one of <b>load-balancer</b>, <b>logical-switch-port</b>, or <b>network-function</b></dt> 
<dd>The type of the service. Supported values are &quot;load-balancer&quot;, &quot;network-function&quot;, and &quot;logical-switch-port&quot;.</dd> 
<dt><b>ip</b>: string</dt> 
<dd>Destination IP used in monitor packets. For load-balancer service this is the IP of the service to be monitored. For network-function service this IP is used to send probe packets through the associated Network Function port pair.</dd> 
<dt><b>mac</b>: string</dt> 
<dd>Destination MAC address used in monitor packets. This is applicable only for network-function services.</dd> 
<dt><b>protocol</b>: optional string, one of <b>icmp</b>, <b>tcp</b>, or <b>udp</b></dt> 
<dd>The protocol of the service. For <b>type</b> load-balancer, supported protocols are tcp and udp. For <b>type</b> &quot;network-function&quot;, supported protocol is icmp, and the health probe is done by injecting an icmp echo request packet into the <b>inport</b> of the Network_Function and then montoring the same packet coming out of the <b>outport</b>. For <b>type</b> &quot;logical-switch-port&quot;, supported protocols are <b>tcp</b>, <b>udp</b> and <b>icmp</b>.</dd> 
<dt><b>port</b>: integer, in range 0 to 65,535</dt> 
<dd>The TCP or UDP port of the service.</dd> 
<dt><b>logical_input_port</b>: string</dt> 
<dd>This is applicable only for network-function type. The VIF of the logical port on which monitor packets have to be sent. The <b>ovn-controller</b> that binds this <b>logical_port</b> monitors the service by sending periodic monitor packets.</dd> 
<dt><b>logical_port</b>: string</dt> 
<dd>The VIF of the logical port on which the service is running. The <b>ovn-controller</b> that binds this <b>logical_port</b> monitors the service by sending periodic monitor packets. For load-balancer this is the port to which monitor packets are sent and from which response packets are received. For network-function this is the port from which the forwarded monitor packets are received.</dd> 
<dt><b>src_mac</b>: string</dt> 
<dd>Source Ethernet address to use in the service monitor packet.</dd> 
<dt><b>src_ip</b>: string</dt> 
<dd>Source IPv4 or IPv6 address to use in the service monitor packet.</dd> 
<dt><b>chassis_name</b>: string</dt> 
<dd>The name of the chassis where the logical port is bound.</dd> 
<dt><b>remote</b>: boolean</dt> 
<dd>Set to true if backend locates on remote ovn deployment.</dd> 
<dt><b>ic_learned</b>: boolean</dt> 
<dd>Set to true if the service monitor was propagated from another OVN deployment via ovn-ic management.</dd> 
<dt><b>options : interval</b>: optional string, containing an integer</dt> 
<dd>The interval, in seconds, between service monitor checks.</dd> 
<dt><b>options : timeout</b>: optional string, containing an integer</dt> 
<dd>The time, in seconds, after which the service monitor check times out.</dd> 
<dt><b>options : success_count</b>: optional string, containing an integer</dt> 
<dd>The number of successful checks after which the service is considered <b>online</b>.</dd> 
<dt><b>options : failure_count</b>: optional string, containing an integer</dt> 
<dd>The number of failure checks after which the service is considered <b>offline</b>.</dd>
</dl>

<p><i>Status Reporting:</i></p>
<p>The <b>ovn-controller</b> on the chassis that hosts the <b>logical_port</b> updates this column to report the service’s status.</p>
<dl> 
<dt><b>status</b>: optional string, one of <b>error</b>, <b>offline</b>, or <b>online</b></dt> 
<dd>For TCP service, <b>ovn-controller</b> sends a SYN to the service and expects an ACK response to consider the service to be <b>online</b>.</dd> 
 
<dd>For UDP service, <b>ovn-controller</b> sends a UDP packet to the service and doesn’t expect any reply. If it receives an ICMP reply, then it considers the service to be <b>offline</b>.</dd> 
 
<dd>For ICMP service, <b>ovn-controller</b> sends an ICMP Echo Request and expects an ICMP Echo Reply to consider service to be <b>online</b>. If no reply is received or if an ICMP error message is received, the service is considered <b>offline</b>.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Load_Balancer TABLE</h2>
<p>Each row represents a load balancer.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string</dd> 
<dt><b>vips</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>protocol</b></dt> 
<dd>optional string, one of <b>sctp</b>, <b>tcp</b>, or <b>udp</b></dd> 
<dt><b>datapaths</b></dt> 
<dd>set of <b>Datapath_Binding</b>s</dd> 
<dt><b>datapath_group</b></dt> 
<dd>optional <b>Logical_DP_Group</b></dd> 
<dt><b>ls_datapath_group</b></dt> 
<dd>optional <b>Logical_DP_Group</b></dd> 
<dt><b>lr_datapath_group</b></dt> 
<dd>optional <b>Logical_DP_Group</b></dd> 
<dt><i>Load_Balancer options:</i></dt> 

</dl>
<dl> 
<dt><b>options : hairpin_snat_ip</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string</dt> 
<dd>A name for the load balancer. This name has no special meaning or purpose other than to provide convenience for human interaction with the ovn-nb database.</dd> 
<dt><b>vips</b>: map of string-string pairs</dt> 
<dd>A map of virtual IP addresses (and an optional port number with <b>:</b> as a separator) associated with this load balancer and their corresponding endpoint IP addresses (and optional port numbers with <b>:</b> as separators) separated by commas.</dd> 
<dt><b>protocol</b>: optional string, one of <b>sctp</b>, <b>tcp</b>, or <b>udp</b></dt> 
<dd>Valid protocols are <b>tcp</b>, <b>udp</b>, or <b>sctp</b>. This column is useful when a port number is provided as part of the <b>vips</b> column. If this column is empty and a port number is provided as part of <b>vips</b> column, OVN assumes the protocol to be <b>tcp</b>.</dd> 
<dt><b>datapaths</b>: set of <b>Datapath_Binding</b>s</dt> 
<dd>Datapaths to which this load balancer applies to.</dd> 
<dt><b>datapath_group</b>: optional <b>Logical_DP_Group</b></dt> 
<dd>Deprecated. The group of datapaths to which this load balancer applies to. This means that the same load balancer applies to all datapaths in a group.</dd> 
<dt><b>ls_datapath_group</b>: optional <b>Logical_DP_Group</b></dt> 
<dd>The group of datapaths to which this load balancer applies to. This means that the same load balancer applies to all datapaths in a group.</dd> 
<dt><b>lr_datapath_group</b>: optional <b>Logical_DP_Group</b></dt> 
<dd>The group of logical router datapaths to which this load balancer applies to. This means that the same load balancer applies to all datapaths in a group.</dd>
</dl>

<p><i>Load_Balancer options:</i></p>
<dl> 
<dt><b>options : hairpin_snat_ip</b>: optional string</dt> 
<dd>IP to be used as source IP for packets that have been hair-pinned after load balancing. This value is automatically populated by <b>ovn-northd</b>.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>BFD TABLE</h2>
<p>Contains BFD parameter for ovn-controller bfd configuration.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Configuration:</i></dt> 

</dl>
<dl> 
<dt><b>src_port</b></dt> 
<dd>integer, in range 49,152 to 65,535</dd> 
<dt><b>disc</b></dt> 
<dd>integer</dd> 
<dt><b>logical_port</b></dt> 
<dd>string</dd> 
<dt><b>dst_ip</b></dt> 
<dd>string</dd> 
<dt><b>min_tx</b></dt> 
<dd>integer</dd> 
<dt><b>min_rx</b></dt> 
<dd>integer</dd> 
<dt><b>detect_mult</b></dt> 
<dd>integer</dd> 
<dt><b>chassis_name</b></dt> 
<dd>string</dd> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl><dl> 
<dt><i>Status Reporting:</i></dt> 

</dl>
<dl> 
<dt><b>status</b></dt> 
<dd>string, one of <b>admin_down</b>, <b>down</b>, <b>init</b>, or <b>up</b></dd>
</dl> <h3>Details:</h3>
<p><i>Configuration:</i></p>
<dl> 
<dt><b>src_port</b>: integer, in range 49,152 to 65,535</dt> 
<dd>udp source port used in bfd control packets. The source port MUST be in the range 49152 through 65535 (RFC5881 section 4).</dd> 
<dt><b>disc</b>: integer</dt> 
<dd>A unique, nonzero discriminator value generated by the transmitting system, used to demultiplex multiple BFD sessions between the same pair of systems.</dd> 
<dt><b>logical_port</b>: string</dt> 
<dd>OVN logical port when BFD engine is running.</dd> 
<dt><b>dst_ip</b>: string</dt> 
<dd>BFD peer IP address.</dd> 
<dt><b>min_tx</b>: integer</dt> 
<dd>This is the minimum interval, in milliseconds, that the local system would like to use when transmitting BFD Control packets, less any jitter applied. The value zero is reserved.</dd> 
<dt><b>min_rx</b>: integer</dt> 
<dd>This is the minimum interval, in milliseconds, between received BFD Control packets that this system is capable of supporting, less any jitter applied by the sender. If this value is zero, the transmitting system does not want the remote system to send any periodic BFD Control packets.</dd> 
<dt><b>detect_mult</b>: integer</dt> 
<dd>Detection time multiplier. The negotiated transmit interval, multiplied by this value, provides the Detection Time for the receiving system in Asynchronous mode.</dd> 
<dt><b>chassis_name</b>: string</dt> 
<dd>The name of the chassis where the logical port is bound.</dd> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>Reserved for future use.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl>

<p><i>Status Reporting:</i></p>
<dl> 
<dt><b>status</b>: string, one of <b>admin_down</b>, <b>down</b>, <b>init</b>, or <b>up</b></dt> 
<dd>BFD port logical states. Possible values are:</dd>
</dl> <ul> <li><b>admin_down</b></li> <li><b>down</b></li> <li><b>init</b></li> <li><b>up</b></li>
</ul> <h2>FDB TABLE</h2>
<p>This table is primarily used to learn the MACs observed on a VIF (or a localnet port with ’localnet_learn_fdb’ enabled) which belongs to a <b>Logical_Switch_Port</b> record in <b>OVN_Northbound</b> whose port security is disabled and ’unknown’ address set. If port security is disabled on a <b>Logical_Switch_Port</b> record, OVN should allow traffic with any source mac from the VIF. This table will be used to deliver a packet to the VIF, If a packet’s <b>eth.dst</b> is learnt.</p> <h3>Summary:</h3>
<dl> 
<dt><b>mac</b></dt> 
<dd>string</dd> 
<dt><b>dp_key</b></dt> 
<dd>integer, in range 1 to 16,777,215</dd> 
<dt><b>port_key</b></dt> 
<dd>integer, in range 1 to 16,777,215</dd> 
<dt><b>timestamp</b></dt> 
<dd>integer</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>mac</b>: string</dt> 
<dd>The learnt mac address.</dd> 
<dt><b>dp_key</b>: integer, in range 1 to 16,777,215</dt> 
<dd>The key of the datapath on which this FDB was learnt.</dd> 
<dt><b>port_key</b>: integer, in range 1 to 16,777,215</dt> 
<dd>The key of the port binding on which this FDB was learnt.</dd> 
<dt><b>timestamp</b>: integer</dt> 
<dd>The timestamp in msec when the FDB was added or updated. Records that existed before this column will have 0.</dd>
</dl> <h2>Static_MAC_Binding TABLE</h2>
<p>Each record represents a Static_MAC_Binding entry for a logical router.</p> <h3>Summary:</h3>
<dl> 
<dt><b>logical_port</b></dt> 
<dd>string</dd> 
<dt><b>ip</b></dt> 
<dd>string</dd> 
<dt><b>mac</b></dt> 
<dd>string</dd> 
<dt><b>override_dynamic_mac</b></dt> 
<dd>boolean</dd> 
<dt><b>datapath</b></dt> 
<dd><b>Datapath_Binding</b></dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>logical_port</b>: string</dt> 
<dd>The logical router port for the binding.</dd> 
<dt><b>ip</b>: string</dt> 
<dd>The bound IP address.</dd> 
<dt><b>mac</b>: string</dt> 
<dd>The Ethernet address to which the IP is bound.</dd> 
<dt><b>override_dynamic_mac</b>: boolean</dt> 
<dd>Override dynamically learnt MACs.</dd> 
<dt><b>datapath</b>: <b>Datapath_Binding</b></dt> 
<dd>The logical datapath to which the logical router port belongs.</dd>
</dl> <h2>Chassis_Template_Var TABLE</h2>
<p>Each record represents the set of template variable instantiations for a given chassis and is populated by <b>ovn-northd</b> from the contents of the <b>OVN_Northbound.Chassis_Template_Var</b> table.</p> <h3>Summary:</h3>
<dl> 
<dt><b>chassis</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>variables</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>chassis</b>: string (must be unique within table)</dt> 
<dd>The chassis this set of variable values applies to.</dd> 
<dt><b>variables</b>: map of string-string pairs</dt> 
<dd>The set of variable values for a given chassis.</dd>
</dl> <h2>Advertised_Route TABLE</h2>
<p>Each record represents a route that should be exported from ovn to the outside network fabric. It is populated by <b>ovn-northd</b> based on the addresses, routes and NAT Entries of a <b>OVN_Northbound.Logical_Router_Port</b>.</p> <h3>Summary:</h3>
<dl> 
<dt><b>datapath</b></dt> 
<dd><b>Datapath_Binding</b></dd> 
<dt><b>logical_port</b></dt> 
<dd><b>Port_Binding</b></dd> 
<dt><b>ip_prefix</b></dt> 
<dd>string</dd> 
<dt><b>tracked_port</b></dt> 
<dd>optional <b>Port_Binding</b></dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>datapath</b>: <b>Datapath_Binding</b></dt> 
<dd>The datapath belonging to the <b>OVN_Northbound.Logical_Router</b> that this route is valid for.</dd> 
<dt><b>logical_port</b>: <b>Port_Binding</b></dt> 
<dd>This is the <b>Port_Binding</b> that the router will send packets out that are received for the below prefix.</dd> 
<dt><b>ip_prefix</b>: string</dt> 
<dd>IP prefix of this route (e.g. 192.168.100.0/24).</dd> 
<dt><b>tracked_port</b>: optional <b>Port_Binding</b></dt> 
<dd>In combination with a host <b>ip_prefix</b> this tracks the port OVN will forward the packets for this destination to. If set the <b>ip_prefix</b> will always contain a /32 (for ipv4) or /128 (for ipv6) prefix. An announcing chassis can use this information to check if this destination is local and adjust the route priorities based on that.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd> 
 
<dd>The following keys control distributed Load_Balancer routes:</dd>
</dl> <dl> 
<dt><b>source</b></dt> 
<dd><b>ovn-northd</b> sets this to <b>lb</b> on routes derived from Load_Balancer VIPs. It is absent on other routes. The controller applies LB-specific handling when this key and <b>distributed-lb=true</b> are both present.</dd> 
<dt><b>distributed-lb</b></dt> 
<dd>Set to <b>true</b> by <b>ovn-northd</b> when the route belongs to a Load Balancer whose <b>options:distributed</b> option is enabled. The health gate, administrative enable flag and status table apply only to routes carrying this key.</dd> 
<dt><b>health-checks</b></dt> 
<dd>For a health-checked distributed Load_Balancer route, <b>ovn-northd</b> records each relevant backend as <b>protocol,IP,port</b>. When more than one backend is relevant the tuples are separated by semicolons. <b>ovn-controller</b> looks up matching <b>Service_Monitor</b> rows. When a shared route (same VIP IP and backend LSP) has at least one contributor without a health check, the key is absent so the controller does not gate the route.</dd> 
<dt><b>enabled</b></dt> 
<dd>Administrative enable flag for routes carrying <b>distributed-lb=true</b>. A value of <b>false</b> withdraws the route regardless of Service_Monitor health. An absent key is treated as enabled. A privileged administrative writer can use this key to withdraw a route.</dd>
</dl> <h2>Learned_Route TABLE</h2>
<p>Each record represents a route that learned by ovn using some dynamic routing logic outside of ovn. It is populated by <b>ovn-controller</b> with routes it learns locally.</p> <h3>Summary:</h3>
<dl> 
<dt><b>datapath</b></dt> 
<dd><b>Datapath_Binding</b></dd> 
<dt><b>logical_port</b></dt> 
<dd><b>Port_Binding</b></dd> 
<dt><b>ip_prefix</b></dt> 
<dd>string</dd> 
<dt><b>nexthop</b></dt> 
<dd>string</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>datapath</b>: <b>Datapath_Binding</b></dt> 
<dd>The datapath belonging to the <b>OVN_Northbound.Logical_Router</b> that this route is valid for.</dd> 
<dt><b>logical_port</b>: <b>Port_Binding</b></dt> 
<dd>This is the <b>Port_Binding</b> that the route was learned on.</dd> 
<dt><b>ip_prefix</b>: string</dt> 
<dd>IP prefix of this route (e.g. 192.168.100.0/24).</dd> 
<dt><b>nexthop</b>: string</dt> 
<dd>This is the nexthop ip we learned from outside of OVN.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>ECMP_Nexthop TABLE</h2>
<p>Each record in this table represents an active next-hop for ECMP routes created with <b>--ecmp-symmetric-reply</b> option that are committed by <b>ovn-northd</b> to <b>ovs</b> connection tracker. The <b>ECMP_Nexthop</b> table is used by <b>ovn-controller</b> to track active ct entries and to flush stale ones.</p> <h3>Summary:</h3>
<dl> 
<dt><b>nexthop</b></dt> 
<dd>string</dd> 
<dt><b>port</b></dt> 
<dd><b>Port_Binding</b></dd> 
<dt><b>datapath</b></dt> 
<dd><b>Datapath_Binding</b></dd> 
<dt><b>mac</b></dt> 
<dd>string</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>nexthop</b>: string</dt> 
<dd>Nexthop IP address for this ECMP route. Nexthop IP address should be the IP address of a connected router port or the IP address of an external device used as nexthop for the given destination.</dd> 
<dt><b>port</b>: <b>Port_Binding</b></dt> 
<dd>The reference to <b>Port_Binding</b> table for the port used to connect to the configured next-hop.</dd> 
<dt><b>datapath</b>: <b>Datapath_Binding</b></dt> 
<dd>The reference to <b>Datapath_Binding</b> table for the datapath where the port used to connect to the configured next-hop is running.</dd> 
<dt><b>mac</b>: string</dt> 
<dd>Nexthop mac address.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>ACL_ID TABLE</h2>
<p>Each record represents an identifier that <b>ovn-northd</b> needs to synchronize with instances of <b>ovn-controller</b>. The UUID of each record corresponds directly with an <b>ACL</b> record in the northbound database.</p> <h3>Summary:</h3>
<dl> 
<dt><b>id</b></dt> 
<dd>integer, in range 0 to 32,767</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>id</b>: integer, in range 0 to 32,767</dt> 
<dd>An identifier corresponding to a northbound <b>allow-established</b> ACL.</dd>
</dl> <h2>Advertised_MAC_Binding TABLE</h2>
<p>Each record represents an ip/mac binding the <b>OVN_Northbound.Logical_Switch</b> is announcing outside the network fabric if <b>EVPN</b> is enabled on the datapath.</p> <h3>Summary:</h3>
<dl> 
<dt><b>datapath</b></dt> 
<dd><b>Datapath_Binding</b></dd> 
<dt><b>logical_port</b></dt> 
<dd><b>Port_Binding</b></dd> 
<dt><b>ip</b></dt> 
<dd>string</dd> 
<dt><b>mac</b></dt> 
<dd>string</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>datapath</b>: <b>Datapath_Binding</b></dt> 
<dd>The datapath corresponding to the <b>OVN_Northbound.Logical_Switch</b> this ip/mac binding belongs to.</dd> 
<dt><b>logical_port</b>: <b>Port_Binding</b></dt> 
<dd>This is the <b>Port_Binding</b> this ip/mac binding belongs to.</dd> 
<dt><b>ip</b>: string</dt> 
<dd>Announced IP (e.g. 192.168.100.1).</dd> 
<dt><b>mac</b>: string</dt> 
<dd>Announced mac address.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl>

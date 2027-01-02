---
title: "ovn-nb(5)"
name: "ovn-nb"
section: "5"
letter: "o"
url: "/docs/linux/man/5-ovn-nb/"
description: "ovn-nb – OVN_Northbound database schema"
---

<p>ovn-nb – OVN_Northbound database schema</p>
<p>This database is the interface between OVN and the cloud management system (CMS), such as OpenStack, running above it. The CMS produces almost all of the contents of the database. The <b>ovn-northd</b> program monitors the database contents, transforms it, and stores it into the <b>OVN_Southbound</b> database.</p>
<p>We generally speak of ``the’’ CMS, but one can imagine scenarios in which multiple CMSes manage different parts of an OVN deployment.</p> <h3>External IDs</h3>
<p>Each of the tables in this database contains a special column, named <b>external_ids</b>. This column has the same form and purpose each place it appears.</p> <dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>Key-value pairs for use by the CMS. The CMS might use certain pairs, for example, to identify entities in its own configuration that correspond to those in this database.</dd>
</dl> <h2>TABLE SUMMARY</h2>
<p>The following list summarizes the purpose of each of the tables in the <b>OVN_Northbound</b> database. Each table is described in more detail on a later page.</p>
<dl> 
<dt>Table</dt> 
<dd>Purpose</dd>
</dl>
<dl> 
<dt><b>NB_Global</b></dt> 
<dd>Northbound configuration</dd> 
<dt><b>Sample_Collector</b></dt> 
<dd>Sample_Collector</dd> 
<dt><b>Sample</b></dt> 
<dd>Sample</dd> 
<dt><b>Copp</b></dt> 
<dd>Control plane protection</dd> 
<dt><b>Logical_Switch</b></dt> 
<dd>L2 logical switch</dd> 
<dt><b>Logical_Switch_Port</b></dt> 
<dd>L2 logical switch port</dd> 
<dt><b>Logical_Switch_Port_Health_Check</b></dt> 
<dd>logical switch port health check</dd> 
<dt><b>Forwarding_Group</b></dt> 
<dd>forwarding group</dd> 
<dt><b>Address_Set</b></dt> 
<dd>Address Sets</dd> 
<dt><b>Port_Group</b></dt> 
<dd>Port Groups</dd> 
<dt><b>Load_Balancer</b></dt> 
<dd>load balancer</dd> 
<dt><b>Load_Balancer_Group</b></dt> 
<dd>load balancer group</dd> 
<dt><b>Load_Balancer_Health_Check</b></dt> 
<dd>load balancer</dd> 
<dt><b>ACL</b></dt> 
<dd>Access Control List (ACL) rule</dd> 
<dt><b>Logical_Router</b></dt> 
<dd>L3 logical router</dd> 
<dt><b>QoS</b></dt> 
<dd>QoS rule</dd> 
<dt><b>Mirror</b></dt> 
<dd>Mirror Entry</dd> 
<dt><b>Mirror_Rule</b></dt> 
<dd>Mirror rule entry</dd> 
<dt><b>Meter</b></dt> 
<dd>Meter entry</dd> 
<dt><b>Meter_Band</b></dt> 
<dd>Band for meter entries</dd> 
<dt><b>Logical_Router_Port</b></dt> 
<dd>L3 logical router port</dd> 
<dt><b>Logical_Router_Static_Route</b></dt> 
<dd>Logical router static routes</dd> 
<dt><b>Logical_Router_Policy</b></dt> 
<dd>Logical router policies</dd> 
<dt><b>NAT</b></dt> 
<dd>NAT rules</dd> 
<dt><b>DHCP_Options</b></dt> 
<dd>DHCP options</dd> 
<dt><b>DHCP_Relay</b></dt> 
<dd>DHCP Relay</dd> 
<dt><b>Connection</b></dt> 
<dd>OVSDB client connections.</dd> 
<dt><b>DNS</b></dt> 
<dd>Native DNS resolution</dd> 
<dt><b>SSL</b></dt> 
<dd>SSL configuration.</dd> 
<dt><b>Gateway_Chassis</b></dt> 
<dd>Gateway_Chassis configuration.</dd> 
<dt><b>HA_Chassis_Group</b></dt> 
<dd>HA_Chassis_Group configuration.</dd> 
<dt><b>HA_Chassis</b></dt> 
<dd>HA_Chassis configuration.</dd> 
<dt><b>BFD</b></dt> 
<dd>BFD configuration.</dd> 
<dt><b>Static_MAC_Binding</b></dt> 
<dd>Static_MAC_Binding configuration.</dd> 
<dt><b>Chassis_Template_Var</b></dt> 
<dd>Chassis_Template_Var configuration.</dd> 
<dt><b>Sampling_App</b></dt> 
<dd>Sampling_App configuration.</dd> 
<dt><b>Network_Function_Group</b></dt> 
<dd>network function group</dd> 
<dt><b>Network_Function</b></dt> 
<dd>network function</dd> 
<dt><b>Network_Function_Health_Check</b></dt> 
<dd>network function health check</dd>
</dl> <h2>NB_Global TABLE</h2>
<p>Northbound configuration for an OVN system. This table must have exactly one row.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Identity:</i></dt> 

</dl>
<dl> 
<dt><b>name</b></dt> 
<dd>string</dd>
</dl><dl> 
<dt><i>Status:</i></dt> 

</dl>
<dl> 
<dt><b>nb_cfg</b></dt> 
<dd>integer</dd> 
<dt><b>nb_cfg_timestamp</b></dt> 
<dd>integer</dd> 
<dt><b>sb_cfg</b></dt> 
<dd>integer</dd> 
<dt><b>sb_cfg_timestamp</b></dt> 
<dd>integer</dd> 
<dt><b>hv_cfg</b></dt> 
<dd>integer</dd> 
<dt><b>hv_cfg_timestamp</b></dt> 
<dd>integer</dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl><dl> 
<dt><i>Common options:</i></dt> 

</dl>
<dl> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><i>Options for configuring OVS BFD:</i></dt> 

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
</dl>
<dl> 
<dt><b>options : ignore_chassis_features</b></dt> 
<dd>optional string</dd> 
<dt><b>options : mac_prefix</b></dt> 
<dd>optional string</dd> 
<dt><b>options : mac_binding_removal_limit</b></dt> 
<dd>optional string, containing an integer, in range 0 to 4,294,967,295</dd> 
<dt><b>options : fdb_removal_limit</b></dt> 
<dd>optional string, containing an integer, in range 0 to 4,294,967,295</dd> 
<dt><b>options : controller_event</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : northd_probe_interval</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic_probe_interval</b></dt> 
<dd>optional string</dd> 
<dt><b>options : nbctl_probe_interval</b></dt> 
<dd>optional string</dd> 
<dt><b>options : northd_trim_timeout</b></dt> 
<dd>optional string</dd> 
<dt><b>options : use_logical_dp_groups</b></dt> 
<dd>optional string</dd> 
<dt><b>options : use_parallel_build</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ignore_lsp_down</b></dt> 
<dd>optional string</dd> 
<dt><b>options : use_ct_inv_match</b></dt> 
<dd>optional string</dd> 
<dt><b>options : acl_ct_translation</b></dt> 
<dd>optional string</dd> 
<dt><b>options : default_acl_drop</b></dt> 
<dd>optional string</dd> 
<dt><b>options : debug_drop_domain_id</b></dt> 
<dd>optional string</dd> 
<dt><b>options : debug_drop_collector_set</b></dt> 
<dd>optional string</dd> 
<dt><b>options : use_common_zone</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : northd-backoff-interval-ms</b></dt> 
<dd>optional string</dd> 
<dt><b>options : vxlan_mode</b></dt> 
<dd>optional string</dd> 
<dt><b>options : always_tunnel</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : ecmp_nexthop_monitor_enable</b></dt> 
<dd>optional string</dd> 
<dt><b>options : enable_chassis_nb_cfg_update</b></dt> 
<dd>optional string</dd> 
<dt><i>Options for services health check confguration:</i></dt> 

</dl>
<dl> 
<dt><b>options : svc_monitor_mac</b></dt> 
<dd>optional string</dd> 
<dt><b>options : svc_monitor_mac_dst</b></dt> 
<dd>optional string</dd> 
<dt><b>options : svc_monitor_ip</b></dt> 
<dd>optional string</dd> 
<dt><b>options : svc_monitor_ip_dst</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i>Options for configuring interconnection route advertisement:</i></dt> 

</dl>
<dl> 
<dt><b>options : ic-route-adv</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-learn</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-adv-default</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-learn-default</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-adv-lb</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-learn-lb</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-denylist</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i>Options for interconnection address_set advertisement:</i></dt> 

</dl>
<dl> 
<dt><b>options : ic-as-adv</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-as-learn</b></dt> 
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
<dt><b>options : ipsec_*</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Read-only Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : max_tunid</b></dt> 
<dd>optional string</dd>
</dl> <h3>Details:</h3>
<p><i>Identity:</i></p>
<dl> 
<dt><b>name</b>: string</dt> 
<dd>The name of the OVN cluster, which uniquely identifies the OVN cluster throughout all OVN clusters supposed to interconnect with each other.</dd>
</dl>

<p><i>Status:</i></p>
<p>These columns allow a client to track the overall configuration state of the system.</p>
<dl> 
<dt><b>nb_cfg</b>: integer</dt> 
<dd>Sequence number for client to increment. When a client modifies any part of the northbound database configuration and wishes to wait for <b>ovn-northd</b> and possibly all of the hypervisors to finish applying the changes, it may increment this sequence number.</dd> 
<dt><b>nb_cfg_timestamp</b>: integer</dt> 
<dd>The timestamp, in milliseconds since the epoch, when <b>ovn-northd</b> sees the latest <b>nb_cfg</b> and starts processing.</dd> 
 
<dd>To print the timestamp as a human-readable date:</dd> 
 
<dd> <pre><b></b>
<b>          date -d &quot;@$(ovn-nbctl get NB_Global . nb_cfg_timestamp | sed ’s/...$//’)&quot;</b>
<b>        </b></pre> </dd> 
<dt><b>sb_cfg</b>: integer</dt> 
<dd>Sequence number that <b>ovn-northd</b> sets to the value of <b>nb_cfg</b> after it finishes applying the corresponding configuration changes to the <b>OVN_Southbound</b> database.</dd> 
<dt><b>sb_cfg_timestamp</b>: integer</dt> 
<dd>The timestamp, in milliseconds since the epoch, when <b>ovn-northd</b> finishes applying the corresponding configuration changes to the <b>OVN_Southbound</b> database successfully.</dd> 
<dt><b>hv_cfg</b>: integer</dt> 
<dd>Sequence number that <b>ovn-northd</b> sets to the smallest sequence number of all the chassis in the system, as reported in the <b>Chassis_Private</b> table in the southbound database. Thus, <b>hv_cfg</b> equals <b>nb_cfg</b> if all chassis are caught up with the northbound configuration (which may never happen, if any chassis is down). This value can regress, if a chassis was removed from the system and rejoins before catching up.</dd> 
 
<dd>If there are no chassis, then <b>ovn-northd</b> copies <b>nb_cfg</b> to <b>hv_cfg</b>. Thus, in this case, the (nonexistent) hypervisors are always considered to be caught up. This means that hypervisors can be &quot;caught up&quot; even in cases where <b>sb_cfg</b> would show that the southbound database is not. To detect when both the hypervisors and the southbound database are caught up, a client should take the smaller of <b>sb_cfg</b> and <b>hv_cfg</b>.</dd> 
<dt><b>hv_cfg_timestamp</b>: integer</dt> 
<dd>The largest timestamp, in milliseconds since the epoch, of the smallest sequence number of all the chassis in the system, as reported in the <b>Chassis_Private</b> table in the southbound database. In other words, this timestamp reflects the time when the slowest chassis catches up with the northbound configuration, which is useful for end-to-end control plane latency measurement.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl>

<p><i>Common options:</i></p>
<dl> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>This column provides general key/value settings. The supported options are described individually below.</dd>
</dl>

<p><i>Options for configuring OVS BFD:</i></p>
<p>These options apply when <b>ovn-controller</b> configures OVS BFD on tunnels interfaces. Please note these parameters refer to legacy OVS BFD implementation and not to OVN BFD one.</p>
<dl> 
<dt><b>options : bfd-min-rx</b>: optional string</dt> 
<dd>BFD option <b>min-rx</b> value to use when configuring BFD on tunnel interfaces.</dd> 
<dt><b>options : bfd-decay-min-rx</b>: optional string</dt> 
<dd>BFD option <b>decay-min-rx</b> value to use when configuring BFD on tunnel interfaces.</dd> 
<dt><b>options : bfd-min-tx</b>: optional string</dt> 
<dd>BFD option <b>min-tx</b> value to use when configuring BFD on tunnel interfaces.</dd> 
<dt><b>options : bfd-mult</b>: optional string</dt> 
<dd>BFD option <b>mult</b> value to use when configuring BFD on tunnel interfaces.</dd> 
<dt><b>options : ignore_chassis_features</b>: optional string</dt> 
<dd>When set to <b>false</b>, the <b>ovn-northd</b> will evaluate the features supported by each chassis and will only activate features that are universally supported by all chassis. This approach is crucial for maintaining backward compatibility during an upgrade when the <b>ovn-northd</b> is updated prior to the <b>ovn-controller</b>. However, if any chassis is poorly managed and the upgrade is unsuccessful, it will restrict <b>ovn-northd</b> from activating the new features.</dd> 
 
<dd>Alternatively, setting this option to <b>true</b> instructs <b>ovn-northd</b> to bypass the support status of features on each chassis and to directly implement the latest features. This approach safeguards the operation of <b>ovn-northd</b> from being adversely affected by a mismatched configuration of a chassis.</dd> 
 
<dd>The default setting for this option is <b>false</b>.</dd> 
<dt><b>options : mac_prefix</b>: optional string</dt> 
<dd>Configure a given OUI to be used as prefix when L2 address is dynamically assigned, e.g. <b>00:11:22</b></dd> 
<dt><b>options : mac_binding_removal_limit</b>: optional string, containing an integer, in range 0 to 4,294,967,295</dt> 
<dd>MAC binding aging bulk removal limit. This limits how many rows can expire in a single transaction. Default value is 0 which is unlimited. When we hit the limit next batch removal is delayed by 5 s.</dd> 
<dt><b>options : fdb_removal_limit</b>: optional string, containing an integer, in range 0 to 4,294,967,295</dt> 
<dd>FDB aging bulk removal limit. This limits how many rows can expire in a single transaction. Default value is 0 which is unlimited. When we hit the limit next batch removal is delayed by 5 s.</dd> 
<dt><b>options : controller_event</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Value set by the CMS to enable/disable ovn-controller event reporting. Traffic into OVS can raise a ’controller’ event that results in a Controller_Event being written to the <b>Controller_Event</b> table in SBDB. When the CMS has seen the event and taken appropriate action, it can remove the corresponding row in <b>Controller_Event</b> table. The intention is for a CMS to see the events and take some sort of action. Please see the <b>Controller_Event</b> table in SBDB. It is possible to associate a meter to each controller event type in order to not overload the pinctrl thread under heavy load. Each event type relies on a meter with a defined name:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>empty_lb_backends: event-elb</dd>
</dl> <dl> 
<dt><b>options : northd_probe_interval</b>: optional string</dt> 
<dd>The inactivity probe interval of the connection to the OVN Northbound and Southbound databases from <b>ovn-northd</b>, in milliseconds. If the value is zero, it disables the connection keepalive feature.</dd> 
 
<dd>If the value is nonzero, then it will be forced to a value of at least 1000 ms.</dd> 
<dt><b>options : ic_probe_interval</b>: optional string</dt> 
<dd>The inactivity probe interval of the connection to the OVN Northbound and Southbound databases from <b>ovn-ic</b>, in milliseconds. If the value is zero, it disables the connection keepalive feature.</dd> 
 
<dd>If the value is nonzero, then it will be forced to a value of at least 1000 ms.</dd> 
<dt><b>options : nbctl_probe_interval</b>: optional string</dt> 
<dd>The inactivity probe interval of the connection to the OVN Northbound database from <b>ovn-nbctl</b> utility, in milliseconds. If the value is zero, it disables the connection keepalive feature.</dd> 
 
<dd>If the value is nonzero, then it will be forced to a value of at least 1000 ms.</dd> 
 
<dd>If the value is less than zero, then the default inactivity probe interval for <b>ovn-nbctl</b> would be left intact (120000 ms).</dd> 
<dt><b>options : northd_trim_timeout</b>: optional string</dt> 
<dd>When used, this configuration value specifies the time, in milliseconds, since the last <b>ovn-northd</b> active operation after which memory trimming is performed. By default this is set to 30000 (30 seconds).</dd> 
<dt><b>options : use_logical_dp_groups</b>: optional string</dt> 
<dd>Note: This option is deprecated, the only behavior is to always combine logical flows by datapath groups. Changing the value or removing this option all toghether will have no effect.</dd> 
 
<dd><b>ovn-northd</b> combines logical flows that differs only by logical datapath into a single logical flow with logical datapath group attached.</dd> 
<dt><b>options : use_parallel_build</b>: optional string</dt> 
<dd>If set to <b>true</b>, <b>ovn-northd</b> will attempt to compute logical flows in parallel.</dd> 
 
<dd>Parallel computation is enabled only if the system has 4 or more cores/threads available to be used by ovn-northd.</dd> 
 
<dd>The default value is <b>false</b>.</dd> 
<dt><b>options : ignore_lsp_down</b>: optional string</dt> 
<dd>If set to false, ARP/ND reply flows for logical switch ports will be installed only if the port is up, i.e. claimed by a Chassis. If set to true, these flows are installed regardless of the status of the port, which can result in a situation that ARP request to an IP is resolved even before the relevant VM/container is running. For environments where this is not an issue, setting it to <b>true</b> can reduce the load and latency of the control plane. The default value is <b>true</b>.</dd> 
<dt><b>options : use_ct_inv_match</b>: optional string</dt> 
<dd>If set to false, <b>ovn-northd</b> will not use the <b>ct.inv</b> field in any of the logical flow matches. The default value is true. If the NIC supports offloading OVS datapath flows but doesn’t support offloading ct_state <b>inv</b> flag, then the datapath flows matching on this flag (either <b>+inv</b> or <b>-inv</b>) will not be offloaded. CMS should consider setting <b>use_ct_inv_match</b> to <b>false</b> in such cases. This results in a side effect of the invalid packets getting delivered to the destination VIF, which otherwise would have been dropped by <b>OVN</b>.</dd> 
<dt><b>options : acl_ct_translation</b>: optional string</dt> 
<dd>If set to <b>true</b>, <b>ovn-northd</b> will enable connection tracking based L4 field translation for stateful ACLs. When enabled, ACL matches on L4 port fields (tcp/udp/sctp) use connection tracking state instead of packet headers. This allows proper handling of IP fragmentation in userspace datapaths (e.g., DPDK) where fragments are not automatically reassembled during connection tracking lookup.</dd> 
 
<dd><b>Important:</b> Enabling this option may break hardware offloading of flows. It also disables the multicast conntrack bypass, which means multicast traffic (including DHCP) will go through connection tracking. This may have a performance impact on multicast-heavy workloads. Only enable this option if you need to handle fragmented traffic with stateful ACLs in userspace datapaths.</dd> 
 
<dd>The default value is <b>false</b>.</dd> 
<dt><b>options : default_acl_drop</b>: optional string</dt> 
<dd>If set to <b>true</b>., <b>ovn-northd</b> will generate a logical flow to drop all traffic in the ACL stages. By default this option is set to <b>false</b>.</dd> 
<dt><b>options : debug_drop_domain_id</b>: optional string</dt> 
<dd>If set to a 8-bit number and if <b>debug_drop_collector_set</b> is also configured, <b>ovn-northd</b> will add a <b>sample</b> action to every logical flow that contains a ’drop’ action. The 8 most significant bits of the observation_domain_id field will be those specified in the <b> debug_drop_domain_id</b>. The 24 least significant bits of the observation_domain_id field will be the datapath’s key.</dd> 
 
<dd>The observation_point_id will be set to the first 32 bits of the logical flow’s UUID.</dd> 
 
<dd>Note: This key is deprecated in favor of the value configured in the <b>Sampling_App</b> table for the <b>drop</b> application.</dd> 
<dt><b>options : debug_drop_collector_set</b>: optional string</dt> 
<dd>If set to a 32-bit number <b>ovn-northd</b> will add a <b>sample</b> action to every logical flow that contains a ’drop’ action. The sample action will have the specified collector_set_id. The value must match that of the local OVS configuration as described in <b><a href="/docs/linux/man/7-ovs-actions/">ovs-actions</a></b>(7).</dd> 
<dt><b>options : use_common_zone</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Default value is <b>false</b>. If set to <b>true</b> the SNAT and DNAT happens in common zone, instead of happening in separate zones, depending on the configuration. However, this option breaks traffic when there is configuration of DGP + LB + SNAT on this LR. The value <b>true</b> should be used only in case of HWOL compatibility with GDP.</dd> 
<dt><b>options : northd-backoff-interval-ms</b>: optional string</dt> 
<dd>Maximum interval that the northd incremental engine is delayed by in milliseconds. Setting the value to nonzero delays the next northd engine run by the previous run time, capped by the specified value. If the value is zero the engine won’t be delayed at all. The recommended period is smaller than 500 ms, beyond that the latency of SB changes would be very noticeable.</dd> 
<dt><b>options : vxlan_mode</b>: optional string</dt> 
<dd>By default if at least one chassis in OVN cluster has VXLAN encap, northd will run in a <b>VXLAN mode</b>. See man ovn-architecture(7) <b>Tunnel Encapsulations</b> paragraph for more details. In case VXLAN encaps are needed on chassis only to support HW VTEP functionality and main encap type is GENEVE, set this option to <b>false</b> to use default non-<b>VXLAN mode</b> tunnel IDs allocation logic. Please consider when OVN is running in <b>OVN-interconnect</b> mode and it is using <b>VXLAN</b> encapsulation type, the max number of non-transit logical switches and logical routers is reduced to 1024. Plese note, in order to enable <b>VXLAN</b> encapsulation type for for cross-AZ traffic, <b>vxlan_mode</b> parameter in <b>IC_NB_Global TABLE</b> must be set to true.</dd> 
<dt><b>options : always_tunnel</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to true, then the traffic destined to a VIF of a provider logical switch (having a localnet port) will be tunnelled instead of sending it via the localnet port. This option will be useful if CMS wants to connect overlay logical switches (without localnet port) and provider logical switches to a router. Without this option set, the traffic path will be a mix of tunnelling and localnet ports (since routing is distributed) resulting in the leakage of the router port mac address to the upstream switches and undefined behavior if NATting is involed. This option is disabled by default.</dd> 
<dt><b>options : ecmp_nexthop_monitor_enable</b>: optional string</dt> 
<dd>If set to <b>true</b>., <b>ovn-northd</b> will create entries in <b>ECMP_Nexthop TABLE</b> to track ECMP routes created with <b>--ecmp_symmetric_reply</b> option. By default this option is set to <b>false</b>.</dd> 
<dt><b>options : enable_chassis_nb_cfg_update</b>: optional string</dt> 
<dd>If set to <b>false</b>, ovn-controllers will no longer update the <b>nb_cfg</b> column in the <b>Chassis_Private</b> table of the <b>OVN_Southbound</b> database. They will still update the <b>external_ids:ovn-nb-cfg</b> in the local OVS integration bridge. By defailt this option is set to <b>true</b>.</dd>
</dl>

<p><i>Options for services health check confguration:</i></p>
<p>These options are used when health configuration is enabled for <b>Load_Balancer</b> and <b>Network_Function</b> services.</p>
<dl> 
<dt><b>options : svc_monitor_mac</b>: optional string</dt> 
<dd>MAC Address used as the Ethernet source in health check probes. If unspecified, a MAC address is automatically generated.</dd> 
<dt><b>options : svc_monitor_mac_dst</b>: optional string</dt> 
<dd>MAC Address used as the Ethernet destination in health check probes. If unspecified, a MAC address is automatically generated. This applies only to Network Function health check probes deployed in inline mode.</dd> 
<dt><b>options : svc_monitor_ip</b>: optional string</dt> 
<dd>IP Address (IPv4 or IPv6) used as the source in health check probes. This applies only to Network Function health check probes deployed in inline mode.</dd> 
<dt><b>options : svc_monitor_ip_dst</b>: optional string</dt> 
<dd>IP Address (IPv4 or IPv6) used as the destination in health check probes. This applies only to Network Function health check probes deployed in inline mode.</dd>
</dl>

<p><i>Options for configuring interconnection route advertisement:</i></p>
<p>These options control how routes are advertised between OVN deployments for interconnection. If enabled, <b>ovn-ic</b> from different OVN deployments exchanges routes between each other through the global <b>OVN_IC_Southbound</b> database. Only routers with ports connected to interconnection transit switches participate in route advertisement. For each of these routers, there are three types of routes to be advertised:</p>
<p>Firstly, the static routes configured in the router are advertised.</p>
<p>Secondly, the <b>networks</b> configured in the logical router ports that are not on the transit switches are advertised. These are considered as directly connected subnets on the router.</p>
<p>Thirdly, the vips of the load balancers associated with the logical router are advertised.</p>
<p>Link local prefixes (IPv4 169.254.0.0/16 and IPv6 FE80::/10) are never advertised.</p>
<p>The learned routes are added to the <b>static_routes</b> column of the <b>Logical_Router</b> table, with <b>external_ids:ic-learned-route</b> set to the uuid of the row in <b>Route</b> table of the <b>OVN_IC_Southbound</b> database.</p>
<dl> 
<dt><b>options : ic-route-adv</b>: optional string</dt> 
<dd>A boolean value that enables route advertisement to the global <b>OVN_IC_Southbound</b> database. Default is <b>false</b>.</dd> 
<dt><b>options : ic-route-learn</b>: optional string</dt> 
<dd>A boolean value that enables route learning from the global <b>OVN_IC_Southbound</b> database. Default is <b>false</b>.</dd> 
<dt><b>options : ic-route-adv-default</b>: optional string</dt> 
<dd>A boolean value that enables advertising default route to the global <b>OVN_IC_Southbound</b> database. Default is <b>false</b>. This option takes effect only when option <b>ic-route-adv</b> is <b>true</b>.</dd> 
<dt><b>options : ic-route-learn-default</b>: optional string</dt> 
<dd>A boolean value that enables learning default route from the global <b>OVN_IC_Southbound</b> database. Default is <b>false</b>. This option takes effect only when option <b>ic-route-learn</b> is <b>true</b>.</dd> 
<dt><b>options : ic-route-adv-lb</b>: optional string</dt> 
<dd>A boolean value that enables advertising routes for load balancer vips to the global <b>OVN_IC_Southbound</b> database. Default is <b>false</b>. This option takes effect only when option <b>ic-route-adv</b> is <b>true</b>.</dd> 
<dt><b>options : ic-route-learn-lb</b>: optional string</dt> 
<dd>A boolean value that enables learning routes for load balancer routes from the global <b>OVN_IC_Southbound</b> database. Default is <b>false</b>. This option takes effect only when option <b>ic-route-learn</b> is <b>true</b>.</dd> 
<dt><b>options : ic-route-denylist</b>: optional string</dt> 
<dd>A string value contains a list of CIDRs delimited by &quot;,&quot;. A route will not be advertised or learned if the route’s prefix belongs to any of the CIDRs listed.</dd>
</dl>

<p><i>Options for interconnection address_set advertisement:</i></p>
<p>These options control whether address_sets propagate from one OVN deployment to another via the global <b>OVN_IC_Southbound</b>.</p>
<dl> 
<dt><b>options : ic-as-adv</b>: optional string</dt> 
<dd>A boolean value that enables address_set advertisement to the global <b>OVN_IC_Southbound</b> database. Default is <b>false</b>.</dd> 
<dt><b>options : ic-as-learn</b>: optional string</dt> 
<dd>A boolean value that enables address_set learning from the global <b>OVN_IC_Southbound</b> database. Default is <b>false</b>.</dd>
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
<dt><b>options : ipsec_*</b>: optional string</dt> 
<dd>IPsec configuration parameters are passed to IPsec backend by prefixing libreswan/strongswan options with ipsec_. Please reference <b><a href="/docs/linux/man/5-ipsec-conf/">ipsec.conf</a></b>(5) for a comprehensive set of instructions on IPsec configuration.</dd>
</dl>

<p><i>Read-only Options:</i></p>
<dl> 
<dt><b>options : max_tunid</b>: optional string</dt> 
<dd>The maximum supported tunnel ID. Depends on types of encapsulation enabled in the cluster.</dd>
</dl> <h2>Sample_Collector TABLE</h2> <h3>Summary:</h3>
<dl> 
<dt><b>id</b></dt> 
<dd>integer, in range 1 to 255 (must be unique within table)</dd> 
<dt><b>name</b></dt> 
<dd>string</dd> 
<dt><b>probability</b></dt> 
<dd>integer, in range 0 to 65,535</dd> 
<dt><b>set_id</b></dt> 
<dd>integer, in range 1 to 4,294,967,295</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>id</b>: integer, in range 1 to 255 (must be unique within table)</dt> 
<dd>Sample collector unique id used for differentiating collectors that use the same <b>set_id</b> with different <b>probability</b> values. The supported value range for IDs is <b>1-255</b>.</dd> 
<dt><b>name</b>: string</dt> 
<dd>Name of the sample collector.</dd> 
<dt><b>probability</b>: integer, in range 0 to 65,535</dt> 
<dd>Sampling probability for this collector. It must be an integer number between 0 and 65535. A value of 0 corresponds to no packets being sampled while a value of 65535 corresponds to all packets being sampled.</dd> 
<dt><b>set_id</b>: integer, in range 1 to 4,294,967,295</dt> 
<dd>The 32-bit integer identifier of the set of of collectors to send packets to. See Flow_Sample_Collector_Set Table in ovs-vswitchd’s database schema.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Sample TABLE</h2>
<p>This table describes a Sampling configuration. Entries in other tables might be associated with Sample entries to indicate how the sample should be generated. For an example, see <b>ACL</b>.</p> <h3>Summary:</h3>
<dl> 
<dt><b>collectors</b></dt> 
<dd>set of <b>Sample_Collector</b>s</dd> 
<dt><b>metadata</b></dt> 
<dd>integer, in range 1 to 4,294,967,295 (must be unique within table)</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>collectors</b>: set of <b>Sample_Collector</b>s</dt> 
<dd>A list of references to <b>Sample_Collector</b> records to be used when generating samples (e.g., IPFIX). A sample can be sent to multiple collectors simultaneously.</dd> 
<dt><b>metadata</b>: integer, in range 1 to 4,294,967,295 (must be unique within table)</dt> 
<dd>Will be used as Observation Point ID in every sample. The Observation Domain ID will be generated by ovn-northd and includes the logical datapath key as the least significant 24 bits and the sampling application type (e.g., drop debugging) as the 8 most significant bits.</dd>
</dl> <h2>Copp TABLE</h2>
<p>This table is used to define control plane protection policies, i.e., associate entries from table <b>Meter</b> to control protocol names.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>meters : arp</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : arp-resolve</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : dhcpv4-opts</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : dhcpv6-opts</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : dns</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : event-elb</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : icmp4-error</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : icmp6-error</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : igmp</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : nd-na</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : nd-ns</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : nd-ns-resolve</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : nd-ra-opts</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : tcp-reset</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : bfd</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : reject</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : svc-monitor</b></dt> 
<dd>optional string</dd> 
<dt><b>meters : dhcpv4-relay</b></dt> 
<dd>optional string</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>CoPP name.</dd> 
<dt><b>meters : arp</b>: optional string</dt> 
<dd>Rate limiting meter for ARP packets (request/reply) used for learning neighbors.</dd> 
<dt><b>meters : arp-resolve</b>: optional string</dt> 
<dd>Rate limiting meter for packets that require resolving the next-hop (through ARP).</dd> 
<dt><b>meters : dhcpv4-opts</b>: optional string</dt> 
<dd>Rate limiting meter for packets that require adding DHCPv4 options.</dd> 
<dt><b>meters : dhcpv6-opts</b>: optional string</dt> 
<dd>Rate limiting meter for packets that require adding DHCPv6 options.</dd> 
<dt><b>meters : dns</b>: optional string</dt> 
<dd>Rate limiting meter for DNS query packets that need to be replied to.</dd> 
<dt><b>meters : event-elb</b>: optional string</dt> 
<dd>Rate limiting meter for empty load balancer events.</dd> 
<dt><b>meters : icmp4-error</b>: optional string</dt> 
<dd>Rate limiting meter for packets that require replying with an ICMP error.</dd> 
<dt><b>meters : icmp6-error</b>: optional string</dt> 
<dd>Rate limiting meter for packets that require replying with an ICMPv6 error.</dd> 
<dt><b>meters : igmp</b>: optional string</dt> 
<dd>Rate limiting meter for IGMP packets.</dd> 
<dt><b>meters : nd-na</b>: optional string</dt> 
<dd>Rate limiting meter for ND neighbor advertisement packets used for learning neighbors.</dd> 
<dt><b>meters : nd-ns</b>: optional string</dt> 
<dd>Rate limiting meter for ND neighbor solicitation packets used for learning neighbors.</dd> 
<dt><b>meters : nd-ns-resolve</b>: optional string</dt> 
<dd>Rate limiting meter for packets that require resolving the next-hop (through ND).</dd> 
<dt><b>meters : nd-ra-opts</b>: optional string</dt> 
<dd>Rate limiting meter for packets that require adding ND router advertisement options.</dd> 
<dt><b>meters : tcp-reset</b>: optional string</dt> 
<dd>Rate limiting meter for packets that require replying with TCP RST packet.</dd> 
<dt><b>meters : bfd</b>: optional string</dt> 
<dd>Rate limiting meter for BFD packets.</dd> 
<dt><b>meters : reject</b>: optional string</dt> 
<dd>Rate limiting meter for packets that trigger a reject action</dd> 
<dt><b>meters : svc-monitor</b>: optional string</dt> 
<dd>Rate limiting meter for packets that are arriving to service monitor MAC address.</dd> 
<dt><b>meters : dhcpv4-relay</b>: optional string</dt> 
<dd>Rate limiting meter for DHCPv4 relay packets (request/response) when DHCPv4 Relay functionality is enabled.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Logical_Switch TABLE</h2>
<p>Each row represents one L2 logical switch.</p>
<p>There are two kinds of logical switches, that is, ones that fully virtualize the network (overlay logical switches) and ones that provide simple connectivity to physical networks (bridged logical switches). They work in the same way when providing connectivity between logical ports on same chassis, but differently when connecting remote logical ports. Overlay logical switches connect remote logical ports by tunnels, while bridged logical switches provide connectivity to remote ports by bridging the packets to directly connected physical L2 segments with the help of <b>localnet</b> ports. Each bridged logical switch has one or more <b>localnet</b> ports, which have only one special address <b>unknown</b>.</p> <h3>Summary:</h3>
<dl> 
<dt><b>ports</b></dt> 
<dd>set of <b>Logical_Switch_Port</b>s</dd> 
<dt><b>load_balancer</b></dt> 
<dd>set of weak reference to <b>Load_Balancer</b>s</dd> 
<dt><b>load_balancer_group</b></dt> 
<dd>set of <b>Load_Balancer_Group</b>s</dd> 
<dt><b>acls</b></dt> 
<dd>set of <b>ACL</b>s</dd> 
<dt><b>qos_rules</b></dt> 
<dd>set of <b>QoS</b>es</dd> 
<dt><b>dns_records</b></dt> 
<dd>set of weak reference to <b>DNS</b>es</dd> 
<dt><b>forwarding_groups</b></dt> 
<dd>set of <b>Forwarding_Group</b>s</dd> 
<dt><i>Naming:</i></dt> 

</dl>
<dl> 
<dt><b>name</b></dt> 
<dd>string</dd> 
<dt><b>external_ids : neutron:network_name</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>IP Address Assignment:</i></dt> 

</dl>
<dl> 
<dt><b>other_config : subnet</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : exclude_ips</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : ipv6_prefix</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : dhcp_relay_port</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : mac_only</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>other_config : fdb_age_threshold</b></dt> 
<dd>optional string, containing an integer, in range 0 to 4,294,967,295</dd> 
<dt><b>other_config : ct-zone-limit</b></dt> 
<dd>optional string, containing an integer, in range 0 to 4,294,967,295</dd> 
<dt><b>other_config : enable-stateless-acl-with-lb</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd>
</dl><dl> 
<dt><i>EVPN Options:</i></dt> 

</dl>
<dl> 
<dt><b>other_config : dynamic-routing-vni</b></dt> 
<dd>optional string, containing an integer, in range 0 to 16,777,215</dd> 
<dt><b>other_config : dynamic-routing-bridge-ifname</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : dynamic-routing-vxlan-ifname</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : dynamic-routing-advertise-ifname</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : dynamic-routing-fdb-prefer-local</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>other_config : dynamic-routing-redistribute</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>IP Multicast Snooping Options:</i></dt> 

</dl>
<dl> 
<dt><b>other_config : mcast_snoop</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>other_config : mcast_querier</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>other_config : mcast_flood_unregistered</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>other_config : mcast_table_size</b></dt> 
<dd>optional string, containing an integer, in range 1 to 32,766</dd> 
<dt><b>other_config : mcast_idle_timeout</b></dt> 
<dd>optional string, containing an integer, in range 15 to 3,600</dd> 
<dt><b>other_config : mcast_query_interval</b></dt> 
<dd>optional string, containing an integer, in range 1 to 3,600</dd> 
<dt><b>other_config : mcast_query_max_response</b></dt> 
<dd>optional string, containing an integer, in range 1 to 10</dd> 
<dt><b>other_config : mcast_eth_src</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : mcast_ip4_src</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : mcast_ip6_src</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Interconnection:</i></dt> 

</dl>
<dl> 
<dt><b>other_config : interconn-ts</b></dt> 
<dd>optional string</dd> 
<dt><b>other_config : ic-vxlan_mode</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd>
</dl><dl> 
<dt><i>Tunnel Key:</i></dt> 

</dl>
<dl> 
<dt><b>other_config : requested-tnl-key</b></dt> 
<dd>optional string, containing an integer, in range 1 to 16,777,215</dd>
</dl><dl> 
<dt><b>copp</b></dt> 
<dd>optional weak reference to <b>Copp</b></dd> 
<dt><i>Other options:</i></dt> 

</dl>
<dl> 
<dt><b>other_config : vlan-passthru</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>other_config : broadcast-arps-to-all-routers</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>ports</b>: set of <b>Logical_Switch_Port</b>s</dt> 
<dd>The logical ports connected to the logical switch.</dd> 
 
<dd>It is an error for multiple logical switches to include the same logical port.</dd> 
<dt><b>load_balancer</b>: set of weak reference to <b>Load_Balancer</b>s</dt> 
<dd>Set of load balancers associated to this logical switch.</dd> 
<dt><b>load_balancer_group</b>: set of <b>Load_Balancer_Group</b>s</dt> 
<dd>Set of load balancers groups associated to this logical switch.</dd> 
<dt><b>acls</b>: set of <b>ACL</b>s</dt> 
<dd>Access control rules that apply to packets within the logical switch.</dd> 
<dt><b>qos_rules</b>: set of <b>QoS</b>es</dt> 
<dd>QoS marking and metering rules that apply to packets within the logical switch.</dd> 
<dt><b>dns_records</b>: set of weak reference to <b>DNS</b>es</dt> 
<dd>This column defines the DNS records to be used for resolving internal DNS queries within the logical switch by the native DNS resolver. Please see the <b>DNS</b> table.</dd> 
<dt><b>forwarding_groups</b>: set of <b>Forwarding_Group</b>s</dt> 
<dd>Groups a set of logical port endpoints for traffic going out of the logical switch.</dd>
</dl>

<p><i>Naming:</i></p>
<p>These columns provide names for the logical switch. From OVN’s perspective, these names have no special meaning or purpose other than to provide convenience for human interaction with the database. There is no requirement for the name to be unique. (For a unique identifier for a logical switch, use its row UUID.)</p>
<p>(Originally, <b>name</b> was intended to serve the purpose of a human-friendly name, but the Neutron integration used it to uniquely identify its own switch object, in the format <b>neutron-</b><i>uuid</i><b></b>. Later on, Neutron started propagating the friendly name of a switch as <b>external_ids:neutron:network_name</b>. Perhaps this can be cleaned up someday.)</p>
<dl> 
<dt><b>name</b>: string</dt> 
<dd>A name for the logical switch.</dd> 
<dt><b>external_ids : neutron:network_name</b>: optional string</dt> 
<dd>Another name for the logical switch.</dd>
</dl>

<p><i>IP Address Assignment:</i></p>
<p>These options control automatic IP address management (IPAM) for ports attached to the logical switch. To enable IPAM for IPv4, set <b>other_config:subnet</b> and optionally <b>other_config:exclude_ips</b>. To enable IPAM for IPv6, set <b>other_config:ipv6_prefix</b>. IPv4 and IPv6 may be enabled together or separately.</p>
<p>To request dynamic address assignment for a particular port, use the <b>dynamic</b> keyword in the <b>addresses</b> column of the port’s <b>Logical_Switch_Port</b> row. This requests both an IPv4 and an IPv6 address, if IPAM for IPv4 and IPv6 are both enabled.</p>
<dl> 
<dt><b>other_config : subnet</b>: optional string</dt> 
<dd>Set this to an IPv4 subnet, e.g. <b>192.168.0.0/24</b>, to enable <b>ovn-northd</b> to automatically assign IP addresses within that subnet.</dd> 
<dt><b>other_config : exclude_ips</b>: optional string</dt> 
<dd>To exclude some addresses from automatic IP address management, set this to a list of the IPv4 addresses or <b>..</b>-delimited ranges to exclude. The addresses or ranges should be a subset of those in <b>other_config:subnet</b>.</dd> 
 
<dd>Whether listed or not, <b>ovn-northd</b> will never allocate the first or last address in a subnet, such as 192.168.0.0 or 192.168.0.255 in 192.168.0.0/24.</dd> 
 
<dd>Examples:</dd>
</dl> <ul> <li><b>192.168.0.2 192.168.0.10</b></li> <li><b>192.168.0.4 192.168.0.30..192.168.0.60 192.168.0.110..192.168.0.120</b></li> <li><b>192.168.0.110..192.168.0.120 192.168.0.25..192.168.0.30 192.168.0.144</b></li>
</ul> <dl> 
<dt><b>other_config : ipv6_prefix</b>: optional string</dt> 
<dd>Set this to an IPv6 prefix to enable <b>ovn-northd</b> to automatically assign IPv6 addresses using this prefix. The assigned IPv6 address will be generated using the IPv6 prefix and the MAC address (converted to an IEEE EUI64 identifier) of the port. The IPv6 prefix defined here should be a valid IPv6 address ending with <b>::</b>.</dd> 
 
<dd>Examples:</dd>
</dl> <ul> <li><b>aef0::</b></li> <li><b>bef0:1234:a890:5678::</b></li> <li><b>8230:5678::</b></li>
</ul> <dl> 
<dt><b>other_config : dhcp_relay_port</b>: optional string</dt> 
<dd>If set to the name of logical switch port of type <b>router</b> then, DHCP Relay is enabled for this logical switch provided the corresponding <b>Logical_Router_Port</b> has DHCP Relay configured.</dd> 
<dt><b>other_config : mac_only</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Value used to request to assign L2 address only if neither subnet nor ipv6_prefix are specified</dd> 
<dt><b>other_config : fdb_age_threshold</b>: optional string, containing an integer, in range 0 to 4,294,967,295</dt> 
<dd>FDB aging <b>threshold</b> value in seconds. FDB exceeding this timeout will be automatically removed. The value defaults to 0, which means disabled.</dd> 
<dt><b>other_config : ct-zone-limit</b>: optional string, containing an integer, in range 0 to 4,294,967,295</dt> 
<dd>CT zone <b>limit</b> value for given <b>Logical_Switch</b>. This value will be propagated to all <b>Logical_Switch_Port</b> when configured, but can be overwritten individually per <b>Logical_Switch_Port</b>. The value 0 means unlimited. When the option is not present the limit is not set and the zone limit is derived from OvS default datapath limit.</dd> 
<dt><b>other_config : enable-stateless-acl-with-lb</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>This option must be set to true for stateless ACL to work with load balancers. When enabled, packets with the ct.inv flag will not be dropped, even if use_ct_inv_match is set to true. Default: <b>false</b>.</dd>
</dl>

<p><i>EVPN Options:</i></p>
<p>These options control the EVPN configuration of the logical switch. To enable EVPN integration set <b>other_config:dynamic-routing-vni</b> to a valid VNI number to represent the EVPN L2 domain extended by the logical switch.</p>
<dl> 
<dt><b>other_config : dynamic-routing-vni</b>: optional string, containing an integer, in range 0 to 16,777,215</dt> 
<dd>This defines the vni number associated with EVPN domain that the Logical Switch is supposed to connect to.</dd> 
 
<dd>All of the following configuration options must also be provided in order for the configuration to be valid: <b>other_config:dynamic-routing-bridge-ifname</b>, <b>other_config:dynamic-routing-vxlan-ifname</b>, <b>other_config:dynamic-routing-advertise-ifname</b>.</dd> 
<dt><b>other_config : dynamic-routing-bridge-ifname</b>: optional string</dt> 
<dd>Set the interface name for the bridge used for EVPN integration. Only relevant if <b>other_config:dynamic-routing-vni</b> is set to valid VNI.</dd> 
<dt><b>other_config : dynamic-routing-vxlan-ifname</b>: optional string</dt> 
<dd>List of interface names used for the vxlan devices used for EVPN integration. Only relevant if <b>other_config:dynamic-routing-vni</b> is set to valid VNI.</dd> 
<dt><b>other_config : dynamic-routing-advertise-ifname</b>: optional string</dt> 
<dd>Set the interface name for the advertise device used for EVPN integration. Only relevant if <b>other_config:dynamic-routing-vni</b> is set to valid VNI.</dd> 
<dt><b>other_config : dynamic-routing-fdb-prefer-local</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>This option defines the preference of FDB lookup, if set to true OVN will try to find the FDB entry in SB <b>FDB</b> table first. Then it tries to resolve the FDB via <b>ovn-controller</b> local EVPN FDB cache. The option defaults to false.</dd> 
 
<dd>Only relevant if <b>other_config:dynamic-routing-vni</b> is set to valid VNI.</dd> 
<dt><b>other_config : dynamic-routing-redistribute</b>: optional string</dt> 
<dd>Only relevant if <b>other_config:dynamic-routing-vni</b> is set to valid VNI.</dd> 
 
<dd>If <b>fdb</b> is specified then ovn-controller will advertise all workloads that are local to the chassis. This applies to VIFs, container ports, virtual ports, connected DGPs and connected GW routers. Additionally, dynamically learned FDB entries (from ports with <b>unknown</b> addresses) are also advertised. For VIF ports, only entries learned on the local chassis are advertised; for localnet ports, entries are advertised on all chassis where the datapath is local.</dd> 
 
<dd>If <b>ip</b> is specified then ovn-controller will advertise all IPs/MACs bindings that are local to the chassis. This applies to VIFs and router ports.</dd> 
 
<dd>If <b>nat</b> is specified then the external IP/MAC of any distributed <b>dnat_and_snat</b> NAT entry (for example a floating IP) whose distributed gateway port is attached to this logical switch is advertised as an EVPN Type-2 route, using the NAT’s <b>external_mac</b>. This is independent of <b>ip</b>: enabling <b>ip</b> alone does not advertise floating IPs, and enabling <b>nat</b> alone does not advertise VIF or router-port addresses. This mirrors the <b>nat</b> token of <b>options:dynamic-routing-redistribute</b>, which advertises the same NAT entries as EVPN Type-5 routes.</dd>
</dl>

<p><i>IP Multicast Snooping Options:</i></p>
<p>These options control IP Multicast Snooping configuration of the logical switch. To enable IP Multicast Snooping set <b>other_config:mcast_snoop</b> to true. To enable IP Multicast Querier set <b>other_config:mcast_querier</b> to true. If IP Multicast Querier is enabled <b>other_config:mcast_eth_src</b> and <b>other_config:mcast_ip4_src</b> must be set.</p>
<dl> 
<dt><b>other_config : mcast_snoop</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Enables/disables IP Multicast Snooping on the logical switch. Default: <b>false</b>.</dd> 
<dt><b>other_config : mcast_querier</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Enables/disables IP Multicast Querier on the logical switch. Only applicable if <b>other_config:mcast_snoop</b> is enabled. Default: <b>true</b>.</dd> 
<dt><b>other_config : mcast_flood_unregistered</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Determines whether unregistered multicast traffic should be flooded or not. Only applicable if <b>other_config:mcast_snoop</b> is enabled. Default: <b>false</b>.</dd> 
<dt><b>other_config : mcast_table_size</b>: optional string, containing an integer, in range 1 to 32,766</dt> 
<dd>Number of multicast groups to be stored. Default: 2048.</dd> 
<dt><b>other_config : mcast_idle_timeout</b>: optional string, containing an integer, in range 15 to 3,600</dt> 
<dd>Configures the IP Multicast Snooping group idle timeout (in seconds). Default: 300 seconds.</dd> 
<dt><b>other_config : mcast_query_interval</b>: optional string, containing an integer, in range 1 to 3,600</dt> 
<dd>Configures the IP Multicast Querier interval between queries (in seconds). Default: <b>other_config:mcast_idle_timeout</b> / 2.</dd> 
<dt><b>other_config : mcast_query_max_response</b>: optional string, containing an integer, in range 1 to 10</dt> 
<dd>Configures the value of the &quot;max-response&quot; field in the multicast queries originated by the logical switch. Default: 1 second.</dd> 
<dt><b>other_config : mcast_eth_src</b>: optional string</dt> 
<dd>Configures the source Ethernet address for queries originated by the logical switch.</dd> 
<dt><b>other_config : mcast_ip4_src</b>: optional string</dt> 
<dd>Configures the source IPv4 address for queries originated by the logical switch.</dd> 
<dt><b>other_config : mcast_ip6_src</b>: optional string</dt> 
<dd>Configures the source IPv6 address for queries originated by the logical switch.</dd>
</dl>

<p><i>Interconnection:</i></p>
<dl> 
<dt><b>other_config : interconn-ts</b>: optional string</dt> 
<dd>The <b>name</b> of corresponding transit switch in <b>OVN_IC_Northbound</b> database. This kind of logical switch is created and controlled by <b>ovn-ic</b>.</dd> 
<dt><b>other_config : ic-vxlan_mode</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd><b>ic-vxlan_mode</b> is set to true by <b>ovn-ic</b> when it runs <b>VXLAN</b> as encapsulation protocol for cross-AZ traffic. Default value is false.</dd>
</dl>

<p><i>Tunnel Key:</i></p>
<dl> 
<dt><b>other_config : requested-tnl-key</b>: optional string, containing an integer, in range 1 to 16,777,215</dt> 
<dd>Configures the datapath tunnel key for the logical switch. Usually this is not needed because <b>ovn-northd</b> will assign an unique key for each datapath by itself. However, if it is configured, <b>ovn-northd</b> honors the configured value. The typical use case is for interconnection: the tunnel keys for transit switches need to be unique globally, so they are maintained in the global <b>OVN_IC_Southbound</b> database, and <b>ovn-ic</b> simply syncs the value from <b>OVN_IC_Southbound</b> through this config.</dd> 
<dt><b>copp</b>: optional weak reference to <b>Copp</b></dt> 
<dd>The control plane protection policy from table <b>Copp</b> used for metering packets sent to <b>ovn-controller</b> from ports of this logical switch.</dd>
</dl>

<p><i>Other options:</i></p>
<dl> 
<dt><b>other_config : vlan-passthru</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Determines whether VLAN tagged incoming traffic should be allowed. Note that this may have security implications when enabled for a logical switch with a tag=0 localnet port. If not properly isolated from other localnet ports, fabric traffic that belongs to other tagged networks may be passed through such a port.</dd> 
<dt><b>other_config : broadcast-arps-to-all-routers</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Determines whether arp requests and ipv6 neighbor solicitations should be sent to all routers and other switchports (default) or if it should only be sent to switchports where the ip/mac address is unknown. Setting this to false can significantly reduce the load if the logical switch can receive arp requests for ips it does not know about. However setting this to false also means that garps are no longer forwarded to all routers and therefor the mac bindings of the routers are no longer updated.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Logical_Switch_Port TABLE</h2>
<p>A port within an L2 logical switch.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Core Features:</i></dt> 

</dl>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>type</b></dt> 
<dd>string</dd>
</dl><dl> 
<dt><i>Options:</i></dt> 

</dl>
<dl> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><i>Options for router ports:</i></dt> 

</dl>
<dl> 
<dt><b>options : router-port</b></dt> 
<dd>optional string</dd> 
<dt><b>options : nat-addresses</b></dt> 
<dd>optional string</dd> 
<dt><b>options : exclude-lb-vips-from-garp</b></dt> 
<dd>optional string</dd> 
<dt><b>options : exclude-router-ips-from-garp</b></dt> 
<dd>optional string</dd> 
<dt><b>options : arp_proxy</b></dt> 
<dd>optional string</dd> 
<dt><b>options : enable_router_port_acl</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : ct-zone-limit</b></dt> 
<dd>optional string, containing an integer, in range 0 to 4,294,967,295</dd> 
<dt><b>options : dynamic-routing-advertise</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i>Options for localnet ports:</i></dt> 

</dl>
<dl> 
<dt><b>options : network_name</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ethtype</b></dt> 
<dd>optional string</dd> 
<dt><b>options : localnet_learn_fdb</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd>
</dl>
<dl> 
<dt><i>Options for l2gateway ports:</i></dt> 

</dl>
<dl> 
<dt><b>options : network_name</b></dt> 
<dd>optional string</dd> 
<dt><b>options : l2gateway-chassis</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i>Options for vtep ports:</i></dt> 

</dl>
<dl> 
<dt><b>options : vtep-physical-switch</b></dt> 
<dd>optional string</dd> 
<dt><b>options : vtep-logical-switch</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i>VMI (or VIF) Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : requested-chassis</b></dt> 
<dd>optional string</dd> 
<dt><b>options : requested-encap-ip</b></dt> 
<dd>optional string</dd> 
<dt><b>options : activation-strategy</b></dt> 
<dd>optional string</dd> 
<dt><b>options : iface-id-ver</b></dt> 
<dd>optional string</dd> 
<dt><b>options : qos_min_rate</b></dt> 
<dd>optional string</dd> 
<dt><b>options : qos_max_rate</b></dt> 
<dd>optional string</dd> 
<dt><b>options : qos_burst</b></dt> 
<dd>optional string</dd> 
<dt><b>options : hostname</b></dt> 
<dd>optional string</dd> 
<dt><b>options : force_fdb_lookup</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : disable_garp_rarp</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : pkt_clone_type</b></dt> 
<dd>optional string, must be <b>mc_unknown</b></dd> 
<dt><b>options : disable_arp_nd_rsp</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : lsp_learn_fdb</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : receive_multicast</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : is-nf</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : nf-linked-port</b></dt> 
<dd>optional string</dd> 
<dt><i>VIF Plugging Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : vif-plug-type</b></dt> 
<dd>optional string</dd> 
<dt><b>options : vif-plug-mtu-request</b></dt> 
<dd>optional string</dd>
</dl> <dl> 
<dt><i>Virtual port Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : virtual-ip</b></dt> 
<dd>optional string</dd> 
<dt><b>options : virtual-parents</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i>IP Multicast Snooping Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : mcast_flood</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : mcast_flood_reports</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd>
</dl><dl> 
<dt><i>Containers:</i></dt> 

</dl>
<dl> 
<dt><b>parent_name</b></dt> 
<dd>optional string</dd> 
<dt><b>tag_request</b></dt> 
<dd>optional integer, in range 0 to 4,095</dd> 
<dt><b>tag</b></dt> 
<dd>optional integer, in range 1 to 4,095</dd>
</dl><dl> 
<dt><i>Port State:</i></dt> 

</dl>
<dl> 
<dt><b>up</b></dt> 
<dd>optional boolean</dd> 
<dt><b>enabled</b></dt> 
<dd>optional boolean</dd>
</dl><dl> 
<dt><i>Addressing:</i></dt> 

</dl>
<dl> 
<dt><b>addresses</b></dt> 
<dd>set of strings</dd> 
<dt><b>dynamic_addresses</b></dt> 
<dd>optional string</dd> 
<dt><b>port_security</b></dt> 
<dd>set of strings</dd>
</dl><dl> 
<dt><b>peer</b></dt> 
<dd>optional string</dd> 
<dt><i>DHCP:</i></dt> 

</dl>
<dl> 
<dt><b>dhcpv4_options</b></dt> 
<dd>optional weak reference to <b>DHCP_Options</b></dd> 
<dt><b>dhcpv6_options</b></dt> 
<dd>optional weak reference to <b>DHCP_Options</b></dd>
</dl><dl> 
<dt><b>mirror_rules</b></dt> 
<dd>set of weak reference to <b>Mirror</b>s</dd> 
<dt><b>health_checks</b></dt> 
<dd>set of <b>Logical_Switch_Port_Health_Check</b>s</dd> 
<dt><b>ha_chassis_group</b></dt> 
<dd>optional <b>HA_Chassis_Group</b></dd> 
<dt><i>Naming:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids : neutron:port_name</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Tunnel Key:</i></dt> 

</dl>
<dl> 
<dt><b>options : requested-tnl-key</b></dt> 
<dd>optional string, containing an integer, in range 1 to 32,767</dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<p><i>Core Features:</i></p>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>The logical port name.</dd> 
 
<dd>For entities (VMs or containers) that are spawned in the hypervisor, the name used here must match those used in the <b>external_ids:iface-id</b> in the <b>Open_vSwitch</b> database’s <b>Interface</b> table, because hypervisors use <b>external_ids:iface-id</b> as a lookup key to identify the network interface of that entity.</dd> 
 
<dd>For containers that share a VIF within a VM, the name can be any unique identifier. See <b>Containers</b>, below, for more information.</dd> 
 
<dd>A logical switch port may not have the same name as a logical router port, but the database schema cannot enforce this.</dd> 
<dt><b>type</b>: string</dt> 
<dd>Specify a type for this logical port. Logical ports can be used to model other types of connectivity into an OVN logical switch. The following types are defined:</dd>
</dl> <dl> 
<dt>(empty string)</dt> 
<dd>A VM (or VIF) interface.</dd> 
<dt><b>router</b></dt> 
<dd>A connection to a logical router. The value of <b>options:router-port</b> specifies the <b>name</b> of the <b>Logical_Router_Port</b> to which this logical switch port is connected.</dd> 
<dt><b>switch</b></dt> 
<dd>A connection to another logical switch. The value of <b>peer</b> specifies the <b>name</b> of the <b>Logical_Switch_Port</b> to which this logical switch port is connected. Such ports always have an implicit &quot;unknown&quot; address, because the address information is not leaked between directly connected switches.</dd> 
<dt><b>localnet</b></dt> 
<dd>A connection to a locally accessible network from <b>ovn-controller</b> instances that have a corresponding bridge mapping. A logical switch can have multiple <b>localnet</b> ports attached. This type is used to model direct connectivity to existing networks. In this case, each chassis should have a mapping for one of the physical networks only. Note: nothing said above implies that a chassis cannot be plugged to multiple physical networks as long as they belong to different switches.</dd> 
<dt><b>localport</b></dt> 
<dd>A connection to a local VIF. Traffic that arrives on a <b>localport</b> is never forwarded over a tunnel to another chassis. These ports are present on every chassis and have the same address in all of them. This is used to model connectivity to local services that run on every hypervisor.</dd> 
<dt><b>l2gateway</b></dt> 
<dd>A connection to a physical network.</dd> 
<dt><b>vtep</b></dt> 
<dd>A port to a logical switch on a VTEP gateway.</dd> 
<dt><b>external</b></dt> 
<dd>Represents a logical port which is external and not having an OVS port in the integration bridge. <b>OVN</b> will never receive any traffic from this port or send any traffic to this port. <b>OVN</b> can support native services like DHCPv4/DHCPv6/DNS for this port. If <b>ha_chassis_group</b> is defined, <b>ovn-controller</b> running in the active chassis of the HA chassis group will bind this port to provide these native services. It is expected that this port belong to a bridged logical switch (with a <b>localnet</b> port).</dd>
<dd>It is recommended to use the same HA chassis group for all the external ports of a logical switch. Otherwise, the physical switch might see MAC flap issue when different chassis provide the native services. For example when supporting native DHCPv4 service, DHCPv4 server mac (configured in <b>options:server_mac</b> column in table <b>DHCP_Options</b>) originating from different ports can cause MAC flap issue. The MAC of the logical router IP(s) can also flap if the same HA chassis group is not set for all the external ports of a logical switch.</dd> 
 
<dd>Below are some of the use cases where <b>external</b> ports can be used.</dd></dl> <ul> <li>VMs connected to SR-IOV nics - Traffic from these VMs by passes the kernel stack and local <b>ovn-controller</b> do not bind these ports and cannot serve the native services.</li> <li>When CMS supports provisioning baremetal servers.</li>
</ul> <dl> 
<dt><b>virtual</b></dt> 
<dd>Represents a logical port which does not have an OVS port in the integration bridge and has a virtual ip configured in the <b>options:virtual-ip</b> column. This virtual ip can move around between the logical ports configured in the <b>options:virtual-parents</b> column.</dd>
<dd>One of the use case where <b>virtual</b> ports can be used is.</dd></dl> <dl> 
<dt>•</dt> 
<dd>The <b>virtual ip</b> represents a load balancer vip and the <b>virtual parents</b> provide load balancer service in an active-standby setup with the active virtual parent owning the <b>virtual ip</b>.</dd>
</dl> <dl> 
<dt><b>remote</b></dt> 
<dd>A remote port is to model a port that resides remotely on another OVN, which is on the other side of a transit logical switch for OVN interconnection. This type of ports are created by <b>ovn-ic</b> instead of by CMS. Any change to the port will be automatically overwritten by <b>ovn-ic</b>.</dd>
</dl> 
<p><i>Options:</i></p>
<dl> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>This column provides key/value settings specific to the logical port <b>type</b>. The type-specific options are described individually below.</dd>
</dl>

<p><i>Options for router ports:</i></p>
<p>These options apply when <b>type</b> is <b>router</b>.</p>
<dl> 
<dt><b>options : router-port</b>: optional string</dt> 
<dd>Required. The <b>name</b> of the <b>Logical_Router_Port</b> to which this logical switch port is connected.</dd> 
<dt><b>options : nat-addresses</b>: optional string</dt> 
<dd>This is used to send gratuitous ARPs for SNAT and DNAT IP addresses via the <b>localnet</b> port that is attached to the same logical switch as this type <b>router</b> port. This option is specified on a logical switch port that is connected to a gateway router, or a logical switch port that is connected to a distributed gateway port on a logical router.</dd> 
 
<dd>This must take one of the following forms:</dd>
</dl> <dl> 
<dt><b>router</b></dt> 
<dd>Gratuitous ARPs will be sent for all SNAT and DNAT external IP addresses and for all load balancer IP addresses defined on the <b>options:router-port</b>’s logical router, using the <b>options:router-port</b>’s MAC address.</dd>
<dd>This form of <b>options:nat-addresses</b> is valid for logical switch ports where <b>options:router-port</b> is the name of a port on a gateway router, or the name of a distributed gateway port.</dd> 
 
<dd>Supported only in OVN 2.8 and later. Earlier versions required NAT addresses to be manually synchronized.</dd></dl>
<dl> 
<dt><b>Ethernet address followed by one or more IPv4 addresses</b></dt> 
<dd>Example: <b>80:fa:5b:06:72:b7 158.36.44.22</b> <b>158.36.44.24</b>. This would result in generation of gratuitous ARPs for IP addresses 158.36.44.22 and 158.36.44.24 with a MAC address of 80:fa:5b:06:72:b7.</dd>
<dd>This form of <b>options:nat-addresses</b> is only valid for logical switch ports where <b>options:router-port</b> is the name of a port on a gateway router.</dd></dl> <dl> 
<dt><b>options : exclude-lb-vips-from-garp</b>: optional string</dt> 
<dd>If <b>options:nat-addresses</b> is set to <b>router</b>, Gratuitous ARPs will be sent for all SNAT and DNAT external IP addresses defined on the <b>options:router-port</b>’s logical router, using the <b>options:router-port</b>’s MAC address, not cosidering configured load balancers.</dd> 
<dt><b>options : exclude-router-ips-from-garp</b>: optional string</dt> 
<dd>If <b>options:nat-addresses</b> is set to <b>router</b>, Gratuitous ARPs will not be sent for router port IP addresses and SNAT IP addresses (if SNAT IP is same as the router port IP) defined on its peer router port. Do not set this option if the router port IPs are also used as SNAT and DNAT IPs.</dd> 
<dt><b>options : arp_proxy</b>: optional string</dt> 
<dd>Optional. A list of MAC and addresses/cidrs or just addresses/cidrs that this logical switch <b>router</b> port will reply to ARP/NDP requests. Examples: <b>169.254.239.254 169.254.239.2</b>, <b>0a:58:a9:fe:01:01 169.254.239.254 169.254.239.2</b> <b>169.254.238.0/24</b>, <b>fd7b:6b4d:7b25:d22f::1 fd7b:6b4d:7b25:d22f::2</b>, <b>0a:58:a9:fe:01:01 fd7b:6b4d:7b25:d22f::0/64</b>. The<b>options:router-port</b>’s logical router should have a route to forward packets sent to configured proxy ARP MAC/IPs to an appropriate destination.</dd> 
<dt><b>options : enable_router_port_acl</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Optional. Enable conntrack for the router port whose peer is l3dgw_port if set to <b>true</b>. The default value is <b>false</b>.</dd> 
<dt><b>options : ct-zone-limit</b>: optional string, containing an integer, in range 0 to 4,294,967,295</dt> 
<dd>CT zone <b>limit</b> value for given <b>Logical_Switch_Port</b>. This value has priority over limit specified on <b>Logical_Switch</b> when configured. The value 0 means unlimited. When the option is not present the limit is not set and the zone limit is derived from OvS default datapath limit.</dd> 
<dt><b>options : dynamic-routing-advertise</b>: optional string</dt> 
<dd>If the CMS sets <b>options:dynamic-routing-redistribute</b> to <b>connected-as-host</b>, this parameter is used by the CMS to enable/disable the advertisement of the current host IP via the <b>Advertised_Route</b> table. Default: <b>true</b>.</dd>
</dl>

<p><i>Options for localnet ports:</i></p>
<p>These options apply when <b>type</b> is <b>localnet</b>.</p>
<dl> 
<dt><b>options : network_name</b>: optional string</dt> 
<dd>Required. The name of the network to which the <b>localnet</b> port is connected. Each hypervisor, via <b>ovn-controller</b>, uses its local configuration to determine exactly how to connect to this locally accessible network, if at all.</dd> 
<dt><b>options : ethtype</b>: optional string</dt> 
<dd>Optional. VLAN EtherType field value for encapsulating VLAN headers. Supported values: 802.1q (default), 802.1ad.</dd> 
<dt><b>options : localnet_learn_fdb</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Optional. Allows localnet port to learn MACs and store them in FDB table if set to <b>true</b>. The default value is <b>false</b>.</dd>
</dl>

<p><i>Options for l2gateway ports:</i></p>
<p>These options apply when <b>type</b> is <b>l2gateway</b>.</p>
<dl> 
<dt><b>options : network_name</b>: optional string</dt> 
<dd>Required. The name of the network to which the <b>l2gateway</b> port is connected. The L2 gateway, via <b>ovn-controller</b>, uses its local configuration to determine exactly how to connect to this network.</dd> 
<dt><b>options : l2gateway-chassis</b>: optional string</dt> 
<dd>Required. The chassis on which the <b>l2gateway</b> logical port should be bound to. <b>ovn-controller</b> running on the defined chassis will connect this logical port to the physical network.</dd>
</dl>

<p><i>Options for vtep ports:</i></p>
<p>These options apply when <b>type</b> is <b>vtep</b>.</p>
<dl> 
<dt><b>options : vtep-physical-switch</b>: optional string</dt> 
<dd>Required. The name of the VTEP gateway.</dd> 
<dt><b>options : vtep-logical-switch</b>: optional string</dt> 
<dd>Required. A logical switch name connected by the VTEP gateway.</dd>
</dl>

<p><i>VMI (or VIF) Options:</i></p>
<p>These options apply to logical ports with <b>type</b> having (empty string)</p>
<dl> 
<dt><b>options : requested-chassis</b>: optional string</dt> 
<dd>If set, identifies a specific chassis (by name or hostname) that is allowed to bind this port. Using this option will prevent thrashing between two chassis trying to bind the same port during a live migration. It can also prevent similar thrashing due to a mis-configuration, if a port is accidentally created on more than one chassis.</dd> 
 
<dd>If set to a comma separated list, the first entry identifies the main chassis and the rest are one or more additional chassis that are allowed to bind the same port.</dd> 
 
<dd>When multiple chassis are set for the port, and the logical switch is connected to an external network through a <b>localnet</b> port, tunneling is enforced for the port to guarantee delivery of packets directed to the port to all its locations. This has MTU implications because the network used for tunneling must have MTU larger than <b>localnet</b> for stable connectivity.</dd> 
 
<dd>If the same host co-hosts more than one controller instance (either belonging to the same or separate clusters), special attention should be given to consistently using unique chassis names used in this option. It is advised that chassis names - and not host names - are used for this option.</dd> 
<dt><b>options : requested-encap-ip</b>: optional string</dt> 
<dd>Requests the encapsulation IP address for the port binding. If set, <b>ovn-northd</b> uses this IP to select the <b>Encap</b> entry written to <b>encap</b>. This is intended for ports without a local OVS interface, e.g. remote transit switch ports in ovn-kubernetes interconnect mode.</dd> 
<dt><b>options : activation-strategy</b>: optional string</dt> 
<dd>If used with multiple chassis set in <b>requested-chassis</b>, specifies an activation strategy for all additional chassis. By default, no activation strategy is used, meaning additional port locations are immediately available for use. The option supports a comma separated list where you can combine 3 protocols, &quot;rarp&quot;, &quot;garp&quot; and &quot;na&quot;. When any of the protocols is set, the port is blocked for ingress and egress communication until a specified protocol packet is sent from a new location. The activation strategy is useful in live migration scenarios for virtual machines.</dd> 
<dt><b>options : iface-id-ver</b>: optional string</dt> 
<dd>If set, this port will be bound by <b>ovn-controller</b> only if this same key and value is configured in the <b>external_ids</b> column in the Open_vSwitch database’s <b>Interface</b> table.</dd> 
<dt><b>options : qos_min_rate</b>: optional string</dt> 
<dd>If set, indicates the minimum guaranteed rate available for data sent from this interface, in bit/s.</dd> 
<dt><b>options : qos_max_rate</b>: optional string</dt> 
<dd>If set, indicates the maximum rate for data sent from this interface, in bit/s. The traffic will be shaped according to this limit.</dd> 
<dt><b>options : qos_burst</b>: optional string</dt> 
<dd>If set, indicates the maximum burst size for data sent from this interface, in bits.</dd> 
<dt><b>options : hostname</b>: optional string</dt> 
<dd>If set, indicates the DHCPv4 option &quot;Hostname&quot; (option code 12) associated for this Logical Switch Port. If DHCPv4 is enabled for this Logical Switch Port, hostname dhcp option will be included in DHCP reply.</dd> 
<dt><b>options : force_fdb_lookup</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>This option is supported only if the Logical Switch Port is of default <b>type</b> (i.e. type set to empty_string) and also <b>addresses</b> column contains <b>unknown</b>. If set to <b>true</b>, MAC addresses (if configured) are not installed in the l2 lookup table but the MAC addresses are learnt and stored in the FDB table. The default value is <b>false</b>.</dd> 
<dt><b>options : disable_garp_rarp</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>true</b>, GARP and RARP announcements are not sent when a VIF port is created on a bridged logical switch. The default value is <b>false</b>.</dd> 
<dt><b>options : pkt_clone_type</b>: optional string, must be <b>mc_unknown</b></dt> 
<dd>If set to mc_unknown, packets going to this VIF get cloned to all unknown ports connected to the same Logical Switch.</dd> 
<dt><b>options : disable_arp_nd_rsp</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>true</b>, ARP/ND responder flows are not installed for the IP addresses configured on this logical port. Default: <b>false</b>.</dd> 
<dt><b>options : lsp_learn_fdb</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>false</b>, source MAC address is not learnt by FDB when packets are received on this port. The default value is <b>true</b>.</dd> 
<dt><b>options : receive_multicast</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>false</b>, multicast traffic is not forwarded to this port. The default value is <b>true</b>.</dd> 
<dt><b>options : is-nf</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Needs to be set to <b>true</b> for Network Function ports. These are the ports used as <b>inport</b> or <b>outport</b> in Network_Function table. The default value is <b>false</b>.</dd> 
<dt><b>options : nf-linked-port</b>: optional string</dt> 
<dd>Each row in Network_Function table refers to two logical switch ports under the columns <b>inport</b> and <b>outport</b>. The port identified as <b>inport</b> needs to have this option set to the port identified as <b>outport</b>, and vice-versa.</dd>
</dl>

<p><i>VIF Plugging Options:</i></p>
<dl> 
<dt><b>options : vif-plug-type</b>: optional string</dt> 
<dd>If set, OVN will attempt to perform plugging of this VIF. In order to get this port plugged by the OVN controller, OVN must be built with support for VIF plugging. The default behavior is for the CMS to do the VIF plugging. Each VIF plug provider have their own options namespaced by name, for example &quot;vif-plug:representor:key&quot;. Please refer to the VIF plug provider documentation located in Documentation/topics/vif-plug-providers/ for more information.</dd> 
<dt><b>options : vif-plug-mtu-request</b>: optional string</dt> 
<dd>Requested MTU for plugged interfaces. When set the OVN controller will fill the <b>mtu_request</b> column of the Open vSwitch database’s <b>Interface</b> table. This in turn will make OVS vswitchd update the MTU of the linked interface.</dd>
</dl>

<p><i>Virtual port Options:</i></p>
<p>These options apply when <b>type</b> is <b>virtual</b>.</p>
<dl> 
<dt><b>options : virtual-ip</b>: optional string</dt> 
<dd>This option represents the virtual IPv4 address.</dd> 
<dt><b>options : virtual-parents</b>: optional string</dt> 
<dd>This options represents a set of logical port names (with in the same logical switch) which can own the <b>virtual ip</b> configured in the <b>options:virtual-ip</b>. All these virtual parents should add the <b>virtual ip</b> in the <b>port_security</b> if port security addressed are enabled.</dd>
</dl>

<p><i>IP Multicast Snooping Options:</i></p>
<p>These options apply when the port is part of a logical switch which has <b>other_config</b> :mcast_snoop set to <b>true</b>.</p>
<dl> 
<dt><b>options : mcast_flood</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>true</b>, multicast packets (except reports) are unconditionally forwarded to the specific port. Default: <b>false</b>.</dd> 
<dt><b>options : mcast_flood_reports</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>true</b>, multicast reports are unconditionally forwarded to the specific port. Default: <b>false</b>.</dd>
</dl>

<p><i>Containers:</i></p>
<p>When a large number of containers are nested within a VM, it may be too expensive to dedicate a VIF to each container. OVN can use VLAN tags to support such cases. Each container is assigned a VLAN ID and each packet that passes between the hypervisor and the VM is tagged with the appropriate ID for the container. Such VLAN IDs never appear on a physical wire, even inside a tunnel, so they need not be unique except relative to a single VM on a hypervisor.</p>
<p>These columns are used for VIFs that represent nested containers using shared VIFs. For VMs and for containers that have dedicated VIFs, they are empty.</p>
<dl> 
<dt><b>parent_name</b>: optional string</dt> 
<dd>The VM interface through which the nested container sends its network traffic. This must match the <b>name</b> column for some other <b>Logical_Switch_Port</b>. Note: for performance of the OVN Southbound database conditional monitoring, unlike for regular VIFs, <b>ovn-controller</b> will register to get updates about all OVN Southbound database <b>Port_Binding</b> table records that correspond to nested container ports even if <b>external_ids:ovn-monitor-all</b> is set to <b>false</b>. See <b>ovn-controller</b>(8) for more information.</dd> 
<dt><b>tag_request</b>: optional integer, in range 0 to 4,095</dt> 
<dd>The VLAN tag in the network traffic associated with a container’s network interface. The client can request <b>ovn-northd</b> to allocate a tag that is unique within the scope of a specific parent (specified in <b>parent_name</b>) by setting a value of <b>0</b> in this column. The allocated value is written by <b>ovn-northd</b> in the <b>tag</b> column. (Note that these tags are allocated and managed locally in <b>ovn-northd</b>, so they cannot be reconstructed in the event that the database is lost.) The client can also request a specific non-zero tag and <b>ovn-northd</b> will honor it and copy that value to the <b>tag</b> column.</dd> 
 
<dd>When <b>type</b> is set to <b>localnet</b> or <b>l2gateway</b>, this can be set to indicate that the port represents a connection to a specific VLAN on a locally accessible network. The VLAN ID is used to match incoming traffic and is also added to outgoing traffic.</dd> 
<dt><b>tag</b>: optional integer, in range 1 to 4,095</dt> 
<dd>The VLAN tag allocated by <b>ovn-northd</b> based on the contents of the <b>tag_request</b> column.</dd>
</dl>

<p><i>Port State:</i></p>
<dl> 
<dt><b>up</b>: optional boolean</dt> 
<dd>This column is populated by <b>ovn-northd</b>, rather than by the CMS plugin as is most of this database. When a logical port is bound to a physical location in the OVN Southbound database <b>Binding</b> table, <b>ovn-northd</b> sets this column to <b>true</b>; otherwise, or if the port becomes unbound later, it sets it to <b>false</b>. If this column is empty, the port is not considered up. This allows the CMS to wait for a VM’s (or container’s) networking to become active before it allows the VM (or container) to start.</dd> 
 
<dd>Logical ports of router type are an exception to this rule. They are considered to be always up, that is this column is always set to <b>true</b>.</dd> 
<dt><b>enabled</b>: optional boolean</dt> 
<dd>This column is used to administratively set port state. If this column is empty or is set to <b>true</b>, the port is enabled. If this column is set to <b>false</b>, the port is disabled. A disabled port has all ingress and egress traffic dropped.</dd>
</dl>

<p><i>Addressing:</i></p>
<dl> 
<dt><b>addresses</b>: set of strings</dt> 
<dd>Addresses owned by the logical port.</dd> 
 
<dd>Each element in the set must take one of the following forms:</dd>
</dl> <dl> 
<dt><b>Ethernet address followed by zero or more IPv4 or IPv6 addresses (or both)</b></dt> 
<dd>An Ethernet address defined is owned by the logical port. Like a physical Ethernet NIC, a logical port ordinarily has a single fixed Ethernet address.</dd>
<dd>When a OVN logical switch processes a unicast Ethernet frame whose destination MAC address is in a logical port’s <b>addresses</b> column, it delivers it only to that port, as if a MAC learning process had learned that MAC address on the port.</dd> 
 
<dd>If IPv4 or IPv6 address(es) (or both) are defined, it indicates that the logical port owns the given IP addresses.</dd> 
 
<dd>If IPv4 address(es) are defined, the OVN logical switch uses this information to synthesize responses to ARP requests without traversing the physical network. The OVN logical router connected to the logical switch, if any, uses this information to avoid issuing ARP requests for logical switch ports.</dd> 
 
<dd>Note that the order here is important. The Ethernet address must be listed before the IP address(es) if defined.</dd> 
 
<dd>Examples:</dd></dl> <dl> 
<dt><b>80:fa:5b:06:72:b7</b></dt> 
<dd>This indicates that the logical port owns the above mac address.</dd> 
<dt><b>80:fa:5b:06:72:b7 10.0.0.4 20.0.0.4</b></dt> 
<dd>This indicates that the logical port owns the mac address and two IPv4 addresses.</dd> 
<dt><b>80:fa:5b:06:72:b7 fdaa:15f2:72cf:0:f816:3eff:fe20:3f41</b></dt> 
<dd>This indicates that the logical port owns the mac address and 1 IPv6 address.</dd> 
<dt><b>80:fa:5b:06:72:b7 10.0.0.4 fdaa:15f2:72cf:0:f816:3eff:fe20:3f41</b></dt> 
<dd>This indicates that the logical port owns the mac address and 1 IPv4 address and 1 IPv6 address.</dd>
</dl> <dl> 
<dt><b>unknown</b></dt> 
<dd>This indicates that the logical port has an unknown set of Ethernet addresses. When an OVN logical switch processes a unicast Ethernet frame whose destination MAC address is not in any logical port’s <b>addresses</b> column, it delivers it to the port (or ports) whose <b>addresses</b> columns include <b>unknown</b>.</dd> 
<dt><b>dynamic</b></dt> 
<dd>Use <b>dynamic</b> to make <b>ovn-northd</b> generate a globally unique MAC address, choose an unused IPv4 address with the logical port’s subnet (if <b>other_config:subnet</b> is set in the port’s <b>Logical_Switch</b>), and generate an IPv6 address from the MAC address (if <b>other_config:ipv6_prefix</b> is set in the port’s <b>Logical_Switch</b>) and store them in the port’s <b>dynamic_addresses</b> column.</dd>
<dd>Only one element containing <b>dynamic</b> may appear in <b>addresses</b>.</dd></dl>
<dl> 
<dt><b>dynamic</b> <i>ip</i></dt> 
<dd></dd> 
<dt><b>dynamic</b> <i>ipv6</i></dt> 
<dd></dd> 
<dt><b>dynamic</b> <i>ip</i> <i>ipv6</i></dt> 
<dd>These act like <b>dynamic</b> alone but specify particular IPv4 or IPv6 addresses to use. OVN IPAM will still automatically allocate the other address if configured appropriately. Example: <b>dynamic 192.168.0.1 2001::1</b>.</dd> 
<dt><i>mac</i> <b>dynamic</b></dt> 
<dd>This acts like <b>dynamic</b> alone but specifies a particular MAC address to use. OVN IPAM will still automatically allocate IPv4 or IPv6 addresses, or both, if configured appropriately. Example: <b>80:fa:5b:06:72:b7 dynamic</b></dd> 
<dt><b>router</b></dt> 
<dd>Accepted only when <b>type</b> is <b>router</b>. This indicates that the Ethernet, IPv4, and IPv6 addresses for this logical switch port should be obtained from the connected logical router port, as specified by <b>router-port</b> in <b>options</b>.</dd>
<dd>The resulting addresses are used to populate the logical switch’s destination lookup, and also for the logical switch to generate ARP and ND replies.</dd> 
 
<dd>If the connected logical router port has a distributed gateway port specified and the logical router has rules specified in <b>nat</b> with <b>external_mac</b>, then those addresses are also used to populate the switch’s destination lookup.</dd> 
 
<dd>Supported only in OVN 2.7 and later. Earlier versions required router addresses to be manually synchronized.</dd></dl> <dl> 
<dt><b>dynamic_addresses</b>: optional string</dt> 
<dd>Addresses assigned to the logical port by <b>ovn-northd</b>, if <b>dynamic</b> is specified in <b>addresses</b>. Addresses will be of the same format as those that populate the <b>addresses</b> column. Note that dynamically assigned addresses are constructed and managed locally in ovn-northd, so they cannot be reconstructed in the event that the database is lost.</dd> 
<dt><b>port_security</b>: set of strings</dt> 
<dd>This column controls the addresses from which the host attached to the logical port (``the host’’) is allowed to send packets and to which it is allowed to receive packets. If this column is empty, all addresses are permitted.</dd> 
 
<dd>Each element in the set must begin with one Ethernet address. This would restrict the host to sending packets from and receiving packets to the ethernet addresses defined in the logical port’s <b>port_security</b> column. It also restricts the inner source MAC addresses that the host may send in ARP and IPv6 Neighbor Discovery packets. The host is always allowed to receive packets to multicast and broadcast Ethernet addresses.</dd> 
 
<dd>Each element in the set may additionally contain one or more IPv4 or IPv6 addresses (or both), with optional masks. If a mask is given, it must be a CIDR mask. In addition to the restrictions described for Ethernet addresses above, such an element restricts the IPv4 or IPv6 addresses from which the host may send and to which it may receive packets to the specified addresses. A masked address, if the host part is zero, indicates that the host is allowed to use any address in the subnet; if the host part is nonzero, the mask simply indicates the size of the subnet. In addition:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>If any IPv4 address is given, the host is also allowed to receive packets to the IPv4 local broadcast address 255.255.255.255 and to IPv4 multicast addresses (224.0.0.0/4). If an IPv4 address with a mask is given, the host is also allowed to receive packets to the broadcast address in that specified subnet.</dd>
<dd>If any IPv4 address is given, the host is additionally restricted to sending ARP packets with the specified source IPv4 address. (RARP is not restricted.)</dd></dl>
<dl> 
<dt>•</dt> 
<dd>If any IPv6 address is given, the host is also allowed to receive packets to IPv6 multicast addresses (ff00::/8).</dd>
<dd>If any IPv6 address is given, the host is additionally restricted to sending IPv6 Neighbor Discovery Solicitation or Advertisement packets with the specified source address or, for solicitations, the unspecified address.</dd><dd>If an element includes an IPv4 address, but no IPv6 addresses, then IPv6 traffic is not allowed. If an element includes an IPv6 address, but no IPv4 address, then IPv4 and ARP traffic is not allowed.</dd> 
 
<dd>This column uses the same lexical syntax as the <b>match</b> column in the OVN Southbound database’s <b>Pipeline</b> table. Multiple addresses within an element may be space or comma separated.</dd> 
 
<dd>Each element in the set also supports the special prefix &quot;VRRPv3&quot; that allows specification of single physical MAC and multiple VRRPv3 MAC addresses. As for non VRRPv3 entries, multiple IP addresses can be associated with the specified MACs. &quot;VRRPv3&quot; with a single physical MAC translates to allowing traffic for the whole &quot;VRRPv3&quot; range of MACs. See more in the examples. When the port security configuration entry contains the VRRPv3 label, the behavior for physical MAC (the first specified) is different. The installed flows will allow traffic from/to VRRP MACs + IPs. The physical MAC is there to properly allow ARP/ND with given VRRP MACs. To allow traffic that is not related to virtual router, e.g., IP traffic with a physical MAC as a source, a regular port security entry should be added separately.</dd> 
 
<dd>This column is provided as a convenience to cloud management systems, but all of the features that it implements can be implemented as ACLs using the <b>ACL</b> table.</dd> 
 
<dd>Examples:</dd></dl> <dl> 
<dt><b>80:fa:5b:06:72:b7</b></dt> 
<dd>The host may send traffic from and receive traffic to the specified MAC address, and to receive traffic to Ethernet multicast and broadcast addresses, but not otherwise. The host may not send ARP or IPv6 Neighbor Discovery packets with inner source Ethernet addresses other than the one specified.</dd> 
<dt><b>80:fa:5b:06:72:b7 192.168.1.10/24</b></dt> 
<dd>This adds further restrictions to the first example. The host may send IPv4 packets from or receive IPv4 packets to only 192.168.1.10, except that it may also receive IPv4 packets to 192.168.1.255 (based on the subnet mask), 255.255.255.255, and any address in 224.0.0.0/4. The host may not send ARPs with a source Ethernet address other than 80:fa:5b:06:72:b7 or source IPv4 address other than 192.168.1.10. The host may not send or receive any IPv6 (including IPv6 Neighbor Discovery) traffic.</dd> 
<dt><b>&quot;80:fa:5b:12:42:ba&quot;, &quot;80:fa:5b:06:72:b7 192.168.1.10/24&quot;</b></dt> 
<dd>The host may send traffic from and receive traffic to the specified MAC addresses, and to receive traffic to Ethernet multicast and broadcast addresses, but not otherwise. With MAC 80:fa:5b:12:42:ba, the host may send traffic from and receive traffic to any L3 address. With MAC 80:fa:5b:06:72:b7, the host may send IPv4 packets from or receive IPv4 packets to only 192.168.1.10, except that it may also receive IPv4 packets to 192.168.1.255 (based on the subnet mask), 255.255.255.255, and any address in 224.0.0.0/4. The host may not send or receive any IPv6 (including IPv6 Neighbor Discovery) traffic.</dd> 
<dt><b>&quot;VRRPv3 &lt;PHYSICAL_MAC&gt;&quot;</b></dt> 
<dd>The host may send ARP/ND packets with physical MAC as a source and any of the VRRPv3 MACs as inner SHA/TLL/SLL - 00:00:5e:00:01:00/40 for IPv4 and 00:00:5e:00:02:00/40 for IPv6. It may also send or receive any traffic with any of VRRPv3 MAC addresses as a source or destination. But not with the physical MAC address.</dd> 
<dt><b>&quot;VRRPv3 &lt;PHYSICAL_MAC&gt;</b> <b>&lt;VRRPV3_MACv4_1&gt;/[&lt;MASK1&gt;]</b> <b>&lt;VRRPV3_MACv4_N&gt;</b> <b>&lt;VRRPV3_MACv6_1&gt;/[&lt;MASK2&gt;]</b> <b>&lt;VRRPV3_MACv6_N&gt;&quot;</b></dt> 
<dd>Same as the previous example, but allowed VRRPv3 MAC addresses are limited to the specified ones. The specified VRRPv3 MAC addresses must have a correct prefix - 00:00:5e:00:01 for IPv4 and 00:00:5e:00:02 for IPv6. VRRPv3 MACs can be provided with a mask with a prefix between /40 and /48.</dd> 
<dt><b>&quot;VRRPv3 &lt;PHYSICAL_MAC&gt;</b> <b>&lt;VRRPV3_MACv4_1&gt;/[&lt;MASK1&gt;]</b> <b>&lt;VRRPV3_MACv4_N&gt;</b> <b>&lt;VRRPV3_MACv6_1&gt;/[&lt;MASK2&gt;]</b> <b>&lt;VRRPV3_MACv6_N&gt;</b> <b>&lt;VRRPV3_IPv4_1&gt;/[&lt;MASK1&gt;]</b> <b>&lt;VRRPV3_IPv4_N&gt;</b> <b>&lt;VRRPV3_IPv6_1&gt;/[&lt;MASK2&gt;]</b> <b>&lt;VRRPV3_IPv6_N&gt;&quot;</b></dt> 
<dd>The same as the previous example, but the provided IP addresses further restrict the inner IP for ARP/ND. As well as IP/IPv6 traffic to/from given VRRPv3 MACs. The IP address format is the same as for the regular port security entry.</dd>
</dl> <dl> 
<dt><b>peer</b>: optional string</dt> 
<dd>For a switch port used to connect two logical switches, this identifies the other switch port in the pair by <b>name</b>.</dd> 
 
<dd>For a switch port attached to a logical router, this column is empty.</dd>
</dl>

<p><i>DHCP:</i></p>
<dl> 
<dt><b>dhcpv4_options</b>: optional weak reference to <b>DHCP_Options</b></dt> 
<dd>This column defines the DHCPv4 Options to be included by the <b>ovn-controller</b> when it replies to the DHCPv4 requests. Please see the <b>DHCP_Options</b> table.</dd> 
<dt><b>dhcpv6_options</b>: optional weak reference to <b>DHCP_Options</b></dt> 
<dd>This column defines the DHCPv6 Options to be included by the <b>ovn-controller</b> when it replies to the DHCPv6 requests. Please see the <b>DHCP_Options</b> table.</dd> 
<dt><b>mirror_rules</b>: set of weak reference to <b>Mirror</b>s</dt> 
<dd>Mirror rules that apply to logical switch port which is the source. Please see the <b>Mirror</b> table.</dd> 
<dt><b>health_checks</b>: set of <b>Logical_Switch_Port_Health_Check</b>s</dt> 
<dd>Health checks configuration for this logical switch port. Please see the <b>Logical_Switch_Port_Health_Check</b> table.</dd> 
<dt><b>ha_chassis_group</b>: optional <b>HA_Chassis_Group</b></dt> 
<dd>References a row in the OVN Northbound database’s <b>HA_Chassis_Group</b> table. It indicates the HA chassis group to use if the <b>type</b> is set to <b>external</b>. If <b>type</b> is not <b>external</b>, this column is ignored.</dd>
</dl>

<p><i>Naming:</i></p>
<dl> 
<dt><b>external_ids : neutron:port_name</b>: optional string</dt> 
<dd>This column gives an optional human-friendly name for the port. This name has no special meaning or purpose other than to provide convenience for human interaction with the northbound database.</dd> 
 
<dd>Neutron copies this from its own port object’s name. (Neutron ports do are not assigned human-friendly names by default, so it will often be empty.)</dd>
</dl>

<p><i>Tunnel Key:</i></p>
<dl> 
<dt><b>options : requested-tnl-key</b>: optional string, containing an integer, in range 1 to 32,767</dt> 
<dd>Configures the port binding tunnel key for the port. Usually this is not needed because <b>ovn-northd</b> will assign an unique key for each port by itself. However, if it is configured, <b>ovn-northd</b> honors the configured value. The typical use case is for interconnection: the tunnel keys for ports on transit switches need to be unique globally, so they are maintained in the global <b>OVN_IC_Southbound</b> database, and <b>ovn-ic</b> simply syncs the value from <b>OVN_IC_Southbound</b> through this config.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd> 
 
<dd>The <b>ovn-northd</b> program copies all these pairs into the <b>external_ids</b> column of the <b>Port_Binding</b> table in <b>OVN_Southbound</b> database.</dd>
</dl> <h2>Logical_Switch_Port_Health_Check TABLE</h2>
<p>Each row represents health check configuration for logical switch port. Health checks are used to monitor reachability and health of backend endpoints associated with logical switch port. Health check can be configured to use different protocols (TCP, UDP, or ICMP) to verify availability of target IP addresses.</p> <h3>Summary:</h3>
<dl> 
<dt><b>protocol</b></dt> 
<dd>string, one of <b>icmp</b>, <b>tcp</b>, or <b>udp</b></dd> 
<dt><b>src_ip</b></dt> 
<dd>string</dd> 
<dt><b>port</b></dt> 
<dd>integer, in range 0 to 65,535</dd> 
<dt><b>address</b></dt> 
<dd>string</dd> 
<dt><b>status</b></dt> 
<dd>optional string, one of <b>error</b>, <b>offline</b>, or <b>online</b></dd> 
<dt><b>options : interval</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>options : timeout</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>options : success_count</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>options : failure_count</b></dt> 
<dd>optional string, containing an integer</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>protocol</b>: string, one of <b>icmp</b>, <b>tcp</b>, or <b>udp</b></dt> 
<dd>Valid protocols are <b>tcp</b>, <b>udp</b>, or <b>icmp</b>. For <b>tcp</b> and <b>udp</b> protocols - destination port must be specified.</dd> 
<dt><b>src_ip</b>: string</dt> 
<dd>Source IP address used when sending health check probes.</dd> 
<dt><b>port</b>: integer, in range 0 to 65,535</dt> 
<dd>Destination port number for TCP and UDP health checks.</dd> 
<dt><b>address</b>: string</dt> 
<dd>IP address to monitor for the health check.</dd> 
<dt><b>status</b>: optional string, one of <b>error</b>, <b>offline</b>, or <b>online</b></dt> 
<dd>Health status synchronized from the <b>status</b> field of corresponding service monitor in the SBDB. This status indicates the current availability of logical switch port for the CMS to determine service virtual machine health and make routing or failover decisions.</dd> 
<dt><b>options : interval</b>: optional string, containing an integer</dt> 
<dd>The interval, in seconds, between service monitor checks.</dd> 
<dt><b>options : timeout</b>: optional string, containing an integer</dt> 
<dd>The time, in seconds, after which the service monitor check times out.</dd> 
<dt><b>options : success_count</b>: optional string, containing an integer</dt> 
<dd>The number of successful checks after which the service is considered <b>online</b>.</dd> 
<dt><b>options : failure_count</b>: optional string, containing an integer</dt> 
<dd>The number of failure checks after which the service is considered <b>offline</b>.</dd>
</dl> <h2>Forwarding_Group TABLE</h2>
<p>Each row represents one forwarding group.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string</dd> 
<dt><b>vip</b></dt> 
<dd>string</dd> 
<dt><b>vmac</b></dt> 
<dd>string</dd> 
<dt><b>liveness</b></dt> 
<dd>boolean</dd> 
<dt><b>child_port</b></dt> 
<dd>set of 1 or more strings</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string</dt> 
<dd>A name for the forwarding group. This name has no special meaning or purpose other than to provide convenience for human interaction with the ovn-nb database.</dd> 
<dt><b>vip</b>: string</dt> 
<dd>The virtual IP address assigned to the forwarding group. It will respond with vmac when an ARP request is sent for vip.</dd> 
<dt><b>vmac</b>: string</dt> 
<dd>The virtual MAC address assigned to the forwarding group.</dd> 
<dt><b>liveness</b>: boolean</dt> 
<dd>If set to <b>true</b>, liveness is enabled for child ports otherwise it is disabled.</dd> 
<dt><b>child_port</b>: set of 1 or more strings</dt> 
<dd>List of child ports in the forwarding group.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Address_Set TABLE</h2>
<p>Each row in this table represents a named set of addresses. An address set may contain Ethernet, IPv4, or IPv6 addresses with optional bitwise or CIDR masks. Address set may ultimately be used in ACLs to compare against fields such as <b>ip4.src</b> or <b>ip6.src</b>. A single address set must contain addresses of the same type. As an example, the following would create an address set with three IP addresses:</p>

<pre><b></b>
<b>      ovn-nbctl create Address_Set name=set1 addresses=’10.0.0.1 10.0.0.2 10.0.0.3’</b>
<b>    </b></pre>
<p>Address sets may be used in the <b>match</b> column of the <b>ACL</b> table. For syntax information, see the details of the expression language used for the <b>match</b> column in the <b>Logical_Flow</b> table of the <b>OVN_Southbound</b> database.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>addresses</b></dt> 
<dd>set of strings</dd> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>options : ic-adv</b></dt> 
<dd>optional string</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>A name for the address set. Names are ASCII and must match <b>[a-zA-Z_.][a-zA-Z_.0-9]*</b>.</dd> 
<dt><b>addresses</b>: set of strings</dt> 
<dd>The set of addresses in string form.</dd> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>This column provides general key/value settings. The supported options are described individually below.</dd> 
<dt><b>options : ic-adv</b>: optional string</dt> 
<dd>A boolean value that enables advertisement of this Address_Set to the global OVN_IC_Southbound database. Default is <b>false</b>.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Port_Group TABLE</h2>
<p>Each row in this table represents a named group of logical switch ports.</p>
<p>Port groups may be used in the <b>match</b> column of the <b>ACL</b> table. For syntax information, see the details of the expression language used for the <b>match</b> column in the <b>Logical_Flow</b> table of the <b>OVN_Southbound</b> database.</p>
<p>For each port group, there are two address sets generated to the <b>Address_Set</b> table of the <b>OVN_Southbound</b> database, containing the IP addresses of the group of ports, one for IPv4, and the other for IPv6, with <b>name</b> being the <b>name</b> of the <b>Port_Group</b> followed by a suffix <b>_ip4</b> for IPv4 and <b>_ip6</b> for IPv6. The generated address sets can be used in the same way as regular address sets in the <b>match</b> column of the <b>ACL</b> table. For syntax information, see the details of the expression language used for the <b>match</b> column in the <b>Logical_Flow</b> table of the <b>OVN_Southbound</b> database.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>ports</b></dt> 
<dd>set of weak reference to <b>Logical_Switch_Port</b>s</dd> 
<dt><b>acls</b></dt> 
<dd>set of <b>ACL</b>s</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>A name for the port group. Names are ASCII and must match <b>[a-zA-Z_.][a-zA-Z_.0-9]*</b>.</dd> 
<dt><b>ports</b>: set of weak reference to <b>Logical_Switch_Port</b>s</dt> 
<dd>The logical switch ports belonging to the group in uuids.</dd> 
<dt><b>acls</b>: set of <b>ACL</b>s</dt> 
<dd>Access control rules that apply to the port group. Applying an ACL to a port group has the same effect as applying the ACL to all logical lswitches that the ports of the port group belong to.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Load_Balancer TABLE</h2>
<p>Each row represents one load balancer.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string</dd> 
<dt><b>vips</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>protocol</b></dt> 
<dd>optional string, one of <b>sctp</b>, <b>tcp</b>, or <b>udp</b></dd> 
<dt><i>Health Checks:</i></dt> 

</dl>
<dl> 
<dt><b>health_check</b></dt> 
<dd>set of <b>Load_Balancer_Health_Check</b>s</dd> 
<dt><b>ip_port_mappings</b></dt> 
<dd>map of string-string pairs</dd>
</dl><dl> 
<dt><b>selection_fields</b></dt> 
<dd>set of strings, one of <b>eth_dst</b>, <b>eth_src</b>, <b>ip_dst</b>, <b>ip_src</b>, <b>ipv6_dst</b>, <b>ipv6_src</b>, <b>tp_dst</b>, or <b>tp_src</b></dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl><dl> 
<dt><i>Load_Balancer options:</i></dt> 

</dl>
<dl> 
<dt><b>options : reject</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : hairpin_snat_ip</b></dt> 
<dd>optional string</dd> 
<dt><b>options : skip_snat</b></dt> 
<dd>optional string</dd> 
<dt><b>options : add_route</b></dt> 
<dd>optional string</dd> 
<dt><b>options : neighbor_responder</b></dt> 
<dd>optional string</dd> 
<dt><b>options : template</b></dt> 
<dd>optional string</dd> 
<dt><b>options : address-family</b></dt> 
<dd>optional string</dd> 
<dt><b>options : affinity_timeout</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ct_flush</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : use_stateless_nat</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : distributed</b></dt> 
<dd>optional string</dd> 
<dt><b>options : event</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : dynamic-routing-advertise</b></dt> 
<dd>optional string</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string</dt> 
<dd>A name for the load balancer. This name has no special meaning or purpose other than to provide convenience for human interaction with the ovn-nb database.</dd> 
<dt><b>vips</b>: map of string-string pairs</dt> 
<dd>A map of virtual IP addresses (and an optional port number with <b>:</b> as a separator) associated with this load balancer and their corresponding endpoint IP addresses (and optional port numbers with <b>:</b> as separators) separated by commas. If the destination IP address (and port number) of a packet leaving a container or a VM matches the virtual IP address (and port number) provided here as a key, then OVN will statefully replace the destination IP address by one of the provided IP address (and port number) in this map as a value. IPv4 and IPv6 addresses are supported for load balancing; however a VIP of one address family may not be mapped to a destination IP address of a different family. If specifying an IPv6 address with a port, the address portion must be enclosed in square brackets. Examples for keys are &quot;192.168.1.4&quot; and &quot;[fd0f::1]:8800&quot;. Examples for value are &quot;10.0.0.1, 10.0.0.2&quot; and &quot;20.0.0.10:8800, 20.0.0.11:8800&quot;.</dd> 
 
<dd>When the <b>Load_Balancer</b> is added to the <b>logical_switch</b>, the VIP has to be in a different subnet than the one used for the <b>logical_switch</b>. Since VIP is in a different subnet, you should connect your logical switch to either a OVN logical router or a real router (this is because the client can now send a packet with VIP as the destination IP address and router’s mac address as the destination MAC address).</dd> 
<dt><b>protocol</b>: optional string, one of <b>sctp</b>, <b>tcp</b>, or <b>udp</b></dt> 
<dd>Valid protocols are <b>tcp</b>, <b>udp</b>, or <b>sctp</b>. This column is useful when a port number is provided as part of the <b>vips</b> column. If this column is empty and a port number is provided as part of <b>vips</b> column, OVN assumes the protocol to be <b>tcp</b>.</dd>
</dl>

<p><i>Health Checks:</i></p>
<p>OVN supports health checks for load balancer endpoints. When health checks are enabled, the load balancer uses only healthy endpoints.</p>
<p>Suppose that <b>vips</b> contains a key-value pair <b>10.0.0.10:80</b>=<b>10.0.0.4:8080,20.0.0.4:8080</b>. To enable health checks for this virtual’s endpoints, add two key-value pairs to <b>ip_port_mappings</b>, with keys <b>10.0.0.4</b> and <b>20.0.0.4</b>, and add to <b>health_check</b> a reference to a <b>Load_Balancer_Health_Check</b> row whose <b>vip</b> is set to <b>10.0.0.10</b>. The same approach can be used for IPv6 as well.</p>
<dl> 
<dt><b>health_check</b>: set of <b>Load_Balancer_Health_Check</b>s</dt> 
<dd>Load balancer health checks associated with this load balancer.</dd> 
<dt><b>ip_port_mappings</b>: map of string-string pairs</dt> 
<dd>Maps from endpoint IP to a colon-separated pair of logical port name and source IP, e.g. <b></b><i>port_name</i><b>:</b><i>source_ip</i><b></b> for IPv4. Health checks are sent to this port with the specified source IP. For IPv6 square brackets must be used around IP address, e.g: <b></b><i>port_name</i><b>:</b><i>[source_ip]</i><b></b>. The source IP must be from the subnet of the monitored endpoint. It can be either an unused IP from the subnet, or an IP of one of the Logical Router Ports connected to the same switch. Remote endpoint: Specify :target_zone_name at the end of the above syntax to create remote health checks in a specific zone. For distributed load balancers - ip_port_mappings is required. In the absence of health checks - source_ip is optional.</dd> 
 
<dd>For example, in the example above, IP to port mappings might be defined as <b>10.0.0.4</b>=<b>sw0-p1:10.0.0.2</b> and <b>20.0.0.4</b>=<b>sw1-p1:20.0.0.2</b>, if the values given were suitable ports and IP addresses. And remote endpoint: <b>10.0.0.4</b>=<b>sw0-p1:10.0.0.2</b>:az1, where <b>sw0-p1</b> - logical port in <b>az1</b>.</dd> 
 
<dd>For IPv6 IP to port mappings might be defined as <b>[2001::1]</b>=<b>sw0-p1:[2002::1]</b>. Remote endpoint: same as for IP.</dd> 
<dt><b>selection_fields</b>: set of strings, one of <b>eth_dst</b>, <b>eth_src</b>, <b>ip_dst</b>, <b>ip_src</b>, <b>ipv6_dst</b>, <b>ipv6_src</b>, <b>tp_dst</b>, or <b>tp_src</b></dt> 
<dd>OVN native load balancers are supported using the OpenFlow groups of type <b>select</b>. OVS supports two selection methods: <b>dp_hash</b> and <b>hash (with optional fields</b> <b>specified)</b> in selecting the buckets of a group. Please see the OVS documentation (man ovs-ofctl) for more details on the selection methods. Each endpoint IP (and port if set) is mapped to a bucket in the group flow.</dd> 
 
<dd>CMS can choose the <b>hash</b> selection method by setting the selection fields in this column. <b>ovs-vswitchd</b> uses the specified fields in generating the hash.</dd> 
 
<dd>Example: <b>{ip_proto,ip_src,ip_dst}</b> for a 3-tuple match. Example: <b>{ip_proto,ipv6_src,ipv6_dst}</b> for an IPv6 match. Example: <b>{ip_proto,ip_src,ip_dst,tp_src,tp_dst}</b>. Example: <b>{ip_src,ip_dst,ipv6_src,ipv6_dst,tp_src,tp_dst}</b>.</dd> 
 
<dd><b>dp_hash</b> selection method uses the assistance of datapath to calculate the hash and it is expected to be faster than <b>hash</b> selection method. So CMS should take this into consideration before using the <b>hash</b> method. Please consult the OVS documentation and OVS sources for the implementation details.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl>

<p><i>Load_Balancer options:</i></p>
<dl> 
<dt><b>options : reject</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If the load balancer is created with <b>--reject</b> option and it has no active backends, a TCP reset segment (for tcp) or an ICMP port unreachable packet (for all other kind of traffic) will be sent whenever an incoming packet is received for this load-balancer. Please note using <b>--reject</b> option will disable empty_lb SB controller event for this load balancer.</dd> 
<dt><b>options : hairpin_snat_ip</b>: optional string</dt> 
<dd>IP to be used as source IP for packets that have been hair-pinned after load balancing. The default behavior when the option is not set is to use the load balancer VIP as source IP. This option may have exactly one IPv4 and/or one IPv6 address on it, separated by a space character.</dd> 
<dt><b>options : skip_snat</b>: optional string</dt> 
<dd>If the load balancing rule is configured with <b>skip_snat</b> option, the option lb_force_snat_ip configured for the logical router that references this load balancer will not be applied for this load balancer.</dd> 
<dt><b>options : add_route</b>: optional string</dt> 
<dd>If set to <b>true</b>, then neighbor routers will have logical flows added that will allow for routing to the VIP IP. It also will have ARP resolution logical flows added. By setting this option, it means there is no reason to create a <b>Logical_Router_Static_Route</b> from neighbor routers to this NAT address. It also means that no ARP request is required for neighbor routers to learn the IP-MAC mapping for this VIP IP. For more information about what flows are added for IP routes, please see the <b>ovn-northd</b> manpage section on IP Routing.</dd> 
<dt><b>options : neighbor_responder</b>: optional string</dt> 
<dd>If set to <b>all</b>, then routers on which the load balancer is applied reply to ARP/neighbor discovery requests for all VIPs of the load balancer. If set to <b>reachable</b>, then routers on which the load balancer is applied reply to ARP/neighbor discovery requests only for VIPs that are part of a router’s subnet. If set to <b>none</b>, then routers on which the load balancer is applied never reply to ARP/neighbor discovery requests for any of the load balancer VIPs. Load balancers with <b>options:template=true</b> do not support <b>reachable</b> as a valid mode. The default value of this option, if not specified, is <b>reachable</b> for regular load balancers and <b>none</b> for template load balancers.</dd> 
<dt><b>options : template</b>: optional string</dt> 
<dd>Option to be set to <b>true</b>, if the load balancer is a template. The load balancer VIPs and backends must be using <b>Chassis_Template_Var</b> in their definitions.</dd> 
 
<dd>Load balancer template VIP supported formats are:</dd> 
 
<dd> <pre><b></b>
<b>^VIP_VAR[:^PORT_VAR|:port]</b>
<b>        </b></pre> </dd> 
 
<dd>where <b>VIP_VAR</b> and <b>PORT_VAR</b> are keys of the <b>Chassis_Template_Var</b> <b>variables</b> records.</dd> 
 
<dd>Note: The VIP and PORT cannot be combined into a single template variable. For example, a <b>Chassis_Template_Var</b> variable expanding to <b>10.0.0.1:8080</b> is not valid if used as VIP.</dd> 
 
<dd>Load balancer template backend supported formats are:</dd> 
 
<dd> <pre><b></b>
<b>^BACKEND_VAR1[:^PORT_VAR1|:port],^BACKEND_VAR2[:^PORT_VAR2|:port]</b>
<b></b>
<b>or</b>
<b></b>
<b>^BACKENDS_VAR1,^BACKENDS_VAR2</b>
<b>        </b></pre> </dd> 
 
<dd>where <b>BACKEND_VAR1</b>, <b>PORT_VAR1</b>, <b>BACKEND_VAR2</b>, <b>PORT_VAR2</b>, <b>BACKENDS_VAR1</b> and <b>BACKENDS_VAR2</b> are keys of the <b>Chassis_Template_Var</b> <b>variables</b> records.</dd> 
 
<dd>In the above examples, square brackets are only used to indicate choosing between the enclosed options. But when adding to <b>Chassis_Template_Var</b> <b>variables</b> backend IPv6 addresses must be enclosed in []. VIPs must not be enclosed in []. For example: <b></b> <b>lbvip=&quot;3001::10&quot;,lbport=12010,lbback=&quot;[2001::1]&quot;,</b> <b>ip6_back=&quot;[2001::1]:12010&quot;</b> <b></b></dd> 
<dt><b>options : address-family</b>: optional string</dt> 
<dd>Address family used by the load balancer. Supported values are <b>ipv4</b> and <b>ipv6</b>. The address-family is only used for load balancers with <b>options:template=true</b>. For explicit load balancers, setting the address-family has no effect.</dd> 
<dt><b>options : affinity_timeout</b>: optional string</dt> 
<dd>If the CMS provides a positive value (in seconds) for <b>affinity_timeout</b>, OVN will dnat connections received from the same client to this lb to the same backend if received in the affinity timeslot. Max supported affinity_timeout is 65535 seconds.</dd> 
<dt><b>options : ct_flush</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>The value indicates whether ovn-controller should flush CT entries that are related to this LB. The flush happens if the LB is removed, any of the backends is updated/removed or the LB is not considered local anymore by the ovn-controller. This option is set to <b>false</b> by default.</dd> 
<dt><b>options : use_stateless_nat</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If the load balancer is configured with <b>use_stateless_nat</b> option to <b>true</b>, the logical router that references this load balancer will use Stateless NAT rules when the logical router has multiple distributed gateway ports(DGP). Otherwise, the outbound traffic may be dropped in scenarios where we have different chassis for each DGP. This option is set to <b>false</b> by default.</dd> 
<dt><b>options : distributed</b>: optional string</dt> 
<dd>Option enables distributed load balancing across compute nodes, ensuring traffic is always routed to local backends, eliminating east-west traffic between nodes. Required configuration: <b>ip_port_mappings</b>. NOTE: The addressing of the underlay network must not overlap with the addressing of Load Balancer VIP. If the Load Balancer is attached to a router that is directly connected to the underlay network and the VIP belongs to the same subnet as used on the underlay network, the traffic won’t be spread across all chassis. Instead, it will be concentrated only on the chassis that hosts the Distributed Gateway Port of the router.</dd> 
<dt><b>options : event</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>true</b> and the load balancer has no active backends, whenever a packet matches a VIP on this load balancer, an <b>empty_lb_backends</b> event is reported in the <b>Controller_Event</b> table in the OVN Southbound database. This is the per-load-balancer replacement for the deprecated global <b>controller_event</b> option in the <b>NB_Global</b> table. It is possible to associate a meter named <b>event-elb</b> to rate-limit these events. The default value is <b>false</b>. If both <b>event</b> and <b>reject</b> are set, <b>reject</b> takes precedence and no event is generated.</dd> 
<dt><b>options : dynamic-routing-advertise</b>: optional string</dt> 
<dd>If the CMS sets <b>options:dynamic-routing-redistribute</b> to <b>lb</b>, this parameter is used by the CMS to enable/disable the advertisement of the current LB Service IP via the <b>Advertised_Route</b> table. Default: <b>true</b>.</dd>
</dl> <h2>Load_Balancer_Group TABLE</h2>
<p>Each row represents a logical grouping of load balancers. It is up to the CMS to decide the criteria on which load balancers are grouped together. To simplify configuration and to optimize its processing load balancers that must be associated to the same set of logical switches and/or logical routers should be grouped together.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>load_balancer</b></dt> 
<dd>set of weak reference to <b>Load_Balancer</b>s</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>A name for the load balancer group. This name has no special meaning or purpose other than to provide convenience for human interaction with the ovn-nb database.</dd> 
<dt><b>load_balancer</b>: set of weak reference to <b>Load_Balancer</b>s</dt> 
<dd>A set of load balancers.</dd>
</dl> <h2>Load_Balancer_Health_Check TABLE</h2>
<p>Each row represents one load balancer health check.</p> <h3>Summary:</h3>
<dl> 
<dt><b>vip</b></dt> 
<dd>string</dd> 
<dt><i>Health check options:</i></dt> 

</dl>
<dl> 
<dt><b>options : interval</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>options : timeout</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>options : success_count</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>options : failure_count</b></dt> 
<dd>optional string, containing an integer</dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>vip</b>: string</dt> 
<dd><b>vip</b> whose endpoints should be monitored for health check.</dd>
</dl>

<p><i>Health check options:</i></p>
<dl> 
<dt><b>options : interval</b>: optional string, containing an integer</dt> 
<dd>The interval, in seconds, between health checks.</dd> 
<dt><b>options : timeout</b>: optional string, containing an integer</dt> 
<dd>The time, in seconds, after which a health check times out.</dd> 
<dt><b>options : success_count</b>: optional string, containing an integer</dt> 
<dd>The number of successful checks after which the endpoint is considered online.</dd> 
<dt><b>options : failure_count</b>: optional string, containing an integer</dt> 
<dd>The number of failure checks after which the endpoint is considered offline.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>ACL TABLE</h2>
<p>Each row in this table represents one ACL rule for a logical switch or a port group that points to it through its <b>acls</b> column. The <b>action</b> column for the highest-<b>priority</b> matching row in this table determines a packet’s treatment. If no row matches, packets are allowed by default. (Default-deny treatment is possible: add a rule with <b>priority</b> 0, <b>1</b> as <b>match</b>, and <b>deny</b> as <b>action</b>.)</p> <h3>Summary:</h3>
<dl> 
<dt><b>label</b></dt> 
<dd>integer, in range 0 to 4,294,967,295</dd> 
<dt><b>priority</b></dt> 
<dd>integer, in range 0 to 32,767</dd> 
<dt><b>direction</b></dt> 
<dd>string, either <b>from-lport</b> or <b>to-lport</b></dd> 
<dt><b>match</b></dt> 
<dd>string</dd> 
<dt><b>action</b></dt> 
<dd>string, one of <b>allow-related</b>, <b>allow-stateless</b>, <b>allow</b>, <b>drop</b>, <b>pass</b>, or <b>reject</b></dd> 
<dt><b>tier</b></dt> 
<dd>integer, in range 0 to 3</dd> 
<dt><b>network_function_group</b></dt> 
<dd>optional <b>Network_Function_Group</b></dd> 
<dt><i>options:</i></dt> 

</dl>
<dl> 
<dt><b>options : apply-after-lb</b></dt> 
<dd>optional string</dd> 
<dt><b>options : persist-established</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Logging:</i></dt> 

</dl>
<dl> 
<dt><b>log</b></dt> 
<dd>boolean</dd> 
<dt><b>name</b></dt> 
<dd>optional string, at most 63 characters long</dd> 
<dt><b>severity</b></dt> 
<dd>optional string, one of <b>alert</b>, <b>debug</b>, <b>info</b>, <b>notice</b>, or <b>warning</b></dd> 
<dt><b>meter</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><b>sample_new</b></dt> 
<dd>optional <b>Sample</b></dd> 
<dt><b>sample_est</b></dt> 
<dd>optional <b>Sample</b></dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><i>ACL configuration options:</i></dt> 

</dl>
<dl> 
<dt><b>options : log-related</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>label</b>: integer, in range 0 to 4,294,967,295</dt> 
<dd>Associates an identifier with the ACL. The same value will be written to corresponding connection tracker entry. The value should be a valid 32-bit unsigned integer. This value can help in debugging from connection tracker side. For example, through this &quot;label&quot; we can backtrack to the ACL rule which is causing a &quot;leaked&quot; connection. Connection tracker entries are created only for allowed connections so the label is valid only for allow and allow-related actions.</dd> 
 
<dd>Note: if an ACL has both sampling enabled and a label associated to it then the label value overrides the observation point ID defined in the <b>sample_new</b> or <b>sample_est</b> configuration.</dd> 
<dt><b>priority</b>: integer, in range 0 to 32,767</dt> 
<dd>The ACL rule’s priority. Rules with numerically higher priority take precedence over those with lower. If two ACL rules with the same priority both match, then the one actually applied to a packet is undefined.</dd> 
 
<dd>Return traffic from an <b>allow-related</b> flow is always allowed and cannot be changed through an ACL.</dd> 
 
<dd><b>allow-stateless</b> flows always take precedence before stateful ACLs, regardless of their priority. (Both <b>allow</b> and <b>allow-related</b> ACLs can be stateful.)</dd> 
<dt><b>direction</b>: string, either <b>from-lport</b> or <b>to-lport</b></dt> 
<dd>Direction of the traffic to which this rule should apply:</dd>
</dl> <ul> <li><b>from-lport</b>: Used to implement filters on traffic arriving from a logical port. These rules are applied to the logical switch’s ingress pipeline.</li> <li><b>to-lport</b>: Used to implement filters on traffic forwarded to a logical port. These rules are applied to the logical switch’s egress pipeline.</li>
</ul> <dl> 
<dt><b>match</b>: string</dt> 
<dd>The packets that the ACL should match, in the same expression language used for the <b>match</b> column in the OVN Southbound database’s <b>Logical_Flow</b> table. The <b>outport</b> logical port is only available in the <b>to-lport</b> direction (the <b>inport</b> is available in both directions).</dd> 
 
<dd>By default all traffic is allowed. When writing a more restrictive policy, it is important to remember to allow flows such as ARP and IPv6 neighbor discovery packets.</dd> 
 
<dd>Note that you can not create an ACL matching on a port with type=router or type=localnet.</dd> 
<dt><b>action</b>: string, one of <b>allow-related</b>, <b>allow-stateless</b>, <b>allow</b>, <b>drop</b>, <b>pass</b>, or <b>reject</b></dt> 
<dd>The action to take when the ACL rule matches:</dd>
</dl> <ul> <li><b>allow-stateless</b>: Always forward the packet in stateless manner, omitting connection tracking mechanism, regardless of other rules defined for the switch. May require defining additional rules for inbound replies. For example, if you define a rule to allow outgoing TCP traffic directed to an IP address, then you probably also want to define another rule to allow incoming TCP traffic coming from this same IP address. In addition, traffic that matches stateless ACLs will bypass load-balancer DNAT/un-DNAT processing. Stateful ACLs should be used instead if the traffic is supposed to be load-balanced.</li> <li><b>allow</b>: Forward the packet. It will also send the packets through connection tracking when <b>allow-related</b> rules exist on the logical switch. Otherwise, it’s equivalent to <b>allow-stateless</b>.</li> <li><b>allow-related</b>: Forward the packet and related traffic (e.g. inbound replies to an outbound connection).</li> <li><b>drop</b>: Silently drop the packet.</li> <li><b>reject</b>: Drop the packet, replying with a RST for TCP or ICMPv4/ICMPv6 unreachable message for other IPv4/IPv6-based protocols.</li> <li><b>pass</b>: Pass to the next ACL tier. If using multiple ACL tiers, a match on this ACL will stop evaluating ACLs at the current tier and move to the next one. If not using ACL tiers or if a <b>pass</b> ACL is matched at the final tier, then the <b>options:default_acl_drop</b> option from the <b>NB_Global</b> table is used to determine how to proceed.</li>
</ul> <dl> 
<dt><b>tier</b>: integer, in range 0 to 3</dt> 
<dd>The hierarchical tier that this ACL belongs to.</dd> 
 
<dd>ACLs can be assigned to numerical tiers. When evaluating ACLs, an internal counter is used to determine which tier of ACLs should be evaluated. Tier 0 ACLs are evaluated first. If no verdict can be determined, then tier 1 ACLs are evaluated next. This continues until the maximum tier value is reached. If all tiers of ACLs are evaluated and no verdict is reached, then the <b>options:default_acl_drop</b> option from table <b>NB_Global</b> is used to determine how to proceed.</dd> 
 
<dd>In this version of OVN, the maximum tier value for ACLs is 3, meaning there are 4 tiers of ACLs allowed (0-3).</dd> 
<dt><b>network_function_group</b>: optional <b>Network_Function_Group</b></dt> 
<dd>Group of network functions to which the traffic matching this ACL is redirected.</dd>
</dl>

<p><i>options:</i></p>
<p>ACLs options.</p>
<dl> 
<dt><b>options : apply-after-lb</b>: optional string</dt> 
<dd>If set to true, the ACL will be applied after load balancing stage. Supported only for <b>from-lport</b> direction.</dd> 
 
<dd>The main use case of this option is to support ACLs matching on the destination IP address of the packet for the backend IPs of load balancers.</dd> 
 
<dd><b>OVN</b> will apply the <b>from-lport</b> ACLs in two stages. ACLs without this option <b>apply-after-lb</b> set, will be applied before the load balancer stage and ACLs with this option set will be applied after the load balancer stage. The priorities are indepedent between these stages and may not be obvious to the CMS. Hence CMS should be extra careful when using this option and should carefully evaluate the priorities of all the ACLs and the default deny/allow ACLs if any.</dd> 
<dt><b>options : persist-established</b>: optional string</dt> 
<dd>This option applies only to ACLs whose <b>action</b> is set to <b>allow-related</b>.</dd> 
 
<dd><b>allow-related</b> ACLs create a conntrack entry when a packet matches the ACL’s <b>match</b> column. Typically, traffic must continue to match these conditions in order to continue to be allowed by the ACL. With this option set to <b>true</b>, then the ACL match is bypassed once the original match occurs. Instead, a mark bit in the conntrack entry is used to allow the traffic. This means that traffic will continue to be allowed even if the ACL’s match changes and no longer matches the established traffic.</dd> 
 
<dd>The traffic will stop being allowed automatically if this option is set to <b>false</b>, if the ACL’s <b>action</b> is changed to something other than <b>allow-related</b>, or if the ACL is destroyed.</dd>
</dl>

<p><i>Logging:</i></p>
<p>These columns control whether and how OVN logs packets that match an ACL.</p>
<dl> 
<dt><b>log</b>: boolean</dt> 
<dd>If set to <b>true</b>, packets that match the ACL will trigger a log message on the transport node or nodes that perform ACL processing. Logging may be combined with any <b>action</b>.</dd> 
 
<dd>If set to <b>false</b>, the remaining columns in this group have no significance.</dd> 
<dt><b>name</b>: optional string, at most 63 characters long</dt> 
<dd>This name, if it is provided, is included in log records. It provides the administrator and the cloud management system a way to associate a log record with a particular ACL.</dd> 
<dt><b>severity</b>: optional string, one of <b>alert</b>, <b>debug</b>, <b>info</b>, <b>notice</b>, or <b>warning</b></dt> 
<dd>The severity of the ACL. The severity levels match those of syslog, in decreasing level of severity: <b>alert</b>, <b>warning</b>, <b>notice</b>, <b>info</b>, or <b>debug</b>. When the column is empty, the default is <b>info</b>.</dd> 
<dt><b>meter</b>: optional string</dt> 
<dd>The name of a meter to rate-limit log messages for the ACL. The string must match the <b>name</b> column of a row in the <b>Meter</b> table. By default, log messages are not rate-limited. In order to ensure that the same <b>Meter</b> rate limits multiple ACL logs separately, set the <b>fair</b> column.</dd> 
<dt><b>sample_new</b>: optional <b>Sample</b></dt> 
<dd>The entry in the <b>Sample</b> table to use for sampling for new sessions matched by this ACL. In case the ACL is stateless this is used for sampling all traffic matched by the ACL.</dd> 
 
<dd>Note: if an ACL has both sampling enabled and a label associated to it then the label value overrides the observation point ID defined in the <b>sample_new</b> configuration.</dd> 
<dt><b>sample_est</b>: optional <b>Sample</b></dt> 
<dd>The entry in the <b>Sample</b> table to use for sampling for established/related sessions matched by this ACL.</dd> 
 
<dd>Note: if an ACL has both sampling enabled and a label associated to it then the label value overrides the observation point ID defined in the <b>sample_est</b> configuration.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>This column provides general key/value settings. The supported options are described individually below.</dd>
</dl>

<p><i>ACL configuration options:</i></p>
<dl> 
<dt><b>options : log-related</b>: optional string</dt> 
<dd>If set to <b>true</b>, then log when reply or related traffic is admitted from a stateful ACL. In order for this option to function, the <b>log</b> option must be set to <b>true</b> and a <b>label</b> must be set, and it must be unique to the ACL. The label is necessary as it is the only means to associate the reply traffic with the ACL to which it belongs. It must be unique, because otherwise it is ambiguous which ACL will be matched. Note: If this option is enabled, an extra flow is installed in order to log the related traffic. Therefore, if this is enabled on all ACLs, then the total number of flows necessary to log the ACL traffic is doubled, compared to if this option is not enabled.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Logical_Router TABLE</h2>
<p>Each row represents one L3 logical router.</p> <h3>Summary:</h3>
<dl> 
<dt><b>ports</b></dt> 
<dd>set of <b>Logical_Router_Port</b>s</dd> 
<dt><b>static_routes</b></dt> 
<dd>set of <b>Logical_Router_Static_Route</b>s</dd> 
<dt><b>policies</b></dt> 
<dd>set of <b>Logical_Router_Policy</b>s</dd> 
<dt><b>enabled</b></dt> 
<dd>optional boolean</dd> 
<dt><b>nat</b></dt> 
<dd>set of <b>NAT</b>s</dd> 
<dt><b>load_balancer</b></dt> 
<dd>set of weak reference to <b>Load_Balancer</b>s</dd> 
<dt><b>load_balancer_group</b></dt> 
<dd>set of <b>Load_Balancer_Group</b>s</dd> 
<dt><i>Naming:</i></dt> 

</dl>
<dl> 
<dt><b>name</b></dt> 
<dd>string</dd> 
<dt><b>external_ids : neutron:router_name</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><b>copp</b></dt> 
<dd>optional weak reference to <b>Copp</b></dd> 
<dt><i>Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : chassis</b></dt> 
<dd>optional string</dd> 
<dt><b>options : dnat_force_snat_ip</b></dt> 
<dd>optional string</dd> 
<dt><b>options : lb_force_snat_ip</b></dt> 
<dd>optional string</dd> 
<dt><b>options : mcast_relay</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : dynamic_neigh_routers</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : always_learn_from_arp_request</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : requested-tnl-key</b></dt> 
<dd>optional string, containing an integer, in range 1 to 16,777,215</dd> 
<dt><b>options : snat-ct-zone</b></dt> 
<dd>optional string, containing an integer, in range 0 to 65,535</dd> 
<dt><b>options : mac_binding_age_threshold</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ct-zone-limit</b></dt> 
<dd>optional string, containing an integer, in range 0 to 4,294,967,295</dd> 
<dt><b>options : dynamic-routing</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : dynamic-routing-redistribute</b></dt> 
<dd>optional string</dd> 
<dt><b>options : dynamic-routing-redistribute-local-only</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : dynamic-routing-vrf-name</b></dt> 
<dd>optional string</dd> 
<dt><b>options : dynamic-routing-vrf-id</b></dt> 
<dd>optional string, containing an integer, in range 1 to 4,294,967,295</dd> 
<dt><b>options : dynamic-routing-no-learning</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : dynamic-routing-v4-prefix-nexthop</b></dt> 
<dd>optional string</dd> 
<dt><b>options : dynamic-routing-v6-prefix-nexthop</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ct-commit-all</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : ic-route-filter-adv</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-filter-learn</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-deny-adv</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-deny-learn</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-ipv4-next-hop-ipv6</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : disable_garp_rarp</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl><dl> 
<dt><i>Transit router:</i></dt> 

</dl>
 <h3>Details:</h3>
<dl> 
<dt><b>ports</b>: set of <b>Logical_Router_Port</b>s</dt> 
<dd>The router’s ports.</dd> 
<dt><b>static_routes</b>: set of <b>Logical_Router_Static_Route</b>s</dt> 
<dd>Zero or more static routes for the router.</dd> 
<dt><b>policies</b>: set of <b>Logical_Router_Policy</b>s</dt> 
<dd>Zero or more routing policies for the router.</dd> 
<dt><b>enabled</b>: optional boolean</dt> 
<dd>This column is used to administratively set router state. If this column is empty or is set to <b>true</b>, the router is enabled. If this column is set to <b>false</b>, the router is disabled. A disabled router has all ingress and egress traffic dropped.</dd> 
<dt><b>nat</b>: set of <b>NAT</b>s</dt> 
<dd>One or more NAT rules for the router. NAT rules only work on Gateway routers, and on distributed routers with one and only one distributed gateway port.</dd> 
<dt><b>load_balancer</b>: set of weak reference to <b>Load_Balancer</b>s</dt> 
<dd>Set of load balancers associated to this logical router. Load balancer rules only work without limitations on the Gateway routers or routers with one and only one distributed gateway port (DGP). Load balancers will only work in scenarios that use more than one DGP when the multiple DGPs are associated with the same gateway chassis, this way this chassis can apply/maintain the conntrack state without problems. To use a load balancer in scenarios with DGPs associated with different gateway chassis (e.g. ECMP routes), consider using the <b>use_stateless_nat</b> option to <b>true</b> in the load balancer options column.</dd> 
<dt><b>load_balancer_group</b>: set of <b>Load_Balancer_Group</b>s</dt> 
<dd>Set of load balancers groups associated to this logical router.</dd>
</dl>

<p><i>Naming:</i></p>
<p>These columns provide names for the logical router. From OVN’s perspective, these names have no special meaning or purpose other than to provide convenience for human interaction with the northbound database. There is no requirement for the name to be unique. (For a unique identifier for a logical router, use its row UUID.)</p>
<p>(Originally, <b>name</b> was intended to serve the purpose of a human-friendly name, but the Neutron integration used it to uniquely identify its own router object, in the format <b>neutron-</b><i>uuid</i><b></b>. Later on, Neutron started propagating the friendly name of a router as <b>external_ids:neutron:router_name</b>. Perhaps this can be cleaned up someday.)</p>
<dl> 
<dt><b>name</b>: string</dt> 
<dd>A name for the logical router.</dd> 
<dt><b>external_ids : neutron:router_name</b>: optional string</dt> 
<dd>Another name for the logical router.</dd> 
<dt><b>copp</b>: optional weak reference to <b>Copp</b></dt> 
<dd>The control plane protection policy from table <b>Copp</b> used for metering packets sent to <b>ovn-controller</b> from logical ports of this router.</dd>
</dl>

<p><i>Options:</i></p>
<p>Additional options for the logical router.</p>
<dl> 
<dt><b>options : chassis</b>: optional string</dt> 
<dd>If set, indicates that the logical router in question is a Gateway router (which is centralized) and resides in the set chassis. The same value is also used by <b>ovn-controller</b> to uniquely identify the chassis in the OVN deployment and comes from <b>external_ids:system-id</b> in the <b>Open_vSwitch</b> table of Open_vSwitch database.</dd> 
 
<dd>The Gateway router can only be connected to a distributed router via a switch if SNAT and DNAT are to be configured in the Gateway router.</dd> 
<dt><b>options : dnat_force_snat_ip</b>: optional string</dt> 
<dd>If set, indicates a set of IP addresses to use to force SNAT a packet that has already been DNATed in the gateway router. When multiple gateway routers are configured, a packet can potentially enter any of the gateway router, get DNATted and eventually reach the logical switch port. For the return traffic to go back to the same gateway router (for unDNATing), the packet needs a SNAT in the first place. This can be achieved by setting the above option with a gateway specific set of IP addresses. This option may have exactly one IPv4 and/or one IPv6 address on it, separated by a a space.</dd> 
<dt><b>options : lb_force_snat_ip</b>: optional string</dt> 
<dd>If set, this option can take two possible type of values. Either a set of IP addresses or the string value - <b>router_ip</b>.</dd> 
 
<dd>If a set of IP addresses are configured, it indicates to use to force SNAT a packet that has already been load-balanced in the gateway router. When multiple gateway routers are configured, a packet can potentially enter any of the gateway routers, get DNATted as part of the load-balancing and eventually reach the logical switch port. For the return traffic to go back to the same gateway router (for unDNATing), the packet needs a SNAT in the first place. This can be achieved by setting the above option with a gateway specific set of IP addresses. This option may have exactly one IPv4 and/or one IPv6 address on it, separated by a space character.</dd> 
 
<dd>If it is configured with the value <b>router_ip</b>, then the load balanced packet is SNATed with the IP of router port (attached to the gateway router) selected as the destination after taking the routing decision.</dd> 
<dt><b>options : mcast_relay</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Enables/disables IP multicast relay between logical switches connected to the logical router. Default: False.</dd> 
<dt><b>options : dynamic_neigh_routers</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>true</b>, the router will resolve neighbor routers’ MAC addresses only by dynamic ARP/ND, instead of prepopulating static mappings for all neighbor routers in the ARP/ND Resolution stage. This reduces number of flows, but requires ARP/ND messages to resolve the IP-MAC bindings when needed. It is <b>false</b> by default. It is recommended to set to <b>true</b> when a large number of logical routers are connected to the same logical switch but most of them never need to send traffic between each other. By default, ovn-northd does not create mappings to NAT and load balancer addresess. However, for NAT and load balancer addresses that have the <b>add_route</b> option added, ovn-northd will create logical flows that map NAT and load balancer IP addresses to the appropriate MAC address. Setting <i>dynamic_neigh_routers</i> to <b>true</b> will prevent the automatic creation of these logical flows.</dd> 
<dt><b>options : always_learn_from_arp_request</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>This option controls the behavior when handling IPv4 ARP requests or IPv6 ND-NS packets - whether a dynamic neighbor (MAC binding) entry is added/updated.</dd> 
 
<dd><b>true</b> - Always learn the MAC-IP binding, and add/update the MAC binding entry.</dd> 
 
<dd><b>false</b> - If there is a MAC binding for that IP and the MAC is different, or, if TPA of ARP request belongs to any router port on this router, then update/add that MAC-IP binding. Otherwise, don’t update/add entries.</dd> 
 
<dd>It is <b>true</b> by default. It is recommended to set to <b>false</b> when a large number of logical routers are connected to the same logical switch but most of them never need to send traffic between each other, to reduce the size of the MAC binding table.</dd> 
<dt><b>options : requested-tnl-key</b>: optional string, containing an integer, in range 1 to 16,777,215</dt> 
<dd>Configures the datapath tunnel key for the logical router. This is not needed because <b>ovn-northd</b> will assign an unique key for each datapath by itself. However, if it is configured, <b>ovn-northd</b> honors the configured value.</dd> 
<dt><b>options : snat-ct-zone</b>: optional string, containing an integer, in range 0 to 65,535</dt> 
<dd>Use the requested conntrack zone for SNAT with this router. This can be useful if egress traffic from the host running OVN comes from both OVN and other sources. This way, OVN and the other sources can make use of the same conntrack zone.</dd> 
<dt><b>options : mac_binding_age_threshold</b>: optional string</dt> 
<dd>Specifies the MAC binding aging thresholds based on CIDRs, with the format: <i>entry</i>[<b>;</b><i>entry</i>[...]], where each <i>entry</i> has the format: [<i>cidr</i><b>:</b>]<i>threshold</i></dd>
</dl> <ul> <li><i>cidr</i>: Can be either an IPv4 or IPv6 CIDR.</li> <li><i>threshold</i>: Threshold value in seconds. MAC bindings with IP addresses matching the specified CIDR that exceed this timeout will be automatically removed.</li>
</ul> <dl> 
 
<dd>If an <i>entry</i> is provided without an CIDR (just the threshold value), it specifies the default threshold for MAC bindings that don’t match any of the given CIDRs. If there are multiple default threshold entries in the option, the behavior is undefined.</dd> 
 
<dd>If there are multiple CIDRs matching a MAC binding IP, the one with the longest prefix length takes effect. If there are multiple entries with the same CIDR in the option, the behavior is undefined.</dd> 
 
<dd>If no matching CIDR is found for a MAC binding IP, and no default threshold is specified, the behavior defaults to the original: the binding will not be removed based on age.</dd> 
 
<dd>The value can also default to an empty string, which means that the aging threshold is disabled. Any string not in the above format is regarded as invalid and the aging is disabled.</dd> 
 
<dd>Example: <b>192.168.0.0/16:300;192.168.10.0/24:0;fe80::/10:600;1200</b></dd> 
 
<dd>This sets a threshold of 300 seconds for MAC bindings with IP addresses in the 192.168.0.0/16 range, excluding the 192.168.1.0/24 range (for which the aging is disabled), a threshold of 600 seconds for MAC bindings with IP addresses in the fe80::/10 IPv6 range, and a default threshold of 1200 seconds for all other MAC bindings.</dd> 
<dt><b>options : ct-zone-limit</b>: optional string, containing an integer, in range 0 to 4,294,967,295</dt> 
<dd>CT zone <b>limit</b> value for given <b>Logical_Router</b>. The value 0 means unlimited. When the option is not present the limit is not set and the zone limit is derived from OvS default datapath limit.</dd> 
<dt><b>options : dynamic-routing</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>true</b> then this <b>Logical_Router</b> can participate in dynamic routing with components outside of OVN. It will synchronize all routes to the soutbound <b>Advertised_Route</b> table that are relevant for the router. This includes:</dd>
</dl> <ul> <li>all &quot;connected&quot; routes implicitly created by networks associated with this Logical Router</li> <li>all <b>Logical_Router_Static_Route</b> that are applied to this Logical Router</li>
</ul><p>Users will need to use the following settings to opt into individual route types that should be advertised. See:</p><ul> <li><b>options:dynamic-routing-redistribute</b> on Logical_Router</li> <li><b>options:dynamic-routing-redistribute</b> on Logical_Router_Port</li>
</ul> <dl> 
<dt><b>options : dynamic-routing-redistribute</b>: optional string</dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> is set to <b>true</b>.</dd> 
 
<dd>This is a list of elements separated by <b>,</b>.</dd> 
 
<dd>If <b>connected</b> is in the list then northd will synchronize all &quot;connected&quot; routes to the southbound <b>Advertised_Route</b> table. &quot;Connected&quot; here means routes implicitly created by networks associated with the LRPs.</dd> 
 
<dd>If <b>connected-as-host</b> is in the list then northd will enumerate all actively used individual IPs of a &quot;connected&quot; route and announce these IPs as host routes instead of announcing the subnet. This includes LSP and LRP addresses on the network as well as NAT entries of remove Logical_Routers on this network. Setting this implies the setting <b>connected</b>. This setting can be used to:</dd>
</dl> <ul> <li>allow the fabric outside of OVN to drop traffic towards IP addresses that are not actually used. This traffic would otherwise hit this LR and then be dropped.</li> <li>If this LR has multiple LRPs connected to the fabric on different chassis: allows the fabric outside of OVN to steer packets to the chassis which already hosts this backing ip address.</li>
</ul> <dl> 
 
<dd>If <b>static</b> is in the list then northd will synchronize all <b>Logical_Router_Static_Route</b> to the southbound <b>Advertised_Route</b> table.</dd> 
 
<dd>If <b>lb</b> is in the list then northd will create entries in <b>Advertised_Route</b> table for each Load Balancer VIP on this router and it’s neighboring routers. Neighboring routers are those that are either directly connected, via Logical Router Port, or those that are connected via shared Logical Switch.</dd> 
 
<dd>If <b>nat</b> is in the list then northd will create entries in <b>Advertised_Route</b> table for each NAT’s external IP on this router and it’s neighboring routers. Neighboring routers are those that are either directly connected, via Logical Router Port, or those that are connected via shared Logical Switch.</dd> 
 
<dd>If <b>hub-spoke</b> is in the list then northd will synchronize dynamic routes learned through OVN-IC from other routers into the <b>Advertised_Route</b> table, enabling hub-and-spoke propagation.</dd> 
 
<dd>This value can be overwritten on a per LRP basis using <b>options:dynamic-routing-redistribute</b> on the Logical_Router_Port.</dd> 
<dt><b>options : dynamic-routing-redistribute-local-only</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> is set to <b>true</b>.</dd> 
 
<dd>This controls whether <b>ovn-controller</b> will advertise <b>Advertised_Route</b> records only on the chassis where their <b>tracked_port</b> is bound. Default: <b>false</b>.</dd> 
<dt><b>options : dynamic-routing-vrf-name</b>: optional string</dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> is set to <b>true</b>.</dd> 
 
<dd>This defines the name of the vrf the ovn-controller will use to advertise and learn routes. If not set the vrf will be named &quot;ovnvrf&quot; with the <b>options:dynamic-routing-vrf-id</b> or datapath id of the Logical Router appended to it.</dd> 
 
<dd>The vrf name must be a valid linux interface name. If it is too long the generated name will be used instead.</dd> 
 
<dd>The vrf table id is not affected by this setting. For details see <b>options:dynamic-routing-maintain-vrf</b> on the Logical_Router.</dd> 
<dt><b>options : dynamic-routing-vrf-id</b>: optional string, containing an integer, in range 1 to 4,294,967,295</dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> is set to <b>true</b>.</dd> 
 
<dd>This defines the vrf table id used by the specified vrf. When not set or set to invalid value datapath id of the Logical Router will be used instead.</dd> 
 
<dd>This can also affect the vrf name. For details see <b>options:dynamic-routing-vrf-name</b> on the Logical_Router.</dd> 
<dt><b>options : dynamic-routing-no-learning</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> is set to <b>true</b>.</dd> 
 
<dd>This option disables route learning on a specific router and will also remove learned routes.</dd> 
<dt><b>options : dynamic-routing-v4-prefix-nexthop</b>: optional string</dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> is set to <b>true</b>.</dd> 
 
<dd>This defines the nexthop used by IPv4 advertised routes instead of the routes being advertised as blackhole. This can be either a valid IPv4 or IPv6 address. When an IPv6 address is used, it enables RFC 5549-style routing where IPv4 traffic is forwarded over an IPv6-only peering link.</dd> 
<dt><b>options : dynamic-routing-v6-prefix-nexthop</b>: optional string</dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> is set to <b>true</b>.</dd> 
 
<dd>This defines nexthop used by IPv6 advertised routes instead of the routes being advertised as blackhole. This can be only valid IPv6 address.</dd> 
<dt><b>options : ct-commit-all</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>When enabled the LR will commit traffic in a zone that is stateful. The traffic is not commited to both zones but it is selective based whether there is stateful DNAT/SNAT or both. The commit all will prevent issues with <b>ct.inv</b> packets as it will prevent the commit of reply traffic, which could happen in some cases. This also helps with HWOL as there shouldn’t be any match on ct.new for established sessions as we will commit everything in addition to already existing stateful NATs and LBs.</dd> 
<dt><b>options : ic-route-filter-adv</b>: optional string</dt> 
<dd>This option expects list of CIDRs delimited by &quot;,&quot; that’s present in the Logical Router. A route will be advertised if the route’s prefix belongs to any of the CIDRs listed. This allows to filter CIDR prefixes in the process of advertising routes in <b>ovn-ic</b> daemon.</dd> 
<dt><b>options : ic-route-filter-learn</b>: optional string</dt> 
<dd>This option expects list of CIDRs delimited by &quot;,&quot; that’s present in the Logical Router. A route will be learned if the route’s prefix belongs to any of the CIDRs listed. This allows to filter CIDR prefixes in the process of learning routes in <b>ovn-ic</b> daemon.</dd> 
<dt><b>options : ic-route-deny-adv</b>: optional string</dt> 
<dd>This option expects list of CIDRs delimited by &quot;,&quot; that’s present in the Logical Router. A route will not be advertised if the route’s prefix belongs to any of the CIDRs listed. This allows to filter CIDR prefixes in the process of advertising routes in <b>ovn-ic</b> daemon.</dd> 
<dt><b>options : ic-route-deny-learn</b>: optional string</dt> 
<dd>This option expects list of CIDRs delimited by &quot;,&quot; that’s present in the Logical Router. A route will not be learned if the route’s prefix belongs to any of the CIDRs listed. This allows to filter CIDR prefixes in the process of learning routes in <b>ovn-ic</b> daemon.</dd> 
<dt><b>options : ic-route-ipv4-next-hop-ipv6</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>A boolean value that, when <b>true</b>, advertises this Logical Router’s IPv4 routes into the global <b>OVN_IC_Southbound</b> database using the IPv6 address of the interconnect <b>Logical_Router_Port</b> as next hop instead of its IPv4 address (&quot;IPv4 over IPv6&quot;). This requires the interconnect port to have an IPv6 address; otherwise the IPv4 next hop is used as usual. The default value is <b>false</b>.</dd> 
 
<dd>This option can be overridden per transit <b>Logical_Router_Port</b> by setting the option of the same name on that port.</dd> 
<dt><b>options : disable_garp_rarp</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>true</b>, GARP and RARP announcements are not sent by all the VIF peer ports of this logical router. The default value is <b>false</b>.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl>

<p><i>Transit router:</i></p>
<p>In order to achieve status of <b>Transit Router</b> for <b>Logical_Router</b> there needs to be at least one <b>Logical_Router_Port</b> that is considered remote. The LRP can be <b>remote</b> only if it has <b>options:requested-chassis</b> set to chassis that is considered remote. See <b>Logical_Router_Port</b> for more details.</p>
<p>In order for the <b>Transit Router</b> to work properly all the tunnel keys for the <b>Transit Router</b> itself and its router ports need to match in all AZs e.g. TR in AZ1 and AZ2 need to have the same tunnel key. Remote ports for AZ2 in AZ1 need to have the same tunnel key as local ports in AZ2 and vice versa. It’s also possible that the router has non-transit ports, without <b>options:requested-chassis</b> set; their keys also need to match in all AZs.</p>
<p>The <b>Transit Router</b> behaves as distributed router which means that it has the same limitations for stateful flows like <b>NAT and LBs</b> and it will lose the CT state between AZs.</p> <h2>QoS TABLE</h2>
<p>Each row in this table represents one QoS rule for a logical switch that points to it through its <b>qos_rules</b> column. Two types of QoS are supported: DSCP marking and metering. A <b>match</b> with the highest-<b>priority</b> will have QoS applied to it. If the <b>action</b> column is specified, then matching packets will have DSCP marking applied. If the <b>bandwidth</b> column is specified, then matching packets will have metering applied. <b>action</b> and <b>bandwidth</b> are not exclusive, so both marking and metering by defined for the same QoS entry. If no row matches, packets will not have any QoS applied.</p> <h3>Summary:</h3>
<dl> 
<dt><b>priority</b></dt> 
<dd>integer, in range 0 to 32,767</dd> 
<dt><b>direction</b></dt> 
<dd>string, either <b>from-lport</b> or <b>to-lport</b></dd> 
<dt><b>match</b></dt> 
<dd>string</dd> 
<dt><b>action</b></dt> 
<dd>map of string-integer pairs, key either <b>dscp</b> or <b>mark</b>, value in range 0 to 4,294,967,295</dd> 
<dt><b>bandwidth</b></dt> 
<dd>map of string-integer pairs, key either <b>burst</b> or <b>rate</b>, value in range 1 to 4,294,967,295</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>priority</b>: integer, in range 0 to 32,767</dt> 
<dd>The QoS rule’s priority. Rules with numerically higher priority take precedence over those with lower. If two QoS rules with the same priority both match, then the one actually applied to a packet is undefined.</dd> 
<dt><b>direction</b>: string, either <b>from-lport</b> or <b>to-lport</b></dt> 
<dd>The value of this field is similar to <b>ACL</b> column in the OVN Northbound database’s <b>ACL</b> table.</dd> 
<dt><b>match</b>: string</dt> 
<dd>The packets that the QoS rules should match, in the same expression language used for the <b>match</b> column in the OVN Southbound database’s <b>Logical_Flow</b> table. The <b>outport</b> logical port is only available in the <b>to-lport</b> direction (the <b>inport</b> is available in both directions).</dd> 
<dt><b>action</b>: map of string-integer pairs, key either <b>dscp</b> or <b>mark</b>, value in range 0 to 4,294,967,295</dt> 
<dd>When <b>dscp</b> action is specified, matching flows will have have DSCP marking applied. When <b>mark</b> action is specified, matching flows will have packet marking applied.</dd>
</dl> <ul> <li><b>dscp</b>: The value of this action should be in the range of 0 to 63 (inclusive).</li> <li><b>mark</b>: The value of this action should be a positive integer.</li>
</ul> <dl> 
<dt><b>bandwidth</b>: map of string-integer pairs, key either <b>burst</b> or <b>rate</b>, value in range 1 to 4,294,967,295</dt> 
<dd>When specified, matching packets will have bandwidth metering applied. Traffic over the limit will be dropped.</dd>
</dl> <ul> <li><b>rate</b>: The value of rate limit in kbps.</li> <li><b>burst</b>: The value of burst rate limit in kilobits. This is optional and needs to specify the <b>rate</b>.</li>
</ul> <dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Mirror TABLE</h2>
<p>Each row in this table represents a mirror that can be used for port mirroring. These mirrors are referenced by the <b>mirror_rules</b> column in the <b>Logical_Switch_Port</b> table.</p> <h3>Summary:</h3>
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
<dt><b>mirror_rules</b></dt> 
<dd>set of <b>Mirror_Rule</b>s</dd> 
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
<dt><b>mirror_rules</b>: set of <b>Mirror_Rule</b>s</dt> 
<dd>The value of this field represents the mirror rule for filtering mirror traffic.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Mirror_Rule TABLE</h2>
<p>Each row in this table represents a mirror rule that can be used for filtering of <b>lport</b> mirrored traffic.</p> <h3>Summary:</h3>
<dl> 
<dt><b>match</b></dt> 
<dd>string</dd> 
<dt><b>action</b></dt> 
<dd>string, either <b>mirror</b> or <b>skip</b></dd> 
<dt><b>priority</b></dt> 
<dd>integer, in range 0 to 32,767</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>match</b>: string</dt> 
<dd>The match expression, describing which packets should be executed against Mirror Rule action. The Logical_Flow expression language is used.</dd> 
<dt><b>action</b>: string, either <b>mirror</b> or <b>skip</b></dt> 
<dd>The action to take when the Mirror Rule matches:</dd>
</dl> <ul> <li><b>mirror</b>: Mirror the matched packet.</li> <li><b>skip</b>: Do not mirror matched packet.</li>
</ul> <dl> 
<dt><b>priority</b>: integer, in range 0 to 32,767</dt> 
<dd>The Mirror Rule priority. Rule with higher priority takes precedence over those with lower. A rule is uniquely identified by the priority and match string.</dd>
</dl> <h2>Meter TABLE</h2>
<p>Each row in this table represents a meter that can be used for QoS or rate-limiting.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>unit</b></dt> 
<dd>string, either <b>kbps</b> or <b>pktps</b></dd> 
<dt><b>bands</b></dt> 
<dd>set of 1 or more <b>Meter_Band</b>s</dd> 
<dt><b>fair</b></dt> 
<dd>optional boolean</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>A name for this meter.</dd> 
 
<dd>Names that begin with &quot;__&quot; (two underscores) are reserved for OVN internal use and should not be added manually.</dd> 
<dt><b>unit</b>: string, either <b>kbps</b> or <b>pktps</b></dt> 
<dd>The unit for <b>rate</b> and <b>burst_rate</b> parameters in the <b>bands</b> entry. <b>kbps</b> specifies kilobits per second, and <b>pktps</b> specifies packets per second.</dd> 
<dt><b>bands</b>: set of 1 or more <b>Meter_Band</b>s</dt> 
<dd>The bands associated with this meter. Each band specifies a rate above which the band is to take the action <b>action</b>. If multiple bands’ rates are exceeded, then the band with the highest rate among the exceeded bands is selected.</dd> 
<dt><b>fair</b>: optional boolean</dt> 
<dd>This column is used to further describe the desired behavior of the meter when there are multiple references to it. If this column is empty or is set to <b>false</b>, the rate will be shared across all rows that refer to the same Meter <b>name</b>. Conversely, when this column is set to <b>true</b>, each user of the same Meter will be rate-limited on its own.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Meter_Band TABLE</h2>
<p>Each row in this table represents a meter band which specifies the rate above which the configured action should be applied. These bands are referenced by the <b>bands</b> column in the <b>Meter</b> table.</p> <h3>Summary:</h3>
<dl> 
<dt><b>action</b></dt> 
<dd>string, must be <b>drop</b></dd> 
<dt><b>rate</b></dt> 
<dd>integer, in range 1 to 4,294,967,295</dd> 
<dt><b>burst_size</b></dt> 
<dd>integer, in range 0 to 4,294,967,295</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>action</b>: string, must be <b>drop</b></dt> 
<dd>The action to execute when this band matches. The only supported action is <b>drop</b>.</dd> 
<dt><b>rate</b>: integer, in range 1 to 4,294,967,295</dt> 
<dd>The rate limit for this band, in kilobits per second or bits per second, depending on whether the parent <b>Meter</b> entry’s <b>unit</b> column specified <b>kbps</b> or <b>pktps</b>.</dd> 
<dt><b>burst_size</b>: integer, in range 0 to 4,294,967,295</dt> 
<dd>The maximum burst allowed for the band in kilobits or packets, depending on whether <b>kbps</b> or <b>pktps</b> was selected in the parent <b>Meter</b> entry’s <b>unit</b> column. If the size is zero, the switch is free to select some reasonable value depending on its configuration.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Logical_Router_Port TABLE</h2>
<p>A port within an L3 logical router.</p>
<p>Exactly one <b>Logical_Router</b> row must reference a given logical router port.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>networks</b></dt> 
<dd>set of strings</dd> 
<dt><b>mac</b></dt> 
<dd>string</dd> 
<dt><b>enabled</b></dt> 
<dd>optional boolean</dd> 
<dt><b>dhcp_relay</b></dt> 
<dd>optional <b>DHCP_Relay</b></dd> 
<dt><b>options : dhcpv4_primary_ip</b></dt> 
<dd>optional string</dd> 
<dt><i>Distributed Gateway Ports:</i></dt> 

</dl>
<dl> 
<dt><b>ha_chassis_group</b></dt> 
<dd>optional <b>HA_Chassis_Group</b></dd> 
<dt><b>gateway_chassis</b></dt> 
<dd>set of <b>Gateway_Chassis</b>es</dd> 
<dt><i>Options for Physical VLAN MTU Issues:</i></dt> 

</dl>
<dl> 
<dt><b>options : reside-on-redirect-chassis</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : redirect-type</b></dt> 
<dd>optional string, either <b>bridged</b> or <b>overlay</b></dd>
</dl><dl> 
<dt><b>ipv6_prefix</b></dt> 
<dd>set of strings</dd> 
<dt><i>ipv6_ra_configs:</i></dt> 

</dl>
<dl> 
<dt><b>ipv6_ra_configs : address_mode</b></dt> 
<dd>optional string</dd> 
<dt><b>ipv6_ra_configs : router_preference</b></dt> 
<dd>optional string</dd> 
<dt><b>ipv6_ra_configs : route_info</b></dt> 
<dd>optional string</dd> 
<dt><b>ipv6_ra_configs : mtu</b></dt> 
<dd>optional string</dd> 
<dt><b>ipv6_ra_configs : send_periodic</b></dt> 
<dd>optional string</dd> 
<dt><b>ipv6_ra_configs : max_interval</b></dt> 
<dd>optional string</dd> 
<dt><b>ipv6_ra_configs : min_interval</b></dt> 
<dd>optional string</dd> 
<dt><b>ipv6_ra_configs : rdnss</b></dt> 
<dd>optional string</dd> 
<dt><b>ipv6_ra_configs : dnssl</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : mcast_flood</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : requested-tnl-key</b></dt> 
<dd>optional string, containing an integer, in range 1 to 32,767</dd> 
<dt><b>options : prefix_delegation</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : prefix</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : route_table</b></dt> 
<dd>optional string</dd> 
<dt><b>options : gateway_mtu</b></dt> 
<dd>optional string, containing an integer, in range 68 to 65,535</dd> 
<dt><b>options : routing-protocol-redirect</b></dt> 
<dd>optional string</dd> 
<dt><b>options : routing-protocols</b></dt> 
<dd>optional string</dd> 
<dt><b>options : gateway_mtu_bypass</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-tag</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-filter-tag</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-learn-tag-rules</b></dt> 
<dd>optional string</dd> 
<dt><b>options : requested-chassis</b></dt> 
<dd>optional string</dd> 
<dt><b>options : requested-encap-ip</b></dt> 
<dd>optional string</dd> 
<dt><b>options : dynamic-routing-redistribute</b></dt> 
<dd>optional string</dd> 
<dt><b>options : dynamic-routing-advertise</b></dt> 
<dd>optional string</dd> 
<dt><b>options : dynamic-routing-redistribute-local-only</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : dynamic-routing-maintain-vrf</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : dynamic-routing-port-name</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-filter-adv</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-filter-learn</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-deny-adv</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-deny-learn</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ic-route-ipv4-next-hop-ipv6</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : dynamic-routing-no-learning</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd>
</dl><dl> 
<dt><i>Attachment:</i></dt> 

</dl>
<dl> 
<dt><b>peer</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl><dl> 
<dt><i>Status:</i></dt> 

</dl>
<dl> 
<dt><b>status : hosting-chassis</b></dt> 
<dd>optional string</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>A name for the logical router port.</dd> 
 
<dd>In addition to provide convenience for human interaction with the northbound database, this column is used as reference by its patch port in <b>Logical_Switch_Port</b> or another logical router port in <b>Logical_Router_Port</b>.</dd> 
 
<dd>A logical router port may not have the same name as a logical switch port, but the database schema cannot enforce this.</dd> 
<dt><b>networks</b>: set of strings</dt> 
<dd>The IP addresses and netmasks of the router. For example, <b>192.168.0.1/24</b> indicates that the router’s IP address is 192.168.0.1 and that packets destined to 192.168.0.<i>x</i> should be routed to this port. These are optional.</dd> 
 
<dd>A logical router port always adds a link-local IPv6 address (fe80::/64) automatically generated from the interface’s MAC address using the modified EUI-64 format.</dd> 
<dt><b>mac</b>: string</dt> 
<dd>The Ethernet address that belongs to this router port.</dd> 
<dt><b>enabled</b>: optional boolean</dt> 
<dd>This column is used to administratively set port state. If this column is empty or is set to <b>true</b>, the port is enabled. If this column is set to <b>false</b>, the port is disabled. A disabled port has all ingress and egress traffic dropped.</dd> 
<dt><b>dhcp_relay</b>: optional <b>DHCP_Relay</b></dt> 
<dd>This column is used to enabled DHCP Relay. Please refer to <b>DHCP_Relay</b> table.</dd> 
<dt><b>options : dhcpv4_primary_ip</b>: optional string</dt> 
<dd>Optional. Selects which of the logical router port’s IPv4 addresses <b>ovn-northd</b> uses as the relay agent address (<b>giaddr</b>) in DHCP packets relayed via this port (see <b>dhcp_relay</b>). The value must be a bare IPv4 host address (no prefix length, e.g. <b>10.0.0.1</b>) that equals one of the addresses configured in <b>networks</b>. If the value is not a valid IPv4 address or does not match one of the addresses in <b>networks</b>, <b>ovn-northd</b> skips emitting DHCP relay flows for this port.</dd> 
 
<dd>When unset, <b>ovn-northd</b> defaults to the first address in <b>networks</b> as ordered by OVSDB: the CIDR that sorts first as a string. This default may not match the address intended as the DHCP relay address of the port, so on multi-IP ports this option should be set explicitly. On single-IP ports the only configured address is always used and the option may be left unset.</dd>
</dl>

<p><i>Distributed Gateway Ports:</i></p>
<p>Gateways, as documented under <b>Gateways</b> in the OVN architecture guide, provide limited connectivity between logical networks and physical ones. OVN support multiple kinds of gateways. The <b>Logical_Router_Port</b> table can be used two different ways to configure <i>distributed gateway ports</i>, which are one kind of gateway. These two forms of configuration exist for historical reasons. Both of them produce the same kind of OVN southbound records and the same behavior in practice.</p>
<p>If either of these are set, this logical router port represents a distributed gateway port that connects this router to a logical switch with a <b>localnet</b> port or a connection to another OVN deployment.</p>
<p>Also mentioned in the OVN architecture guide, distributed gateway ports can also be used for scalability reasons in deployments where logical switches are dedicated to chassises rather than distributed.</p>
<p>The preferred way to configure a gateway is <b>ha_chassis_group</b>, but <b>gateway_chassis</b> is also supported for backward compatibility. Only one of these should be set at a time on a given LRP, since they configure the same features.</p>
<p>Even when a gateway is configured, the logical router port still effectively resides on each chassis. However, due to the implications of the use of L2 learning in the physical network, as well as the need to support advanced features such as one-to-many NAT (aka IP masquerading), a subset of the logical router processing is handled in a centralized manner on the gateway chassis.</p>
<p>There can be more than one distributed gateway ports configured on each logical router, each connecting to different L2 segments. Load-balancing is not yet supported on logical routers with more than one distributed gateway ports.</p>
<p>For each distributed gateway port, it may have more than one gateway chassises. When more than one gateway chassis is specified, OVN only uses one at a time. OVN can rely on OVS BFD implementation to monitor gateway connectivity, preferring the highest-priority gateway that is online. Priorities are specified in the <b>priority</b> column of <b>Gateway_Chassis</b> or <b>HA_Chassis</b>.</p>
<p><b>ovn-northd</b> programs the <b>external_mac</b> rules specified in the LRP’s LR into the peer logical switch’s destination lookup on the chassis where the <b>logical_port</b> resides. In addition, the logical router’s MAC address is automatically programmed in the peer logical switch’s destination lookup flow on the gateway chasssis. If it is desired to generate gratuitous ARPs for NAT addresses, then set the peer LSP’s <b>options:nat-addresses</b> to <b>router</b>.</p>
<p>OVN 20.03 and earlier supported a third way to configure distributed gateway ports using <b>options:redirect-chassis</b> to specify the gateway chassis. This method is no longer supported. Any remaining users should switch to one of the newer methods instead. A <b>gateway_chassis</b> may be easily configured from the command line, e.g. <b>ovn-nbctl lrp-set-gateway-chassis</b> <b></b><i>lrp</i><b> </b><i>chassis</i><b></b>.</p>
<dl> 
<dt><b>ha_chassis_group</b>: optional <b>HA_Chassis_Group</b></dt> 
<dd>Designates an <b>HA_Chassis_Group</b> to provide gateway high availability.</dd> 
<dt><b>gateway_chassis</b>: set of <b>Gateway_Chassis</b>es</dt> 
<dd>Designates one or more <b>Gateway_Chassis</b> for the logical router port.</dd>
</dl>

<p><i>Options for Physical VLAN MTU Issues:</i></p>
<p>MTU issues arise in mixing tunnels with logical networks that are bridged to a physical VLAN. For an explanation of the MTU issues, see <b>Physical VLAN MTU Issues</b> in the OVN architecture document. The following options, which are alternatives, provide solutions. Both of them cause packets to be sent over <b>localnet</b> instead of tunnels, but they differ in whether some or all packets are sent this way. The most prominent tradeoff between these options is that <b>reside-on-redirect-chassis</b> is easier to configure and that <b>redirect-type</b> performs better for east-west traffic.</p>
<dl> 
<dt><b>options : reside-on-redirect-chassis</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>true</b>, this option forces all traffic across the logical router port to pass through the gateway chassis using a hop across a <b>localnet</b> port. This changes behavior in two ways:</dd>
</dl> <ul> <li>Without this option, east-west traffic passes directly between source and destination chassis (or even within a single chassis, for co-located VMs). With this option, all east-west traffic passes through the gateway chassis.</li> <li>Without this option, traffic between the gateway chassis and other chassis is encapsulated in tunnels. With this option, traffic passes over a <b>localnet</b> interface.</li>
</ul> <dl> 
 
<dd>This option may usefully be set only on logical router ports that connect a distributed logical router to a logical switch with VIFs. It should not be set on a distributed gateway port.</dd> 
 
<dd>OVN honors this option only if the logical router has one and only one distributed gateway port and if the LRP’s peer switch has a <b>localnet</b> port.</dd> 
<dt><b>options : redirect-type</b>: optional string, either <b>bridged</b> or <b>overlay</b></dt> 
<dd>If set to <b>bridged</b> on a distributed gateway port, this option causes OVN to redirect packets to the gateway chassis over a <b>localnet</b> port instead of a tunnel. The relevant chassis must share a <b>localnet</b> port.</dd> 
 
<dd>This feature requires the administrator or the CMS to configure each participating chassis with a unique Ethernet address for the logical router by setting <b>ovn-chassis-mac-mappings</b> in the Open vSwitch database, for use by <b>ovn-controller</b>.</dd> 
 
<dd>Setting this option to <b>overlay</b> or leaving it unset has no effect. This option may usefully be set only on a distributed gateway port when there is one and only one distributed gateway port on the logical router. It is otherwise ignored.</dd> 
<dt><b>ipv6_prefix</b>: set of strings</dt> 
<dd>This column contains IPv6 prefix obtained by prefix delegation router according to RFC 3633</dd>
</dl>

<p><i>ipv6_ra_configs:</i></p>
<p>This column defines the IPv6 ND RA address mode and ND MTU Option to be included by <b>ovn-controller</b> when it replies to the IPv6 Router solicitation requests.</p>
<dl> 
<dt><b>ipv6_ra_configs : address_mode</b>: optional string</dt> 
<dd>The address mode to be used for IPv6 address configuration. The supported values are:</dd>
</dl> <ul> <li><b>slaac</b>: Address configuration using Router Advertisement (RA) packet. The IPv6 prefixes defined in the <b>Logical_Router_Port</b> table’s <b>networks</b> column will be included in the RA’s ICMPv6 option - Prefix information.</li> <li><b>dhcpv6_stateful</b>: Address configuration using DHCPv6.</li> <li><b>dhcpv6_stateless</b>: Address configuration using Router Advertisement (RA) packet. Other IPv6 options are provided by DHCPv6.</li>
</ul> <dl> 
<dt><b>ipv6_ra_configs : router_preference</b>: optional string</dt> 
<dd>Default Router Preference (PRF) indicates whether to prefer this router over other default routers (RFC 4191). Possible values are:</dd>
</dl> <ul> <li>HIGH: mapped to 0x01 in RA PRF field</li> <li>MEDIUM: mapped to 0x00 in RA PRF field</li> <li>LOW: mapped to 0x11 in RA PRF field</li>
</ul> <dl> 
<dt><b>ipv6_ra_configs : route_info</b>: optional string</dt> 
<dd>Route Info is used to configure Route Info Option sent in Router Advertisement according to RFC 4191. Route Info is a comma separated string where each field provides PRF and prefix for a given route (e.g: HIGH-aef1::11/48,LOW-aef2::11/96) Possible PRF values are:</dd>
</dl> <ul> <li>HIGH: mapped to 0x01 in RA PRF field</li> <li>MEDIUM: mapped to 0x00 in RA PRF field</li> <li>LOW: mapped to 0x11 in RA PRF field</li>
</ul> <dl> 
<dt><b>ipv6_ra_configs : mtu</b>: optional string</dt> 
<dd>The recommended MTU for the link. Default is 0, which means no MTU Option will be included in RA packet replied by ovn-controller. Per RFC 2460, the mtu value is recommended no less than 1280, so any mtu value less than 1280 will be considered as no MTU Option.</dd> 
<dt><b>ipv6_ra_configs : send_periodic</b>: optional string</dt> 
<dd>If set to true, then this router interface will send router advertisements periodically. This option has no effect if <b>ipv6_ra_configs:address_mode</b> is not set. The default is false.</dd> 
<dt><b>ipv6_ra_configs : max_interval</b>: optional string</dt> 
<dd>The maximum number of seconds to wait between sending periodic router advertisements. This option has no effect if <b>ipv6_ra_configs:send_periodic</b> is false. The default is 600.</dd> 
<dt><b>ipv6_ra_configs : min_interval</b>: optional string</dt> 
<dd>The minimum number of seconds to wait between sending periodic router advertisements. This option has no effect if <b>ipv6_ra_configs:send_periodic</b> is false. The default is one-third of <b>ipv6_ra_configs:max_interval</b>, i.e. 200 seconds if that key is unset.</dd> 
<dt><b>ipv6_ra_configs : rdnss</b>: optional string</dt> 
<dd>IPv6 address of RDNSS server announced in RA packets. At the moment OVN supports just one RDNSS server.</dd> 
<dt><b>ipv6_ra_configs : dnssl</b>: optional string</dt> 
<dd>DNS Search List announced in RA packets. Multiple DNS Search List must be ’comma’ separated (e.g. &quot;a.b.c, d.e.f&quot;)</dd>
</dl>

<p><i>Options:</i></p>
<p>Additional options for the logical router port.</p>
<dl> 
<dt><b>options : mcast_flood</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>true</b>, multicast traffic (including reports) are unconditionally forwarded to the specific port.</dd> 
 
<dd>This option applies when the port is part of a logical router which has <b>options</b>:mcast_relay set to <b>true</b>.</dd> 
 
<dd>Default: <b>false</b>.</dd> 
<dt><b>options : requested-tnl-key</b>: optional string, containing an integer, in range 1 to 32,767</dt> 
<dd>Configures the port binding tunnel key for the port. Usually this is not needed because <b>ovn-northd</b> will assign an unique key for each port by itself. However, if it is configured, <b>ovn-northd</b> honors the configured value.</dd> 
<dt><b>options : prefix_delegation</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>true</b>, enable IPv6 prefix delegation state machine on this logical router port (RFC3633). IPv6 prefix delegation is available just on a gateway router or on a gateway router port.</dd> 
<dt><b>options : prefix</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>If set to <b>true</b>, this interface will receive an IPv6 prefix according to RFC3663</dd> 
<dt><b>options : route_table</b>: optional string</dt> 
<dd>Designates lookup for <b>Logical_Router_Static_Routes</b> with the specified <b>route_table</b> value. See detailed explanation for routes lookup behavior in <b>Logical_Router_Static_Route:route_table</b> field description.</dd> 
<dt><b>options : gateway_mtu</b>: optional string, containing an integer, in range 68 to 65,535</dt> 
<dd>If set, logical flows will be added to router pipeline to check packet length. If packet length is greater than the value set, ICMPv4 type 3 (Destination Unreachable) code 4 (Fragmentation Needed and Don’t Fragment was Set) or ICMPv6 type 2 (Packet Too Big) code 0 (no route to destination) packets will be generated. This allows for Path MTU Discovery.</dd> 
<dt><b>options : routing-protocol-redirect</b>: optional string</dt> 
<dd>This option expects a name of a Logical Switch Port that’s present in the peer’s Logical Switch. If set, it causes any traffic that’s destined for Logical Router Port’s IP addresses (including its IPv6 LLA) and the ports associated with routing protocols defined ip <b>routing-protocols</b> option, to be redirected to the specified Logical Switch Port. This allows external routing daemons to be bound to a port in OVN’s Logical Switch and act as if they were listening on Logical Router Port’s IP addresses.</dd> 
 
<dd>When used with dynamic routing (when <b>options:dynamic-routing</b> is set to <b>true</b>), if the specified Logical Switch Port is bound locally and connected to a veth pair, <b>ovn-controller</b> is able to automatically discover the peer interface name and use it for route learning. This removes the need to manually configure <b>options:dynamic-routing-port-name</b> and/or <b>external_ids:dynamic-routing-port-mapping</b> for veth-based routing daemon integrations. If those options are set they always take precedence over auto-discovery.</dd> 
 
<dd>The auto-discovery feature relies on the peer interface index being reported in the <b>Open_vSwitch</b> <b>Interface</b> table <b>status:peer_ifindex</b> key, which is only populated for veth devices on Linux systems by a sufficiently recent version of Open vSwitch. If the bound interface is not a veth device, if the peer cannot be resolved, or if OVS does not report <b>status:peer_ifindex</b>, the system will fallback to learning routes from all interfaces on the Logical Router Port.</dd> 
<dt><b>options : routing-protocols</b>: optional string</dt> 
<dd>This option expects a comma-separated list of routing, and routing-related protocols, whose control plane traffic will be redirected to a port specified in <b>routing-protocol-redirect</b> option. Currently supported options are:</dd>
</dl> <ul> <li><b>BGP</b> (forwards TCP port 179)</li> <li><b>BFD</b> (forwards UDP port 3784)</li>
</ul> <dl> 
 
<dd>Note that for BGP to work in &quot;unnumbered mode&quot; (advertising IPv4 routes over IPv6 network, with automatic on-link peer discovery), Logical Router Port needs to enable sending of periodic IPv6 Router Announcements (see the <b>ipv6_ra_configs:send_periodic</b>). Recommended minimal configuration of periodic RAs for BGP unnumbered:</dd>
</dl> <ul> <li><b>ipv6_ra_configs:address_mode</b> = <b>slaac</b> (Any valid value is OK, but the option needs to be set)</li> <li><b>ipv6_ra_configs:send_periodic</b> = <b>true</b></li> <li><b>ipv6_ra_configs:max_interval</b> = <b>10</b></li> <li><b>ipv6_ra_configs:min_interval</b> = <b>5</b></li>
</ul><p>Feel free to adjust max and min interval values, but be aware that they influence speed at which the initial BGP session is established. With the above values, the session will be established in 5 to 10 seconds. Please refer to RFC 8950 for more details about advertising IPv4 networks over IPv6 next-hop addresses.</p><dl> 
<dt><b>options : gateway_mtu_bypass</b>: optional string</dt> 
<dd>When configured, represents a match expression, in the same expression language used for the <b>match</b> column in the OVN Southbound database’s <b>Logical_Flow</b> table. Packets matching this expression will bypass the length check configured through the <b>options:gateway_mtu</b> option.</dd> 
<dt><b>options : ic-route-tag</b>: optional string</dt> 
<dd>This option expects a name of a route-tag that’s present in the Logical Router Port. If set, it causes any route advertised by the Logical Router Port to include the <b>route-tag</b> in the <b> external_ids </b> register of the advertised route entry in the <b>Route</b> table of the <b>OVN_IC_Southbound</b> database. This allows to tag and filter route tags in the process of advertising and learning routes in <b>ovn-ic</b> daemon.</dd> 
<dt><b>options : ic-route-filter-tag</b>: optional string</dt> 
<dd>This option expects a name of a filtered route-tag that’s present in the Logical Router Port. If set, it causes any route learned by the Logical Router Port with the <b>route-tag</b> present in the external_ids register of the advertised route entry in the <b>Route</b> table of the <b>OVN_IC_Southbound</b> database, will be filtered and not learned by the <b>ovn-ic</b> daemon.</dd> 
 
<dd>This option is deprecated and will be removed in the 28.09 release. Use <b>options:ic-route-learn-tag-rules</b> instead, which supports more than one route tag and which, when set, causes this option to be ignored.</dd> 
<dt><b>options : ic-route-learn-tag-rules</b>: optional string</dt> 
<dd>This option controls, based on route tags, which routes the <b>ovn-ic</b> daemon learns through this Logical Router Port. It expects a value in one of the following two forms, where <b>tags</b> is a comma-separated list of route-tag names, for example <b>allow:vpc1,vpc2</b>:</dd>
</dl> <ul> <li><b>allow:tags</b> - only routes whose <b>ic-route-tag</b> matches one of the listed tags are learned. Every other route, including routes that carry no <b>ic-route-tag</b> at all, is not learned.</li> <li><b>block:tags</b> - routes whose <b>ic-route-tag</b> matches one of the listed tags are not learned. Every other route, including routes that carry no <b>ic-route-tag</b> at all, is learned.</li>
</ul> <dl> 
 
<dd>The <b>ic-route-tag</b> of a route is the one present in the <b>external_ids</b> register of the advertised route entry in the <b>Route</b> table of the <b>OVN_IC_Southbound</b> database. As commas separate the tags, a route tag cannot contain a comma. Values that use neither the <b>allow:</b> nor the <b>block:</b> prefix, as well as values with an empty tag list, are invalid and are ignored (no route is filtered by this option).</dd> 
 
<dd>The two forms are mutually exclusive: only the leading prefix is honored and everything after it is a route tag name. In <b>allow:vpc1,block:vpc2</b>, for example, the allowed tags are <b>vpc1</b> and <b>block:vpc2</b>.</dd> 
 
<dd>This option supersedes the deprecated <b>options:ic-route-filter-tag</b> option: whenever a valid value is set here, the route tags to learn are the ones defined by this option only and <b>options:ic-route-filter-tag</b> is ignored.</dd> 
<dt><b>options : requested-chassis</b>: optional string</dt> 
<dd>If set, identifies a specific chassis (by name or hostname) that is allowed to bind this port. This option is valid only for chassis that have <b>options:is-remote=true</b>, in other words for chassis that are in different Availability zone. The option accepts only single value.</dd> 
 
<dd>By assigning remote chassis the <b>Logical_Router</b> gains status of <b>Transit Router</b> see <b>Logical_Router</b> table for more details.</dd> 
<dt><b>options : requested-encap-ip</b>: optional string</dt> 
<dd>Requests the encapsulation IP address for the port binding. If set, <b>ovn-northd</b> uses this IP to select the <b>Encap</b> entry written to <b>encap</b>. This is intended for ports without a local OVS interface, e.g. remote transit router ports in ovn-kubernetes interconnect mode.</dd> 
<dt><b>options : dynamic-routing-redistribute</b>: optional string</dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> on the respective Logical_Router is set to <b>true</b>.</dd> 
 
<dd>This is a list of elements separated by <b>,</b>.</dd> 
 
<dd>If <b>connected</b> is in the list then northd will synchronize all &quot;connected&quot; routes to the southbound <b>Advertised_Route</b> table. &quot;Connected&quot; here means routes implicitly created by networks associated with the LRPs.</dd> 
 
<dd>If <b>connected-as-host</b> is in the list then northd will enumerate all actively used individual IPs of a &quot;connected&quot; route and announce these IPs as host routes instead of announcing the subnet. This includes LSP and LRP addresses on the network as well as NAT entries of remove Logical_Routers on this network. Setting this implies the setting <b>connected</b>. This setting can be used to:</dd>
</dl> <ul> <li>allow the fabric outside of OVN to drop traffic towards IP addresses that are not actually used. This traffic would otherwise hit this LR and then be dropped.</li> <li>If this LR has multiple LRPs connected to the fabric on different chassis: allows the fabric outside of OVN to steer packets to the chassis which already hosts this backing ip address.</li>
</ul> <dl> 
 
<dd>If <b>static</b> is in the list then northd will synchronize all <b>Logical_Router_Static_Route</b> to the southbound <b>Advertised_Route</b> table.</dd> 
 
<dd>If <b>lb</b> is in the list then northd will create entries in <b>Advertised_Route</b> table for each Load Balancer VIP on this port’s router, and it’s neighboring routers. Neighboring routers are those that are either directly connected to this Logical Router Port, or those that are connected via shared Logical Switch.</dd> 
 
<dd>If <b>nat</b> is in the list then northd will create entries in <b>Advertised_Route</b> table for each NAT’s external IP on this port’s router, and it’s neighboring routers. Neighboring routers are those that are either directly connected to this Logical Router Port, or those that are connected via shared Logical Switch.</dd> 
 
<dd>If <b>hub-spoke</b> is in the list then northd will synchronize dynamic routes learned through OVN-IC from other routers into the <b>Advertised_Route</b> table, enabling hub-and-spoke propagation.</dd> 
 
<dd>If not set the value from <b>options:dynamic-routing-redistribute</b> on the Logical_Router will be used.</dd> 
<dt><b>options : dynamic-routing-advertise</b>: optional string</dt> 
<dd>If the CMS sets <b>options:dynamic-routing-redistribute</b> to <b>connected-as-host</b>, this parameter is used by the CMS to enable/disable the advertisement of the current host IP via the <b>Advertised_Route</b> table. Default: <b>true</b>.</dd> 
<dt><b>options : dynamic-routing-redistribute-local-only</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> is set to <b>true</b>.</dd> 
 
<dd>This controls whether <b>ovn-controller</b> will advertise <b>Advertised_Route</b> records only on the chassis where their <b>tracked_port</b> is bound.</dd> 
 
<dd>If not set the value from <b>options:dynamic-routing-redistribute-local-only</b> on the <b>Logical_Router</b> will be used.</dd> 
<dt><b>options : dynamic-routing-maintain-vrf</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> on the respective Logical_Router is set to <b>true</b>.</dd> 
 
<dd>If this LRP is bound to a specific chassis then the ovn-controller of this chassis will maintain a vrf. This vrf will contain all the routes that should be announced from this LRP. Unless <b>options:dynamic-routing-vrf-name</b> is set the vrf will be named &quot;ovnvrf&quot; with the <b>options:dynamic-routing-vrf-id</b> or datapath id of the Logical Router appended to it.</dd> 
 
<dd>If the setting is not set or false the ovn-controller will expect this VRF to already exist. Some tooling outside of OVN needs to ensure this.</dd> 
 
<dd>The VRF table ID is the same as the tunnel key of the Logical_Router datapath. If this setting is false the tooling outside of OVN needs to ensure that this is the case.</dd> 
<dt><b>options : dynamic-routing-port-name</b>: optional string</dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> on the respective Logical_Router is set to <b>true</b>. Only learn routes associated with the interface locally bound to the LSP or LRP specified here. This allows a single chassis to learn different routes on separate LRPs bound to this chassis. This is usefully e.g. in the case of a chassis with multiple links towards the network fabric where all of them run BGP individually. This option allows to have a 1:1 mapping between a single LRP and an individual link. If the port referenced by this name is bound locally on the ovn-controller we lookup the linux interface name of this port. This interface name is then used for the route filtering, so only routes that have this interface as nexthop will be learned. As there might not always be such a port bound on the ovn-controller this value can also be an arbitrary string. The ovn-controller will lookup the port name in the local <b>external_ids:dynamic-routing-port-mapping</b>. This is a list separated by <b>,</b> that contains <b>port=interfacename</b> pairs. If a match is found in there the configured interface name is used instead of the autodiscovery. Also it is then irrelevant if the port is bound locally.</dd> 
<dt><b>options : ic-route-filter-adv</b>: optional string</dt> 
<dd>This option expects list of CIDRs delimited by &quot;,&quot; that’s present in the Logical Router Port. A route will be advertised if the route’s prefix belongs to any of the CIDRs listed. This allows to filter CIDR prefixes in the process of advertising routes in <b>ovn-ic</b> daemon.</dd> 
<dt><b>options : ic-route-filter-learn</b>: optional string</dt> 
<dd>This option expects list of CIDRs delimited by &quot;,&quot; that’s present in the Logical Router Port. A route will be learned if the route’s prefix belongs to any of the CIDRs listed. This allows to filter CIDR prefixes in the process of learning routes in <b>ovn-ic</b> daemon.</dd> 
<dt><b>options : ic-route-deny-adv</b>: optional string</dt> 
<dd>This option expects list of CIDRs delimited by &quot;,&quot; that’s present in the Logical Router Port. A route will not be advertised if the route’s prefix belongs to any of the CIDRs listed. This allows to filter CIDR prefixes in the process of advertising routes in <b>ovn-ic</b> daemon.</dd> 
<dt><b>options : ic-route-deny-learn</b>: optional string</dt> 
<dd>This option expects list of CIDRs delimited by &quot;,&quot; that’s present in the Logical Router Port. A route will not be learned if the route’s prefix belongs to any of the CIDRs listed. This allows to filter CIDR prefixes in the process of learning routes in <b>ovn-ic</b> daemon.</dd> 
<dt><b>options : ic-route-ipv4-next-hop-ipv6</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Overrides the <b>ic-route-ipv4-next-hop-ipv6</b> option of the <b>Logical_Router</b> for routes advertised through this transit port. When <b>true</b>, IPv4 routes are advertised using this port’s IPv6 address as next hop (&quot;IPv4 over IPv6&quot;); when <b>false</b>, the IPv4 next hop is used. If unset, the Logical Router option applies.</dd> 
<dt><b>options : dynamic-routing-no-learning</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Only relevant if <b>options:dynamic-routing</b> is set to <b>true</b>.</dd> 
 
<dd>This option disables route learning on a specific router port and will also remove learned routes. It also has priority over the router version of this option.</dd>
</dl>

<p><i>Attachment:</i></p>
<p>A given router port serves one of two purposes:</p> <ul> <li>To attach a logical switch to a logical router. A logical router port of this type is referenced by exactly one <b>Logical_Switch_Port</b> of type <b>router</b>. The value of <b>name</b> is set as <b>router-port</b> in column <b>options</b> of <b>Logical_Switch_Port</b>. In this case <b>peer</b> column is empty.</li> <li>To connect one logical router to another. This requires a pair of logical router ports, each connected to a different router. Each router port in the pair specifies the other in its <b>peer</b> column. No <b>Logical_Switch</b> refers to the router port.</li>
</ul> <dl> 
<dt><b>peer</b>: optional string</dt> 
<dd>For a router port used to connect two logical routers, this identifies the other router port in the pair by <b>name</b>.</dd> 
 
<dd>For a router port attached to a logical switch, this column is empty.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd> 
 
<dd>The <b>ovn-northd</b> program copies all these pairs into the <b>external_ids</b> column of the <b>Port_Binding</b> table in <b>OVN_Southbound</b> database.</dd>
</dl>

<p><i>Status:</i></p>
<p>Additional status about the logical router port.</p>
<dl> 
<dt><b>status : hosting-chassis</b>: optional string</dt> 
<dd>This option is populated by <b>ovn-northd</b>.</dd> 
 
<dd>When a distributed gateway port is bound to a location in the OVN Southbound database <b>Port_Binding</b> <b>ovn-northd</b> will populate this key with the name of the Chassis that is currently hosting this port.</dd>
</dl> <h2>Logical_Router_Static_Route TABLE</h2>
<p>Each record represents a static route.</p>
<p>When multiple routes match a packet, the longest-prefix match is chosen. For a given prefix length, a <b>dst-ip</b> route is preferred over a <b>src-ip</b> route.</p>
<p>When there are ECMP routes, i.e. multiple routes with same prefix and policy, one of them will be selected based on the 5-tuple hashing of the packet header.</p> <h3>Summary:</h3>
<dl> 
<dt><b>ip_prefix</b></dt> 
<dd>string</dd> 
<dt><b>policy</b></dt> 
<dd>optional string, either <b>dst-ip</b> or <b>src-ip</b></dd> 
<dt><b>nexthop</b></dt> 
<dd>string</dd> 
<dt><b>output_port</b></dt> 
<dd>optional string</dd> 
<dt><b>bfd</b></dt> 
<dd>optional weak reference to <b>BFD</b></dd> 
<dt><b>selection_fields</b></dt> 
<dd>set of strings, one of <b>eth_dst</b>, <b>eth_src</b>, <b>ip_dst</b>, <b>ip_proto</b>, <b>ip_src</b>, <b>ipv6_dst</b>, <b>ipv6_src</b>, <b>tp_dst</b>, or <b>tp_src</b></dd> 
<dt><b>route_table</b></dt> 
<dd>string</dd> 
<dt><b>external_ids : ic-learned-route</b></dt> 
<dd>optional string</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl><dl> 
<dt><i>Common options:</i></dt> 

</dl>
<dl> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>options : ecmp_symmetric_reply</b></dt> 
<dd>optional string</dd> 
<dt><b>options : origin</b></dt> 
<dd>optional string</dd> 
<dt><b>options : dynamic-routing-advertise</b></dt> 
<dd>optional string</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>ip_prefix</b>: string</dt> 
<dd>IP prefix of this route (e.g. 192.168.100.0/24).</dd> 
<dt><b>policy</b>: optional string, either <b>dst-ip</b> or <b>src-ip</b></dt> 
<dd>If it is specified, this setting describes the policy used to make routing decisions. This setting must be one of the following strings:</dd>
</dl> <ul> <li><b>src-ip</b>: This policy sends the packet to the <b>nexthop</b> when the packet’s source IP address matches <b>ip_prefix</b>.</li> <li><b>dst-ip</b>: This policy sends the packet to the <b>nexthop</b> when the packet’s destination IP address matches <b>ip_prefix</b>.</li>
</ul> <dl> 
 
<dd>If not specified, the default is <b>dst-ip</b>.</dd> 
<dt><b>nexthop</b>: string</dt> 
<dd>Nexthop IP address for this route. Nexthop IP address should be the IP address of a connected router port or the IP address of a logical port or can be set to <b>discard</b> for dropping packets which match the given route.</dd> 
<dt><b>output_port</b>: optional string</dt> 
<dd>The name of the <b>Logical_Router_Port</b> via which the packet needs to be sent out. This is optional and when not specified, OVN will automatically figure this out based on the <b>nexthop</b>. When this is specified and there are multiple IP addresses on the router port and none of them are in the same subnet of <b>nexthop</b>, OVN chooses the first IP address as the one via which the <b>nexthop</b> is reachable.</dd> 
<dt><b>bfd</b>: optional weak reference to <b>BFD</b></dt> 
<dd>Reference to <b>BFD</b> row if the route has associated a BFD session</dd> 
<dt><b>selection_fields</b>: set of strings, one of <b>eth_dst</b>, <b>eth_src</b>, <b>ip_dst</b>, <b>ip_proto</b>, <b>ip_src</b>, <b>ipv6_dst</b>, <b>ipv6_src</b>, <b>tp_dst</b>, or <b>tp_src</b></dt> 
<dd>ECMP routes use OpenFlow groups of type <b>select</b> to pick a nexthop among the list of available nexthops. OVS supports two selection methods: <b>dp_hash</b> and <b>hash</b> for hash computation and selecting the buckets of a group. OVN by default uses <b>dp_hash</b>. In order to use the <b>hash</b> selection method, specify the allowed match fields in selection fields. Please see the OVS documentation (man ovs-ofctl) for more details on selection methods and fields.</dd> 
 
<dd>To match on Layer 4 ports use <b>tp_src</b> and <b>tp_dst</b>. This match is applicable only for TCP, UDP, SCTP and will be ignored for all other IP packets. When matching on Layer 4 ports, match on ip_proto will be implicitly added in the select action.</dd> 
 
<dd>Example: <b>{ip_proto,ip_src,ip_dst}</b> for a 3-tuple match. Example: <b>{ip_proto,ipv6_src,ipv6_dst}</b> for an IPv6 match. Example: <b>{ip_proto,ip_src,ip_dst,tp_src,tp_dst}</b>. Example: <b>{ip_src,ip_dst,ipv6_src,ipv6_dst,tp_src,tp_dst}</b>.</dd> 
<dt><b>route_table</b>: string</dt> 
<dd>Specify any string to assign a route to a separate routing table. When a Logical Router Port has a configured value in <b>options:route_table</b>, only static routes with the same routing table value are considered. A more detailed description of the route lookup behavior is provided below:</dd> 
 
<dd>When a packet enters Logical Router (<b>LR</b>), it examines the following list of routes:</dd>
</dl> <ul> <li>All routes to directly connected networks of the <b>LR</b> (including networks that are learned from other availability zones within the same <b>LR</b> through OVN-IC).</li> <li>All static routes of the <b>LR</b> that have the same <b>route_table</b> field value as that of the Logical Router Port’s <b>options:route_table</b> (If the option is absent, static routes with an empty <b>route_table</b> field are considered).</li>
</ul> <dl> 
 
<dd>From the resulting list of routes, the route with the longest prefix match takes precedence over others.</dd> 
<dt><b>external_ids : ic-learned-route</b>: optional string</dt> 
<dd><b>ovn-ic</b> populates this key if the route is learned from the global <b>OVN_IC_Southbound</b> database. In this case the value will be set to the uuid of the row in <b>Route</b> table of the <b>OVN_IC_Southbound</b> database.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl>

<p><i>Common options:</i></p>
<dl> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>This column provides general key/value settings. The supported options are described individually below.</dd> 
<dt><b>options : ecmp_symmetric_reply</b>: optional string</dt> 
<dd>If true, then</dd>
</dl> <ul> <li>New ingress-originated traffic that arrives over this route will have its reply traffic bypass ECMP route selection and will be sent out this route instead.</li> <li>For the egress-originated traffic, the ingress reply traffic route gets saved. And the subsequent traffic will bypass ECMP route selection and instead be sent out the same route.</li>
</ul> <dl> 
 
<dd>Note that this option overrides any rules set in the <b>Logical_Router_policy</b> table. This option only works on gateway routers (routers that have <b>options:chassis</b> set).</dd> 
<dt><b>options : origin</b>: optional string</dt> 
<dd>In case ovn-interconnection has been learned this route, it will have its origin set: either &quot;connected&quot; or &quot;static&quot;. This key is supposed to be written only by <b>ovn-ic</b> daemon. ovn-northd then checks this value when generating Logical Flows. <b>Logical_Router_Static_Route</b> records with same <b>ip_prefix</b> within same Logical Router will have next lookup order based on <b>origin</b> key value:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>connected</dd> 
<dt>2.</dt> 
<dd>static</dd>
</dl> <dl> 
<dt><b>options : dynamic-routing-advertise</b>: optional string</dt> 
<dd>If the CMS sets <b>options:dynamic-routing-redistribute</b> to <b>static</b>, this parameter can be used to enable/disable the advertisement of the current static route via the <b>Advertised_Route</b> table. Default: <b>true</b>.</dd>
</dl> <h2>Logical_Router_Policy TABLE</h2>
<p>Each row in this table represents one routing policy for a logical router that points to it through its <b>policies</b> column. The <b>action</b> column for the highest-<b>priority</b> matching row in this table determines a packet’s treatment. If no row matches, packets are allowed by default. (Default-deny treatment is possible: add a rule with <b>priority</b> 0, <b>1</b> as <b>match</b>, and <b>drop</b> as <b>action</b>.)</p> <h3>Summary:</h3>
<dl> 
<dt><b>priority</b></dt> 
<dd>integer, in range 0 to 32,767</dd> 
<dt><b>chain</b></dt> 
<dd>optional string</dd> 
<dt><b>match</b></dt> 
<dd>string</dd> 
<dt><b>action</b></dt> 
<dd>string, one of <b>allow</b>, <b>drop</b>, <b>jump</b>, or <b>reroute</b></dd> 
<dt><b>jump_chain</b></dt> 
<dd>optional string</dd> 
<dt><b>nexthop</b></dt> 
<dd>optional string</dd> 
<dt><b>nexthops</b></dt> 
<dd>set of strings</dd> 
<dt><b>output_port</b></dt> 
<dd>optional weak reference to <b>Logical_Router_Port</b></dd> 
<dt><b>bfd_sessions</b></dt> 
<dd>set of weak reference to <b>BFD</b>s</dd> 
<dt><b>options : pkt_mark</b></dt> 
<dd>optional string</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>priority</b>: integer, in range 0 to 32,767</dt> 
<dd>The routing policy’s priority. Rules with numerically higher priority take precedence over those with lower. A rule is uniquely identified by the priority, chain and match string.</dd> 
<dt><b>chain</b>: optional string</dt> 
<dd>The routing policy rule’s chain name. Only rules with empty chain name are traversed by default. Other chains are traversed as response to jump action.</dd> 
<dt><b>match</b>: string</dt> 
<dd>The packets that the routing policy should match, in the same expression language used for the <b>match</b> column in the OVN Southbound database’s <b>Logical_Flow</b> table.</dd> 
 
<dd>By default all traffic is allowed. When writing a more restrictive policy, it is important to remember to allow flows such as ARP and IPv6 neighbor discovery packets.</dd> 
<dt><b>action</b>: string, one of <b>allow</b>, <b>drop</b>, <b>jump</b>, or <b>reroute</b></dt> 
<dd>The action to take when the routing policy matches:</dd>
</dl> <ul> <li><b>allow</b>: Forward the packet.</li> <li><b>drop</b>: Silently drop the packet.</li> <li><b>reroute</b>: Reroute packet to <b>nexthop</b> or <b>nexthops</b>.</li> <li><b>jump</b>: Start examining rules that have the same <b>chain</b> value as specified in <b>jump_chain</b>.</li>
</ul> <dl> 
<dt><b>jump_chain</b>: optional string</dt> 
<dd>The routing policy rule’s chain name selected to be examined next.</dd> 
<dt><b>nexthop</b>: optional string</dt> 
<dd>Note: This column is deprecated in favor of <b>nexthops</b> and is ignored by northd.</dd> 
 
<dd>Next-hop IP address for this route, which should be the IP address of a connected router port or the IP address of a logical port.</dd> 
<dt><b>nexthops</b>: set of strings</dt> 
<dd>Next-hop ECMP IP addresses for this route. Each IP in the list should be the IP address of a connected router port or the IP address of a logical port.</dd> 
 
<dd>One IP from the list is selected as next hop.</dd> 
<dt><b>output_port</b>: optional weak reference to <b>Logical_Router_Port</b></dt> 
<dd>The <b>Logical_Router_Port</b> via which the packet needs to be sent out. This is optional and when not specified, OVN will automatically figure this out based on the <b>nexthops</b> column. When this is specified and there are multiple IP addresses on the router port and none of them are in the same subnet of <b>nexthops</b>, OVN chooses the first IP address as the one via which the <b>nexthops</b> are reachable. NOTE: for now OVN does not support configuring the output port on ECMP reroute policies (with more than one value in the <b>nexthops</b> column).</dd> 
<dt><b>bfd_sessions</b>: set of weak reference to <b>BFD</b>s</dt> 
<dd>Reference to <b>BFD</b> row if the route policy has associated some BFD sessions.</dd> 
<dt><b>options : pkt_mark</b>: optional string</dt> 
<dd>Marks the packet with the value specified when the router policy is applied. CMS can inspect this packet marker and take some decisions if desired. This value is not preserved when the packet goes out on the wire.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>NAT TABLE</h2>
<p>Each record represents a NAT rule.</p> <h3>Summary:</h3>
<dl> 
<dt><b>type</b></dt> 
<dd>string, one of <b>dnat</b>, <b>dnat_and_snat</b>, or <b>snat</b></dd> 
<dt><b>external_ip</b></dt> 
<dd>string</dd> 
<dt><b>external_mac</b></dt> 
<dd>optional string</dd> 
<dt><b>external_port_range</b></dt> 
<dd>string</dd> 
<dt><b>logical_ip</b></dt> 
<dd>string</dd> 
<dt><b>logical_port</b></dt> 
<dd>optional string</dd> 
<dt><b>allowed_ext_ips</b></dt> 
<dd>optional <b>Address_Set</b></dd> 
<dt><b>exempted_ext_ips</b></dt> 
<dd>optional <b>Address_Set</b></dd> 
<dt><b>gateway_port</b></dt> 
<dd>optional weak reference to <b>Logical_Router_Port</b></dd> 
<dt><b>match</b></dt> 
<dd>string</dd> 
<dt><b>priority</b></dt> 
<dd>integer, in range 0 to 32,767</dd> 
<dt><b>options : stateless</b></dt> 
<dd>optional string</dd> 
<dt><b>options : stateless_icmp_helper</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>options : add_route</b></dt> 
<dd>optional string</dd> 
<dt><b>options : dynamic-routing-advertise</b></dt> 
<dd>optional string</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>type</b>: string, one of <b>dnat</b>, <b>dnat_and_snat</b>, or <b>snat</b></dt> 
<dd>Type of the NAT rule.</dd>
</dl> <ul> <li>When <b>type</b> is <b>dnat</b>, the externally visible IP address <b>external_ip</b> is DNATted to the IP address <b>logical_ip</b> in the logical space.</li> <li>When <b>type</b> is <b>snat</b>, IP packets with their source IP address that either matches the IP address in <b>logical_ip</b> or is in the network provided by <b>logical_ip</b> is SNATed into the IP address in <b>external_ip</b>.</li> <li>When <b>type</b> is <b>dnat_and_snat</b>, the externally visible IP address <b>external_ip</b> is DNATted to the IP address <b>logical_ip</b> in the logical space. In addition, IP packets with the source IP address that matches <b>logical_ip</b> is SNATed into the IP address in <b>external_ip</b>.</li>
</ul> <dl> 
<dt><b>external_ip</b>: string</dt> 
<dd>An IPv4 address.</dd> 
<dt><b>external_mac</b>: optional string</dt> 
<dd>A MAC address.</dd> 
 
<dd>This is only used on the gateway port on distributed routers. This must be specified in order for the NAT rule to be processed in a distributed manner on all chassis. If this is not specified for a NAT rule on a distributed router, then this NAT rule will be processed in a centralized manner on the gateway port instance on the gateway chassis.</dd> 
 
<dd>This MAC address must be unique on the logical switch that the gateway port is attached to. If the MAC address used on the <b>logical_port</b> is globally unique, then that MAC address can be specified as this <b>external_mac</b>.</dd> 
<dt><b>external_port_range</b>: string</dt> 
<dd>L4 source port range</dd> 
 
<dd>Range of ports, from which a port number will be picked that will replace the source port of to be NATed packet. This is basically PAT (port address translation).</dd> 
 
<dd>Value of the column is in the format, port_lo-port_hi. For example: external_port_range : &quot;1-30000&quot;</dd> 
 
<dd>Valid range of ports is 1-65535.</dd> 
<dt><b>logical_ip</b>: string</dt> 
<dd>An IPv4 network (e.g 192.168.1.0/24) or an IPv4 address.</dd> 
<dt><b>logical_port</b>: optional string</dt> 
<dd>The name of the logical port where the <b>logical_ip</b> resides.</dd> 
 
<dd>This is only used on distributed routers. This must be specified in order for the NAT rule to be processed in a distributed manner on all chassis. If this is not specified for a NAT rule on a distributed router, then this NAT rule will be processed in a centralized manner on the gateway port instance on the gateway chassis.</dd> 
<dt><b>allowed_ext_ips</b>: optional <b>Address_Set</b></dt> 
<dd>It represents Address Set of external ips that NAT rule is applicable to. For SNAT type NAT rules, this refers to destination addresses. For DNAT type NAT rules, this refers to source addresses.</dd> 
 
<dd>This configuration overrides the default NAT behavior of applying a rule solely based on internal IP. Without this configuration, NAT happens without considering the external IP (i.e dest/source for snat/dnat type rule). With this configuration NAT rule is applied ONLY if external ip is in the input Address Set.</dd> 
<dt><b>exempted_ext_ips</b>: optional <b>Address_Set</b></dt> 
<dd>It represents Address Set of external ips that NAT rule is NOT applicable to. For SNAT type NAT rules, this refers to destination addresses. For DNAT type NAT rules, this refers to source addresses.</dd> 
 
<dd>This configuration overrides the default NAT behavior of applying a rule solely based on internal IP. Without this configuration, NAT happens without considering the external IP (i.e dest/source for snat/dnat type rule). With this configuration NAT rule is NOT applied if external ip is in the input Address Set.</dd> 
 
<dd>If there are NAT rules in a logical router with overlapping IP prefixes (including /32), then usage of <i>exempted_ext_ips</i> should be avoided in following scenario. a. SNAT rule (let us say RULE1) with logical_ip PREFIX/MASK (let us say 50.0.0.0/24). b. SNAT rule (let us say RULE2) with logical_ip PREFIX/MASK+1 (let us say 50.0.0.0/25). c. Now, if exempted_ext_ips is associated with RULE2, then a logical ip which matches both 50.0.0.0/24 and 50.0.0.0/25 may get the RULE2 applied to it instead of RULE1.</dd> 
 
<dd><i>allowed_ext_ips</i> and <i>exempted_ext_ips</i> are mutually exclusive to each other. If both Address Sets are set for a rule, then the NAT rule is not considered.</dd> 
<dt><b>gateway_port</b>: optional weak reference to <b>Logical_Router_Port</b></dt> 
<dd>A distributed gateway port in the <b>Logical_Router_Port</b> table where the NAT rule needs to be applied.</dd> 
 
<dd>When multiple distributed gateway ports are configured on a <b>Logical_Router</b>, applying a NAT rule at each of the distributed gateway ports might not be desired. Consider the case where a logical router has 2 distributed gateway port, one with <b>networks</b> <b>50.0.0.10/24</b> and the other with <b>networks</b> <b>60.0.0.10/24</b>. If the logical router has a NAT rule of <b>type</b> <b>snat</b>, <b>logical_ip</b> <b>10.1.1.0/24</b> and <b>external_ip</b> <b>50.1.1.20/24</b>, the rule needs to be selectively applied on matching packets entering/leaving through the distributed gateway port with <b>networks</b> <b>50.0.0.10/24</b>.</dd> 
 
<dd>When a logical router has multiple distributed gateway ports and this column is not set for a NAT rule, then the rule will be applied at the distributed gateway port which is in the same network as the <b>external_ip</b> of the NAT rule, if such a router port exists. If logical router has a single distributed gateway port and this column is not set for a NAT rule, the rule will be applied at the distributed gateway port even if the router port is not in the same network as the <b>external_ip</b> of the NAT rule.</dd> 
<dt><b>match</b>: string</dt> 
<dd>The packets that the NAT rules should match, in addition to the match that is created based on the NAT type, in the same expression language used for the <b>match</b> column in the OVN Southbound database’s <b>Logical_Flow</b> table. This allows for more fine-grained control over the NAT rule.</dd> 
<dt><b>priority</b>: integer, in range 0 to 32,767</dt> 
<dd>The NAT rule’s priority. Rules with numerically higher priority take precedence over those with lower. The priority is taken into account only if the <b>match</b> is defined.</dd> 
<dt><b>options : stateless</b>: optional string</dt> 
<dd>Indicates if a dnat_and_snat rule should lead to connection tracking state or not.</dd> 
<dt><b>options : stateless_icmp_helper</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Applies only to stateless <b>dnat_and_snat</b> rules (that is, NATs with <b>options:stateless</b> set to <b>true</b>) on IPv4 addresses. Defaults to <b>true</b>.</dd> 
 
<dd>A stateless DNAT rule rewrites only the outer IPv4 destination of inbound packets. For an inbound ICMPv4 error (for example a <b>Fragmentation Needed</b> message generated for Path MTU discovery, RFC 1191, or a <b>Time Exceeded</b> message generated for a traceroute probe), the original packet embedded in the ICMP payload still carries the external, post-NAT IP as its source. When the error reaches the downstream logical switch, conntrack cannot correlate the embedded tuple with the tracked outgoing flow, the packet is marked <b>ct.inv</b> and dropped by the ACL stage, and PMTU discovery and traceroute break.</dd> 
 
<dd>When this option is <b>true</b>, <b>ovn-northd</b> emits an additional, higher-priority logical flow in the router ingress DNAT stage that matches the ICMPv4 errors which quote the original datagram - Destination Unreachable (type 3, which includes <b>Fragmentation Needed</b>), Time Exceeded (type 11) and Parameter Problem (type 12) - destined to the external IP. It rewrites the outer IPv4 destination to the logical IP and, using the <b>icmp4.inner_ip4.src</b> action, un-NATs the embedded inner IPv4 source from the external IP back to the logical IP, so that conntrack can correlate the error. This makes PMTU discovery and traceroute work end-to-end. Set it to <b>false</b> to suppress this flow for an individual NAT entry.</dd> 
<dt><b>options : add_route</b>: optional string</dt> 
<dd>If set to <b>true</b>, then neighbor routers will have logical flows added that will allow for routing to the NAT address. It also will have ARP resolution logical flows added. By setting this option, it means there is no reason to create a <b>Logical_Router_Static_Route</b> from neighbor routers to this NAT address. It also means that no ARP request is required for neighbor routers to learn the IP-MAC mapping for this NAT address. This option only applies to NATs of type <b>dnat</b> and <b>dnat_and_snat</b>. For more information about what flows are added for IP routes, please see the <b>ovn-northd</b> manpage section on IP Routing.</dd> 
<dt><b>options : dynamic-routing-advertise</b>: optional string</dt> 
<dd>If the CMS sets <b>options:dynamic-routing-redistribute</b> to <b>nat</b>, this parameter is used by the CMS to enable/disable the advertisement of the current NAT external IP via the <b>Advertised_Route</b> table. Default: <b>true</b>.</dd> 
 
<dd>For a distributed <b>dnat_and_snat</b> entry (a floating IP, with both <b>external_mac</b> and <b>logical_port</b> set) this also controls the EVPN Type-2 advertisement: when the provider <b>Logical_Switch</b> that carries the NAT’s distributed gateway port has <b>nat</b> set in its <b>other_config:dynamic-routing-redistribute</b>, the external IP/MAC are published in the <b>Advertised_MAC_Binding</b> table. Setting this option to <b>false</b> opts the individual floating IP out of that advertisement as well.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>DHCP_Options TABLE</h2>
<p>OVN implements native DHCPv4 support which caters to the common use case of providing an IPv4 address to a booting instance by providing stateless replies to DHCPv4 requests based on statically configured address mappings. To do this it allows a short list of DHCPv4 options to be configured and applied at each compute host running <b>ovn-controller</b>.</p>
<p>OVN also implements native DHCPv6 support which provides stateless replies to DHCPv6 requests.</p> <h3>Summary:</h3>
<dl> 
<dt><b>cidr</b></dt> 
<dd>string</dd> 
<dt><i>DHCPv4 options:</i></dt> 

</dl>
<dl> 
<dt><i>Mandatory DHCPv4 options:</i></dt> 

</dl>
<dl> 
<dt><b>options : server_id</b></dt> 
<dd>optional string</dd> 
<dt><b>options : server_mac</b></dt> 
<dd>optional string</dd> 
<dt><b>options : lease_time</b></dt> 
<dd>optional string, containing an integer, in range 0 to 4,294,967,295</dd>
</dl>
<dl> 
<dt><i>IPv4 DHCP Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : router</b></dt> 
<dd>optional string</dd> 
<dt><b>options : netmask</b></dt> 
<dd>optional string</dd> 
<dt><b>options : dns_server</b></dt> 
<dd>optional string</dd> 
<dt><b>options : log_server</b></dt> 
<dd>optional string</dd> 
<dt><b>options : lpr_server</b></dt> 
<dd>optional string</dd> 
<dt><b>options : swap_server</b></dt> 
<dd>optional string</dd> 
<dt><b>options : policy_filter</b></dt> 
<dd>optional string</dd> 
<dt><b>options : router_solicitation</b></dt> 
<dd>optional string</dd> 
<dt><b>options : nis_server</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ntp_server</b></dt> 
<dd>optional string</dd> 
<dt><b>options : netbios_name_server</b></dt> 
<dd>optional string</dd> 
<dt><b>options : classless_static_route</b></dt> 
<dd>optional string</dd> 
<dt><b>options : ms_classless_static_route</b></dt> 
<dd>optional string</dd> 
<dt><b>options : next_server</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i>Boolean DHCP Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : ip_forward_enable</b></dt> 
<dd>optional string, either <b>0</b> or <b>1</b></dd> 
<dt><b>options : router_discovery</b></dt> 
<dd>optional string, either <b>0</b> or <b>1</b></dd> 
<dt><b>options : ethernet_encap</b></dt> 
<dd>optional string, either <b>0</b> or <b>1</b></dd>
</dl>
<dl> 
<dt><i>Integer DHCP Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : default_ttl</b></dt> 
<dd>optional string, containing an integer, in range 0 to 255</dd> 
<dt><b>options : tcp_ttl</b></dt> 
<dd>optional string, containing an integer, in range 0 to 255</dd> 
<dt><b>options : mtu</b></dt> 
<dd>optional string, containing an integer, in range 68 to 65,535</dd> 
<dt><b>options : T1</b></dt> 
<dd>optional string, containing an integer, in range 68 to 4,294,967,295</dd> 
<dt><b>options : T2</b></dt> 
<dd>optional string, containing an integer, in range 68 to 4,294,967,295</dd> 
<dt><b>options : arp_cache_timeout</b></dt> 
<dd>optional string, containing an integer, in range 0 to 255</dd> 
<dt><b>options : tcp_keepalive_interval</b></dt> 
<dd>optional string, containing an integer, in range 0 to 255</dd> 
<dt><b>options : netbios_node_type</b></dt> 
<dd>optional string, containing an integer, in range 0 to 255</dd>
</dl>
<dl> 
<dt><i>String DHCP Options:</i></dt> 

</dl>
<dl> 
<dt><b>options : wpad</b></dt> 
<dd>optional string</dd> 
<dt><b>options : bootfile_name</b></dt> 
<dd>optional string</dd> 
<dt><b>options : path_prefix</b></dt> 
<dd>optional string</dd> 
<dt><b>options : tftp_server_address</b></dt> 
<dd>optional string</dd> 
<dt><b>options : hostname</b></dt> 
<dd>optional string</dd> 
<dt><b>options : domain_name</b></dt> 
<dd>optional string</dd> 
<dt><b>options : bootfile_name_alt</b></dt> 
<dd>optional string</dd> 
<dt><b>options : broadcast_address</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i>DHCP Options of type host_id:</i></dt> 

</dl>
<dl> 
<dt><b>options : tftp_server</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i> DHCP Options of type domains:</i></dt> 

</dl>
<dl> 
<dt><b>options : domain_search_list</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>DHCPv6 options:</i></dt> 

</dl>
<dl> 
<dt><i>Mandatory DHCPv6 options:</i></dt> 

</dl>
<dl> 
<dt><b>options : server_id</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i>IPv6 DHCPv6 options:</i></dt> 

</dl>
<dl> 
<dt><b>options : dns_server</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i>String DHCPv6 options:</i></dt> 

</dl>
<dl> 
<dt><b>options : domain_search</b></dt> 
<dd>optional string</dd> 
<dt><b>options : dhcpv6_stateless</b></dt> 
<dd>optional string</dd> 
<dt><b>options : fqdn</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>cidr</b>: string</dt> 
<dd>The DHCPv4/DHCPv6 options will be included if the logical port has its IP address in this <b>cidr</b>.</dd>
</dl>

<p><i>DHCPv4 options:</i></p>
<p>The CMS should define the set of DHCPv4 options as key/value pairs in the <b>options</b> column of this table. For <b>ovn-controller</b> to include these DHCPv4 options, the <b>dhcpv4_options</b> of <b>Logical_Switch_Port</b> should refer to an entry in this table.</p>

<p><i>Mandatory DHCPv4 options:</i></p>
<p>The following options must be defined.</p>
<dl> 
<dt><b>options : server_id</b>: optional string</dt> 
<dd>The IP address for the DHCP server to use. This should be in the subnet of the offered IP. This is also included in the DHCP offer as option 54, ``server identifier.’’</dd> 
<dt><b>options : server_mac</b>: optional string</dt> 
<dd>The Ethernet address for the DHCP server to use.</dd> 
<dt><b>options : lease_time</b>: optional string, containing an integer, in range 0 to 4,294,967,295</dt> 
<dd>The offered lease time in seconds,</dd> 
 
<dd>The DHCPv4 option code for this option is 51.</dd>
</dl>

<p><i>IPv4 DHCP Options:</i></p>
<p>Below are the supported DHCPv4 options whose values are an IPv4 address, e.g. <b>192.168.1.1</b>. Some options accept multiple IPv4 addresses enclosed within curly braces, e.g. <b>{192.168.1.2,</b> <b>192.168.1.3}</b>. Please refer to RFC 2132 for more details on DHCPv4 options and their codes.</p>
<dl> 
<dt><b>options : router</b>: optional string</dt> 
<dd>The IP address of a gateway for the client to use. This should be in the subnet of the offered IP. The DHCPv4 option code for this option is 3.</dd> 
<dt><b>options : netmask</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 1.</dd> 
<dt><b>options : dns_server</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 6.</dd> 
<dt><b>options : log_server</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 7.</dd> 
<dt><b>options : lpr_server</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 9.</dd> 
<dt><b>options : swap_server</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 16.</dd> 
<dt><b>options : policy_filter</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 21.</dd> 
<dt><b>options : router_solicitation</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 32.</dd> 
<dt><b>options : nis_server</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 41.</dd> 
<dt><b>options : ntp_server</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 42.</dd> 
<dt><b>options : netbios_name_server</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 44.</dd> 
<dt><b>options : classless_static_route</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 121.</dd> 
 
<dd>This option can contain one or more static routes, each of which consists of a destination descriptor and the IP address of the router that should be used to reach that destination. Please see RFC 3442 for more details.</dd> 
 
<dd>Example: <b>{30.0.0.0/24,10.0.0.10, 0.0.0.0/0,10.0.0.1}</b></dd> 
<dt><b>options : ms_classless_static_route</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 249. This option is similar to <b>classless_static_route</b> supported by Microsoft Windows DHCPv4 clients.</dd> 
<dt><b>options : next_server</b>: optional string</dt> 
<dd>The DHCPv4 option code for setting the &quot;Next server IP address&quot; field in the DHCP header.</dd>
</dl>

<p><i>Boolean DHCP Options:</i></p>
<p>These options accept a Boolean value, expressed as <b>0</b> for false or <b>1</b> for true.</p>
<dl> 
<dt><b>options : ip_forward_enable</b>: optional string, either <b>0</b> or <b>1</b></dt> 
<dd>The DHCPv4 option code for this option is 19.</dd> 
<dt><b>options : router_discovery</b>: optional string, either <b>0</b> or <b>1</b></dt> 
<dd>The DHCPv4 option code for this option is 31.</dd> 
<dt><b>options : ethernet_encap</b>: optional string, either <b>0</b> or <b>1</b></dt> 
<dd>The DHCPv4 option code for this option is 36.</dd>
</dl>

<p><i>Integer DHCP Options:</i></p>
<p>These options accept a nonnegative integer value.</p>
<dl> 
<dt><b>options : default_ttl</b>: optional string, containing an integer, in range 0 to 255</dt> 
<dd>The DHCPv4 option code for this option is 23.</dd> 
<dt><b>options : tcp_ttl</b>: optional string, containing an integer, in range 0 to 255</dt> 
<dd>The DHCPv4 option code for this option is 37.</dd> 
<dt><b>options : mtu</b>: optional string, containing an integer, in range 68 to 65,535</dt> 
<dd>The DHCPv4 option code for this option is 26.</dd> 
<dt><b>options : T1</b>: optional string, containing an integer, in range 68 to 4,294,967,295</dt> 
<dd>This specifies the time interval from address assignment until the client begins trying to renew its address. The DHCPv4 option code for this option is 58.</dd> 
<dt><b>options : T2</b>: optional string, containing an integer, in range 68 to 4,294,967,295</dt> 
<dd>This specifies the time interval from address assignment until the client begins trying to rebind its address. The DHCPv4 option code for this option is 59.</dd> 
<dt><b>options : arp_cache_timeout</b>: optional string, containing an integer, in range 0 to 255</dt> 
<dd>The DHCPv4 option code for this option is 35. This option specifies the timeout in seconds for ARP cache entries.</dd> 
<dt><b>options : tcp_keepalive_interval</b>: optional string, containing an integer, in range 0 to 255</dt> 
<dd>The DHCPv4 option code for this option is 38. This option specifies the interval that the client TCP should wait before sending a keepalive message on a TCP connection.</dd> 
<dt><b>options : netbios_node_type</b>: optional string, containing an integer, in range 0 to 255</dt> 
<dd>The DHCPv4 option code for this option is 46.</dd>
</dl>

<p><i>String DHCP Options:</i></p>
<p>These options accept a string value.</p>
<dl> 
<dt><b>options : wpad</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 252. This option is used as part of web proxy auto discovery to provide a URL for a web proxy.</dd> 
<dt><b>options : bootfile_name</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 67. This option is used to identify a bootfile.</dd> 
<dt><b>options : path_prefix</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 210. In PXELINUX’ case this option is used to set a common path prefix, instead of deriving it from the bootfile name.</dd> 
<dt><b>options : tftp_server_address</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 150. The option contains one or more IPv4 addresses that the client MAY use. This option is Cisco proprietary, the IEEE standard that matches with this requirement is option 66 (tftp_server).</dd> 
<dt><b>options : hostname</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 12. If set, indicates the DHCPv4 option &quot;Hostname&quot;. Alternatively, this option can be configured in <b>options:hostname</b> column in table <b>Logical_Switch_Port</b>. If Hostname option value is set in both conflicting <b>Logical_Switch_Port</b> and <b>DHCP_Options</b> tables, <b>Logical_Switch_Port</b> takes precedence.</dd> 
<dt><b>options : domain_name</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 15. This option specifies the domain name that client should use when resolving hostnames via the Domain Name System.</dd> 
<dt><b>options : bootfile_name_alt</b>: optional string</dt> 
<dd>&quot;bootfile_name_alt&quot; option is used to support iPXE. When both &quot;bootfile_name&quot; and &quot;bootfile_name_alt&quot; are provided by the CMS, &quot;bootfile_name&quot; will be used for option 67 if the dhcp request contains etherboot option (175), otherwise &quot;bootfile_name_alt&quot; will be used.</dd> 
<dt><b>options : broadcast_address</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 28. This option specifies the IP address used as a broadcast address.</dd>
</dl>

<p><i>DHCP Options of type host_id:</i></p>
<p>These options accept either an IPv4 address or a string value.</p>
<dl> 
<dt><b>options : tftp_server</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 66.</dd>
</dl>

<p><i> DHCP Options of type domains:</i></p>
<p>These options accept string value which is a comma separated list of domain names. The domain names are encoded based on RFC 1035.</p>
<dl> 
<dt><b>options : domain_search_list</b>: optional string</dt> 
<dd>The DHCPv4 option code for this option is 119.</dd>
</dl>

<p><i>DHCPv6 options:</i></p>
<p>OVN also implements native DHCPv6 support. The CMS should define the set of DHCPv6 options as key/value pairs. The define DHCPv6 options will be included in the DHCPv6 response to the DHCPv6 Solicit/Request/Confirm packet from the logical ports having the IPv6 addresses in the <b>cidr</b>.</p>

<p><i>Mandatory DHCPv6 options:</i></p>
<p>The following options must be defined.</p>
<dl> 
<dt><b>options : server_id</b>: optional string</dt> 
<dd>The Ethernet address for the DHCP server to use. This is also included in the DHCPv6 reply as option 2, ``Server Identifier’’ to carry a DUID identifying a server between a client and a server. <b>ovn-controller</b> defines DUID based on Link-layer Address [DUID-LL].</dd>
</dl>

<p><i>IPv6 DHCPv6 options:</i></p>
<p>Below are the supported DHCPv6 options whose values are an IPv6 address, e.g. <b>aef0::4</b>. Some options accept multiple IPv6 addresses enclosed within curly braces, e.g. <b>{aef0::4,</b> <b>aef0::5}</b>. Please refer to RFC 3315 for more details on DHCPv6 options and their codes.</p>
<dl> 
<dt><b>options : dns_server</b>: optional string</dt> 
<dd>The DHCPv6 option code for this option is 23. This option specifies the DNS servers that the VM should use.</dd>
</dl>

<p><i>String DHCPv6 options:</i></p>
<p>These options accept string values.</p>
<dl> 
<dt><b>options : domain_search</b>: optional string</dt> 
<dd>The DHCPv6 option code for this option is 24. This option specifies the domain search list the client should use to resolve hostnames with DNS.</dd> 
 
<dd>Example: <b>&quot;ovn.org&quot;</b>.</dd> 
<dt><b>options : dhcpv6_stateless</b>: optional string</dt> 
<dd>This option specifies the OVN native DHCPv6 will work in stateless mode, which means OVN native DHCPv6 will not offer IPv6 addresses for VM/VIF ports, but only reply other configurations, such as DNS and domain search list. When setting this option with string value &quot;true&quot;, VM/VIF will configure IPv6 addresses by stateless way. Default value for this option is false.</dd> 
<dt><b>options : fqdn</b>: optional string</dt> 
<dd>The DHCPv6 option code for this option is 39. If set, indicates the DHCPv6 option &quot;FQDN&quot;.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>DHCP_Relay TABLE</h2>
<p>OVN implements native DHCPv4 relay support which caters to the common use case of relaying the DHCP requests to external DHCP server.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string</dd> 
<dt><b>servers</b></dt> 
<dd>optional string</dd> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string</dt> 
<dd>A name for the DHCP Relay.</dd> 
<dt><b>servers</b>: optional string</dt> 
<dd>The DHCPv4 server IP address.</dd> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>Future purpose.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Connection TABLE</h2>
<p>Configuration for a database connection to an Open vSwitch database (OVSDB) client.</p>
<p>This table primarily configures the Open vSwitch database server (<b>ovsdb-server</b>).</p>
<p>The Open vSwitch database server can initiate and maintain active connections to remote clients. It can also listen for database connections.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Core Features:</i></dt> 

</dl>
<dl> 
<dt><b>target</b></dt> 
<dd>string (must be unique within table)</dd>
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
<dd>The specified SSL/TLS <i>port</i> on the host at the given <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address. A valid SSL/TLS configuration must be provided when this form is used, this configuration can be specified via command-line options or the <b>SSL</b> table.</dd>
<dd>If <i>port</i> is not specified, it defaults to 6640.</dd> 
 
<dd>SSL/TLS support is an optional feature that is not always built as part of OVN or Open vSwitch.</dd></dl>
<dl> 
<dt><b>tcp:</b><i>host</i><b></b>[<b>:</b><i>port</i><b></b>]</dt> 
<dd>The specified TCP <i>port</i> on the host at the given <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address. If <i>host</i> is an IPv6 address, wrap it in square brackets, e.g. <b>tcp:[::1]:6640</b>.</dd>
<dd>If <i>port</i> is not specified, it defaults to 6640.</dd></dl>
<dl> 
<dt><b>pssl:</b>[<i>port</i>][<b>:</b><i>host</i><b></b>]</dt> 
<dd>Listens for SSL/TLS connections on the specified TCP <i>port</i>. Specify 0 for <i>port</i> to have the kernel automatically choose an available port. If <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address, is specified, then connections are restricted to the resolved or specified local IPaddress (either IPv4 or IPv6 address). If <i>host</i> is an IPv6 address, wrap in square brackets, e.g. <b>pssl:6640:[::1]</b>. If <i>host</i> is not specified then it listens only on IPv4 (but not IPv6) addresses. A valid SSL/TLS configuration must be provided when this form is used, this can be specified either via command-line options or the <b>SSL</b> table.</dd>
<dd>If <i>port</i> is not specified, it defaults to 6640.</dd> 
 
<dd>SSL/TLS support is an optional feature that is not always built as part of OVN or Open vSwitch.</dd></dl>
<dl> 
<dt><b>ptcp:</b>[<i>port</i>][<b>:</b><i>host</i><b></b>]</dt> 
<dd>Listens for connections on the specified TCP <i>port</i>. Specify 0 for <i>port</i> to have the kernel automatically choose an available port. If <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address, is specified, then connections are restricted to the resolved or specified local IP address (either IPv4 or IPv6 address). If <i>host</i> is an IPv6 address, wrap it in square brackets, e.g. <b>ptcp:6640:[::1]</b>. If <i>host</i> is not specified then it listens only on IPv4 addresses.</dd>
<dd>If <i>port</i> is not specified, it defaults to 6640.</dd><dd>When multiple clients are configured, the <b>target</b> values must be unique. Duplicate <b>target</b> values yield unspecified results.</dd></dl>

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

</dl> <h2>DNS TABLE</h2>
<p>Each row in this table stores the DNS records. The <b>Logical_Switch</b> table’s <b>dns_records</b> references these records.</p> <h3>Summary:</h3>
<dl> 
<dt><b>records</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>options : ovn-owned</b></dt> 
<dd>optional string</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>records</b>: map of string-string pairs</dt> 
<dd>Key-value pair of DNS records with <b>DNS query name</b> as the key and value as a string of IP address(es) separated by comma or space. For PTR requests, the key-value pair can be <b>Reverse IPv4 address.in-addr.arpa</b> and the value <b>DNS domain name</b>. For IPv6 addresses, the key has to be <b>Reverse IPv6 address.ip6.arpa</b>.</dd> 
 
<dd><b>Example: </b> &quot;vm1.ovn.org&quot; = &quot;10.0.0.4 aef0::4&quot;</dd> 
 
<dd><b>Example: </b> &quot;4.0.0.10.in-addr.arpa&quot; = &quot;vm1.ovn.org&quot;</dd> 
<dt><b>options : ovn-owned</b>: optional string</dt> 
<dd>If set to true, then the OVN will be the main responsible for <b>DNS Records</b> within this row.</dd> 
 
<dd>A <b>DNS</b> row with this option set to <b>true</b> can be created for domains that the user needs to configure locally and don’t care about IPv6 only interested in IPv4 or vice versa. This will let ovn send IPv4 DNS reply and reject/ignore IPv6 queries to save the waiting for a timeout on those uninteresting queries.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>SSL TABLE</h2>
<p>SSL/TLS configuration for ovn-nb database access.</p> <h3>Summary:</h3>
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

</dl> <h2>Gateway_Chassis TABLE</h2>
<p>Association of a chassis to a logical router port. The traffic going out through an specific router port will be redirected to a chassis, or a set of them in high availability configurations.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>chassis_name</b></dt> 
<dd>string</dd> 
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
<dt><b>chassis_name</b>: string</dt> 
<dd>Name of the chassis that we want to redirect traffic through for the associated logical router port. The value must match the <b>name</b> column of the <b>Chassis</b> table in the <b>OVN_Southbound</b> database.</dd> 
<dt><b>priority</b>: integer, in range 0 to 32,767</dt> 
<dd>This is the priority of a chassis among all <b>Gateway_Chassis</b> belonging to the same logical router port.</dd> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>Reserved for future use.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>HA_Chassis_Group TABLE</h2>
<p>Table representing a group of chassis which can provide high availability services. Each chassis in the group is represented by the table <b>HA_Chassis</b>. The HA chassis with highest priority will be the active chassis of this group. If the active chassis failover is detected, the HA chassis with the next higher priority takes over the responsibility of providing the HA. If a distributed gateway router port references a row in this table, then the active HA chassis in this group provides the gateway functionality.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>ha_chassis</b></dt> 
<dd>set of <b>HA_Chassis</b>es</dd> 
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
<dd>A list of HA chassis which belongs to this group.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>HA_Chassis TABLE</h2> <h3>Summary:</h3>
<dl> 
<dt><b>chassis_name</b></dt> 
<dd>string</dd> 
<dt><b>priority</b></dt> 
<dd>integer, in range 0 to 32,767</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>chassis_name</b>: string</dt> 
<dd>Name of the chassis which is part of the HA chassis group. The value must match the <b>name</b> column of the <b>Chassis</b> table in the <b>OVN_Southbound</b> database.</dd> 
<dt><b>priority</b>: integer, in range 0 to 32,767</dt> 
<dd>Priority of the chassis. Chassis with highest priority will be the active chassis.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>BFD TABLE</h2>
<p>Contains BFD parameter for ovn-controller BFD configuration. OVN BFD implementation is used to provide detection of failures in the path between adjacent forwarding engines, including the OVN interfaces. OVN BFD provides link status info to OVN northd in order to update logical flows according to the status of BFD endpoints. In the current implementation OVN BFD is used to check next-hop status for ECMP routes. Please note BFD table refers to OVN BFD implementation and not to OVS legacy one.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Configuration:</i></dt> 

</dl>
<dl> 
<dt><b>logical_port</b></dt> 
<dd>string</dd> 
<dt><b>dst_ip</b></dt> 
<dd>string</dd> 
<dt><b>min_tx</b></dt> 
<dd>optional integer, at least 1</dd> 
<dt><b>min_rx</b></dt> 
<dd>optional integer</dd> 
<dt><b>detect_mult</b></dt> 
<dd>optional integer, at least 1</dd> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl><dl> 
<dt><i>Status Reporting:</i></dt> 

</dl>
<dl> 
<dt><b>status</b></dt> 
<dd>optional string, one of <b>admin_down</b>, <b>down</b>, <b>init</b>, or <b>up</b></dd>
</dl> <h3>Details:</h3>
<p><i>Configuration:</i></p>
<p><b>ovn-northd</b> reads configuration from these columns.</p>
<dl> 
<dt><b>logical_port</b>: string</dt> 
<dd>OVN logical port when BFD engine is running.</dd> 
<dt><b>dst_ip</b>: string</dt> 
<dd>BFD peer IP address.</dd> 
<dt><b>min_tx</b>: optional integer, at least 1</dt> 
<dd>This is the minimum interval, in milliseconds, that the local system would like to use when transmitting BFD Control packets, less any jitter applied. The value zero is reserved. Default value is 1000 ms.</dd> 
<dt><b>min_rx</b>: optional integer</dt> 
<dd>This is the minimum interval, in milliseconds, between received BFD Control packets that this system is capable of supporting, less any jitter applied by the sender. If this value is zero, the transmitting system does not want the remote system to send any periodic BFD Control packets.</dd> 
<dt><b>detect_mult</b>: optional integer, at least 1</dt> 
<dd>Detection time multiplier. The negotiated transmit interval, multiplied by this value, provides the Detection Time for the receiving system in Asynchronous mode. Default value is 5.</dd> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>Reserved for future use.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl>

<p><i>Status Reporting:</i></p>
<p><b>ovn-northd</b> writes BFD status into these columns.</p>
<dl> 
<dt><b>status</b>: optional string, one of <b>admin_down</b>, <b>down</b>, <b>init</b>, or <b>up</b></dt> 
<dd>BFD port logical states. Possible values are:</dd>
</dl> <ul> <li><b>admin_down</b></li> <li><b>down</b></li> <li><b>init</b></li> <li><b>up</b></li>
</ul> <h2>Static_MAC_Binding TABLE</h2>
<p>Each record represents a Static_MAC_Binding entry for a logical router.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Configuration:</i></dt> 

</dl>
<dl> 
<dt><b>logical_port</b></dt> 
<dd>string</dd> 
<dt><b>ip</b></dt> 
<dd>string</dd> 
<dt><b>mac</b></dt> 
<dd>string</dd> 
<dt><b>override_dynamic_mac</b></dt> 
<dd>boolean</dd>
</dl> <h3>Details:</h3>
<p><i>Configuration:</i></p>
<p><b>ovn-northd</b> reads configuration from these columns and propagates the value to SBDB.</p>
<dl> 
<dt><b>logical_port</b>: string</dt> 
<dd>The logical router port for the binding.</dd> 
<dt><b>ip</b>: string</dt> 
<dd>The bound IP address.</dd> 
<dt><b>mac</b>: string</dt> 
<dd>The Ethernet address to which the IP is bound.</dd> 
<dt><b>override_dynamic_mac</b>: boolean</dt> 
<dd>Override dynamically learnt MACs.</dd>
</dl> <h2>Chassis_Template_Var TABLE</h2>
<p>One record per chassis, each containing a map, <b>variables</b>, between template variable names and their value for that specific chassis. A template variable has a name and potentially different values on different hypervisors in the OVN cluster. For example, two rows, <b>R1 = (.chassis=C1, variables={(N: V1)}</b> and <b>R2 = (.chassis=C2, variables={(N: V2)}</b> will make <b>ovn-controller</b> running on chassis <b>C1</b> and <b>C2</b> interpret the token <b>N</b> either as <b>V1</b> (on <b>C1</b>) or as <b>V2</b> (on <b>C2</b>). Users can refer to template variables from within other logical components, e.g., within ACL, QoS or Logical_Router_Policy matches or from Load_Balancer VIP and backend definitions.</p>
<p>If a template variable is referenced on a chassis for which that variable is not defined then <b>ovn-controller</b> running on that chassis will just interpret it as a raw string literal.</p> <h3>Summary:</h3>
<dl> 
<dt><b>chassis</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>variables</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>chassis</b>: string (must be unique within table)</dt> 
<dd>The chassis this set of variable values applies to.</dd> 
<dt><b>variables</b>: map of string-string pairs</dt> 
<dd>The set of variable values for a given chassis.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Sampling_App TABLE</h2> <h3>Summary:</h3>
<dl> 
<dt><b>type</b></dt> 
<dd>string, one of <b>acl-est</b>, <b>acl-new</b>, or <b>drop</b> (must be unique within table)</dd> 
<dt><b>id</b></dt> 
<dd>integer, in range 1 to 255</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>type</b>: string, one of <b>acl-est</b>, <b>acl-new</b>, or <b>drop</b> (must be unique within table)</dt> 
<dd>The type of the application to be configured for sampling. Currently supported options are: &quot;drop&quot;, &quot;acl-new&quot;, &quot;acl-est&quot;.</dd> 
<dt><b>id</b>: integer, in range 1 to 255</dt> 
<dd>The identifier to be encoded in the samples generated for this type of application. This identifier is used as part of the sample’s observation domain ID.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Network_Function_Group TABLE</h2>
<p>Each row contains a list of <b>Network_Function</b>. Traffic redirection/mirroring is achieved by referencing a <b>Network_Function_Group</b> from an <b>ACL</b>. For <b>inline</b> mode, health monitoring of each <b>Network_Function</b> is performed based on parameters defined in <b>Network_Function_Health_Check</b>. Health monitoring is not applicable for <b>vtap</b> mode; a vtap network function is always considered active as long as its port is bound. Traffic matching the ACL is redirected (inline) or mirrored (vtap) to one of the active <b>Network_Functions</b>. If all are detected as down, the fallback method is applied.</p>
<p><b>Known limitation (inline mode)</b>: in topologies where a post-NF flood copy may reach the same logical inport from a different node than the packet’s original ingress node, the lookup runs on a different node than where the inport was learned, so loopback copies are not identified. For example: OVN-IC L2 stretch with the NF and IC gateway on different chassis. With <b>unknown</b>-addressed ports, the post-NF packet can be flooded across AZs and come back to the source AZ via another node, so the lookup does not hit the original learn entry.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>id</b></dt> 
<dd>integer, in range 1 to 255 (must be unique within table)</dd> 
<dt><b>fallback</b></dt> 
<dd>optional string, either <b>fail-close</b> or <b>fail-open</b></dd> 
<dt><b>network_function</b></dt> 
<dd>set of <b>Network_Function</b>s</dd> 
<dt><b>network_function_active</b></dt> 
<dd>optional <b>Network_Function</b></dd> 
<dt><b>mode</b></dt> 
<dd>string, either <b>inline</b> or <b>vtap</b></dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>Name of the <b>Network_Function_Group</b>. Name should be unique.</dd> 
<dt><b>id</b>: integer, in range 1 to 255 (must be unique within table)</dt> 
<dd>A unique integer between 1 and 255 must be assigned to each <b>Network_Function_Group</b>.</dd> 
<dt><b>fallback</b>: optional string, either <b>fail-close</b> or <b>fail-open</b></dt> 
<dd>Fallback setting when no active network functions are available.</dd> 
 
<dd>Supports following fallback mechanisms. If not specified: for <b>inline</b> mode, fail-close is applied when no active Network Functions are available; for <b>vtap</b> mode, fallback is always fail-open.</dd>
</dl> <dl> 
<dt><b>fail-open</b></dt> 
<dd>Traffic bypasses Network Function and gets allowed when there is no active Network Function available.</dd> 
<dt><b>fail-close</b></dt> 
<dd>Traffic gets dropped when there is no active Network Function available.</dd>
</dl> <dl> 
<dt><b>network_function</b>: set of <b>Network_Function</b>s</dt> 
<dd>A list of network functions which belong to this group.</dd> 
<dt><b>network_function_active</b>: optional <b>Network_Function</b></dt> 
<dd>Current active Network_Function. This column is populated by northd based on health monitoring status for <b>inline</b> mode. For <b>vtap</b> mode, health monitoring is not applicable; northd sets the active network function based on port binding status.</dd> 
<dt><b>mode</b>: string, either <b>inline</b> or <b>vtap</b></dt> 
<dd>Network Function insertion mode.</dd> 
 
<dd>Supports following modes.</dd>
</dl> <dl> 
<dt><b>inline</b></dt> 
<dd>In this mode, traffic redirection happens inline through active Network Function ports.</dd> 
<dt><b>vtap</b></dt> 
<dd>In this mode, traffic is mirrored to active Network Function port.</dd>
</dl> 
<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Network_Function TABLE</h2>
<p>Each row represents one network function entity. This contains a single logical switch port when deployed in vtap mode and pair of logical switch ports when deployed in inline mode. In inline mode, traffic that matches the ACL is redirected to <b>inport</b> for from-lport ACLs and to <b>outport</b> for to-lport ACLs. Once the traffic is received on the other port, it continues through the standard OVN pipeline. Response traffic follows the reverse path: it is redirected to the <b>outport</b> for from-lport ACLs and to the <b>inport</b> for to-lport ACLs. Once the traffic is received on the other port, it is processed by the regular OVN pipeline. <b>NOTE</b>: 1. The Network Function MUST NOT modify the packet headers. 2. The Network Function is not supported when used in conjunction with Load Balancer. In vtap mode, traffic that matches the ACL is mirrored to <b>inport</b> in all cases.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>id</b></dt> 
<dd>integer, in range 1 to 255 (must be unique within table)</dd> 
<dt><b>inport</b></dt> 
<dd><b>Logical_Switch_Port</b></dd> 
<dt><b>outport</b></dt> 
<dd>optional <b>Logical_Switch_Port</b></dd> 
<dt><b>health_check</b></dt> 
<dd>optional <b>Network_Function_Health_Check</b></dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>Name of the <b>Network_Function</b>. Name should be unique.</dd> 
<dt><b>id</b>: integer, in range 1 to 255 (must be unique within table)</dt> 
<dd>A unique integer between 1 and 255 must be assigned to each <b>Network_Function</b>.</dd> 
<dt><b>inport</b>: <b>Logical_Switch_Port</b></dt> 
<dd><b>Logical_Switch_Port</b> where request traffic for from-lport ACL and response traffic for to-lport ACL is redirected when network function is deployed in inline mode. In vtap mode, traffic matching both to-lport and from-lport ACLs is mirrored to the inport.</dd> 
<dt><b>outport</b>: optional <b>Logical_Switch_Port</b></dt> 
<dd><b>Logical_Switch_Port</b> where request traffic for to-lport ACL and response traffic for from-lport ACL is redirected when network function is deployed in inline mode. This is not applicable when network function is deployed in vtap mode.</dd> 
<dt><b>health_check</b>: optional <b>Network_Function_Health_Check</b></dt> 
<dd><b>Network_Function_Health_Check</b> associated with this network function. Health check is applicable only for <b>inline</b> mode. It is not applicable when the network function is deployed in <b>vtap</b> mode; this column should be left unset for vtap network functions.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Network_Function_Health_Check TABLE</h2>
<p>Each row represents one network function health check.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><i>Health check options:</i></dt> 

</dl>
<dl> 
<dt><b>options : interval</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>options : timeout</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>options : success_count</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>options : failure_count</b></dt> 
<dd>optional string, containing an integer</dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>Name of the <b>Network_Function_Health_Check</b>. Name should be unique.</dd>
</dl>

<p><i>Health check options:</i></p>
<dl> 
<dt><b>options : interval</b>: optional string, containing an integer</dt> 
<dd>The interval, in seconds, between health checks. Default: 5s.</dd> 
<dt><b>options : timeout</b>: optional string, containing an integer</dt> 
<dd>The time, in seconds, after which a health check times out. Default: 3s.</dd> 
<dt><b>options : success_count</b>: optional string, containing an integer</dt> 
<dd>The number of successful checks after which the Network_Function is considered online. Default: 1.</dd> 
<dt><b>options : failure_count</b>: optional string, containing an integer</dt> 
<dd>The number of failure checks after which the Network_Function is considered offline. Default: 1.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl>

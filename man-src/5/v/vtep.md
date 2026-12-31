---
title: "vtep(5)"
name: "vtep"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vtep/"
description: "vtep – hardware_vtep database schema"
---

<p>vtep – hardware_vtep database schema</p>
<p>This schema specifies relations that a VTEP can use to integrate physical ports into logical switches maintained by a network virtualization controller such as NSX.</p>
<p>Glossary:</p> <dl> 
<dt>VTEP</dt> 
<dd>VXLAN Tunnel End Point, an entity which originates and/or terminates VXLAN tunnels.</dd> 
<dt>HSC</dt> 
<dd>Hardware Switch Controller.</dd> 
<dt>NVC</dt> 
<dd>Network Virtualization Controller, e.g. NSX.</dd> 
<dt>VRF</dt> 
<dd>Virtual Routing and Forwarding instance.</dd>
</dl> <h3>Common Column</h3>
<p>Some tables contain a column, named <b>other_config</b>. This column has the same form and purpose each place that it appears, so we describe it here to save space later.</p> <dl> 
<dt><b>other_config</b>: map of string-string pairs</dt> 
<dd>Key-value pairs for configuring rarely used or proprietary features.</dd>
<dd>Some tables do not have <b>other_config</b> column because no key-value pairs have yet been defined for them.</dd></dl> <h2>TABLE SUMMARY</h2>
<p>The following list summarizes the purpose of each of the tables in the <b>hardware_vtep</b> database. Each table is described in more detail on a later page.</p>
<dl> 
<dt>Table</dt> 
<dd>Purpose</dd>
</dl>
<dl> 
<dt><b>Global</b></dt> 
<dd>Top-level configuration.</dd> 
<dt><b>Manager</b></dt> 
<dd>OVSDB management connection.</dd> 
<dt><b>Physical_Switch</b></dt> 
<dd>A physical switch.</dd> 
<dt><b>Tunnel</b></dt> 
<dd>A tunnel created by a physical switch.</dd> 
<dt><b>Physical_Port</b></dt> 
<dd>A port within a physical switch.</dd> 
<dt><b>Logical_Binding_Stats</b></dt> 
<dd>Statistics for a VLAN on a physical port bound to a logical network.</dd> 
<dt><b>Logical_Switch</b></dt> 
<dd>A layer-2 domain.</dd> 
<dt><b>Ucast_Macs_Local</b></dt> 
<dd>Unicast MACs (local)</dd> 
<dt><b>Ucast_Macs_Remote</b></dt> 
<dd>Unicast MACs (remote)</dd> 
<dt><b>Mcast_Macs_Local</b></dt> 
<dd>Multicast MACs (local)</dd> 
<dt><b>Mcast_Macs_Remote</b></dt> 
<dd>Multicast MACs (remote)</dd> 
<dt><b>Logical_Router</b></dt> 
<dd>A logical L3 router.</dd> 
<dt><b>Arp_Sources_Local</b></dt> 
<dd>ARP source addresses for logical routers</dd> 
<dt><b>Arp_Sources_Remote</b></dt> 
<dd>ARP source addresses for logical routers</dd> 
<dt><b>Physical_Locator_Set</b></dt> 
<dd>Physical_Locator_Set configuration.</dd> 
<dt><b>Physical_Locator</b></dt> 
<dd>Physical_Locator configuration.</dd> 
<dt><b>ACL_entry</b></dt> 
<dd>ACL_entry configuration.</dd> 
<dt><b>ACL</b></dt> 
<dd>ACL configuration.</dd>
</dl> <h2>Global TABLE</h2>
<p>Top-level configuration for a hardware VTEP. There must be exactly one record in the <b>Global</b> table.</p> <h3>Summary:</h3>
<dl> 
<dt><b>switches</b></dt> 
<dd>set of <b>Physical_Switch</b>s</dd> 
<dt><i>Database Configuration:</i></dt> 

</dl>
<dl> 
<dt><b>managers</b></dt> 
<dd>set of <b>Manager</b>s</dd>
</dl><dl> 
<dt><i>Common Column:</i></dt> 

</dl>
<dl> 
<dt><b>other_config</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>switches</b>: set of <b>Physical_Switch</b>s</dt> 
<dd>The physical switch or switches managed by the VTEP.</dd> 
 
<dd>When a physical switch integrates support for this VTEP schema, which is expected to be the most common case, this column should point to one <b>Physical_Switch</b> record that represents the switch itself. In another possible implementation, a server or a VM presents a VTEP schema front-end interface to one or more physical switches, presumably communicating with those physical switches over a proprietary protocol. In that case, this column would point to one <b>Physical_Switch</b> for each physical switch, and the set might change over time as the front-end server comes to represent a differing set of switches.</dd>
</dl>

<p><i>Database Configuration:</i></p>
<p>These columns primarily configure the database server (<b>ovsdb-server</b>), not the hardware VTEP itself.</p>
<dl> 
<dt><b>managers</b>: set of <b>Manager</b>s</dt> 
<dd>Database clients to which the database server should connect or to which it should listen, along with options for how these connection should be configured. See the <b>Manager</b> table for more information.</dd>
</dl>

<p><i>Common Column:</i></p>
<p>The overall purpose of this column is described under <b>Common</b> <b>Column</b> at the beginning of this document.</p>
<dl> 
<dt><b>other_config</b>: map of string-string pairs</dt> 

</dl> <h2>Manager TABLE</h2>
<p>Configuration for a database connection to an Open vSwitch Database (OVSDB) client.</p>
<p>The database server can initiate and maintain active connections to remote clients. It can also listen for database connections.</p> <h3>Summary:</h3>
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
</dl><dl> 
<dt><i>Connection Parameters:</i></dt> 

</dl>
<dl> 
<dt><b>other_config : dscp</b></dt> 
<dd>optional string, containing an integer</dd>
</dl> <h3>Details:</h3>
<p><i>Core Features:</i></p>
<dl> 
<dt><b>target</b>: string (must be unique within table)</dt> 
<dd>Connection method for managers.</dd> 
 
<dd>The following connection methods are currently supported:</dd>
</dl> <dl> 
<dt><b>ssl:</b><i>host</i><b></b>[<b>:</b><i>port</i><b></b>]</dt> 
<dd>The specified SSL/TLS <i>port</i> (default: 6640) on the given <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address.</dd>
<dd>SSL/TLS key and certificate configuration happens outside the database.</dd></dl>
<dl> 
<dt><b>tcp:</b><i>host</i><b></b>[<b>:</b><i>port</i><b></b>]</dt> 
<dd>The specified TCP <i>port</i> (default: 6640) on the given <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address.</dd> 
<dt><b>pssl:</b>[<i>port</i>][<b>:</b><i>host</i><b></b>]</dt> 
<dd>Listens for SSL/TLS connections on the specified TCP <i>port</i> (default: 6640). If <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address, is specified, then connections are restricted to the resolved or specified local IP address.</dd> 
<dt><b>ptcp:</b>[<i>port</i>][<b>:</b><i>host</i><b></b>]</dt> 
<dd>Listens for connections on the specified TCP <i>port</i> (default: 6640). If <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address, is specified, then connections are restricted to the resolved or specified local IP address.</dd>
</dl> 
<p><i>Client Failure Detection and Handling:</i></p>
<dl> 
<dt><b>max_backoff</b>: optional integer, at least 1,000</dt> 
<dd>Maximum number of milliseconds to wait between connection attempts. Default is implementation-specific.</dd> 
<dt><b>inactivity_probe</b>: optional integer</dt> 
<dd>Maximum number of milliseconds of idle time on connection to the client before sending an inactivity probe message. If the Open vSwitch database does not communicate with the client for the specified number of seconds, it will send a probe. If a response is not received for the same additional amount of time, the database server assumes the connection has been broken and attempts to reconnect. Default is implementation-specific. A value of 0 disables inactivity probes.</dd>
</dl>

<p><i>Status:</i></p>
<dl> 
<dt><b>is_connected</b>: boolean</dt> 
<dd><b>true</b> if currently connected to this manager, <b>false</b> otherwise.</dd> 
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
<dd>The amount of time since this manager last successfully connected to the database (in seconds). Value is empty if manager has never successfully connected.</dd> 
<dt><b>status : sec_since_disconnect</b>: optional string, containing an integer, at least 0</dt> 
<dd>The amount of time since this manager last disconnected from the database (in seconds). Value is empty if manager has never disconnected.</dd> 
<dt><b>status : locks_held</b>: optional string</dt> 
<dd>Space-separated list of the names of OVSDB locks that the connection holds. Omitted if the connection does not hold any locks.</dd> 
<dt><b>status : locks_waiting</b>: optional string</dt> 
<dd>Space-separated list of the names of OVSDB locks that the connection is currently waiting to acquire. Omitted if the connection is not waiting for any locks.</dd> 
<dt><b>status : locks_lost</b>: optional string</dt> 
<dd>Space-separated list of the names of OVSDB locks that the connection has had stolen by another OVSDB client. Omitted if no locks have been stolen from this connection.</dd> 
<dt><b>status : n_connections</b>: optional string, containing an integer, at least 2</dt> 
<dd>When <b>target</b> specifies a connection method that listens for inbound connections (e.g. <b>ptcp:</b> or <b>pssl:</b>) and more than one connection is actually active, the value is the number of active connections. Otherwise, this key-value pair is omitted.</dd> 
 
<dd>When multiple connections are active, status columns and key-value pairs (other than this one) report the status of one arbitrarily chosen connection.</dd>
</dl>

<p><i>Connection Parameters:</i></p>
<p>Additional configuration for a connection between the manager and the database server.</p>
<dl> 
<dt><b>other_config : dscp</b>: optional string, containing an integer</dt> 
<dd>The Differentiated Service Code Point (DSCP) is specified using 6 bits in the Type of Service (TOS) field in the IP header. DSCP provides a mechanism to classify the network traffic and provide Quality of Service (QoS) on IP networks. The DSCP value specified here is used when establishing the connection between the manager and the database server. If no value is specified, a default value of 48 is chosen. Valid DSCP values must be in the range 0 to 63.</dd>
</dl> <h2>Physical_Switch TABLE</h2>
<p>A physical switch that implements a VTEP.</p> <h3>Summary:</h3>
<dl> 
<dt><b>ports</b></dt> 
<dd>set of <b>Physical_Port</b>s</dd> 
<dt><b>tunnels</b></dt> 
<dd>set of <b>Tunnel</b>s</dd> 
<dt><i>Network Status:</i></dt> 

</dl>
<dl> 
<dt><b>management_ips</b></dt> 
<dd>set of strings</dd> 
<dt><b>tunnel_ips</b></dt> 
<dd>set of strings</dd>
</dl><dl> 
<dt><i>Identification:</i></dt> 

</dl>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>description</b></dt> 
<dd>string</dd>
</dl><dl> 
<dt><i>Error Notification:</i></dt> 

</dl>
<dl> 
<dt><b>switch_fault_status : mac_table_exhaustion</b></dt> 
<dd>none</dd> 
<dt><b>switch_fault_status : tunnel_exhaustion</b></dt> 
<dd>none</dd> 
<dt><b>switch_fault_status : lr_switch_bindings_fault</b></dt> 
<dd>none</dd> 
<dt><b>switch_fault_status : lr_static_routes_fault</b></dt> 
<dd>none</dd> 
<dt><b>switch_fault_status : lr_creation_fault</b></dt> 
<dd>none</dd> 
<dt><b>switch_fault_status : lr_support_fault</b></dt> 
<dd>none</dd> 
<dt><b>switch_fault_status : unspecified_fault</b></dt> 
<dd>none</dd> 
<dt><b>switch_fault_status : unsupported_source_node_replication</b></dt> 
<dd>none</dd>
</dl><dl> 
<dt><i>Common Column:</i></dt> 

</dl>
<dl> 
<dt><b>other_config</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>ports</b>: set of <b>Physical_Port</b>s</dt> 
<dd>The physical ports within the switch.</dd> 
<dt><b>tunnels</b>: set of <b>Tunnel</b>s</dt> 
<dd>Tunnels created by this switch as instructed by the NVC.</dd>
</dl>

<p><i>Network Status:</i></p>
<dl> 
<dt><b>management_ips</b>: set of strings</dt> 
<dd>IPv4 or IPv6 addresses at which the switch may be contacted for management purposes.</dd> 
<dt><b>tunnel_ips</b>: set of strings</dt> 
<dd>IPv4 or IPv6 addresses on which the switch may originate or terminate tunnels.</dd> 
 
<dd>This column is intended to allow a <b>Manager</b> to determine the <b>Physical_Switch</b> that terminates the tunnel represented by a <b>Physical_Locator</b>.</dd>
</dl>

<p><i>Identification:</i></p>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>Symbolic name for the switch, such as its hostname.</dd> 
<dt><b>description</b>: string</dt> 
<dd>An extended description for the switch, such as its switch login banner.</dd>
</dl>

<p><i>Error Notification:</i></p>
<p>An entry in this column indicates to the NVC that this switch has encountered a fault. The switch must clear this column when the fault has been cleared.</p>
<dl> 
<dt><b>switch_fault_status : mac_table_exhaustion</b>: none</dt> 
<dd>Indicates that the switch has been unable to process MAC entries requested by the NVC due to lack of table resources.</dd> 
<dt><b>switch_fault_status : tunnel_exhaustion</b>: none</dt> 
<dd>Indicates that the switch has been unable to create tunnels requested by the NVC due to lack of resources.</dd> 
<dt><b>switch_fault_status : lr_switch_bindings_fault</b>: none</dt> 
<dd>Indicates that the switch has been unable to create the logical router interfaces requested by the NVC due to conflicting configurations or a lack of hardware resources.</dd> 
<dt><b>switch_fault_status : lr_static_routes_fault</b>: none</dt> 
<dd>Indicates that the switch has been unable to create the static routes requested by the NVC due to conflicting configurations or a lack of hardware resources.</dd> 
<dt><b>switch_fault_status : lr_creation_fault</b>: none</dt> 
<dd>Indicates that the switch has been unable to create the logical router requested by the NVC due to conflicting configurations or a lack of hardware resources.</dd> 
<dt><b>switch_fault_status : lr_support_fault</b>: none</dt> 
<dd>Indicates that the switch does not support logical routing.</dd> 
<dt><b>switch_fault_status : unspecified_fault</b>: none</dt> 
<dd>Indicates that an error has occurred in the switch but that no more specific information is available.</dd> 
<dt><b>switch_fault_status : unsupported_source_node_replication</b>: none</dt> 
<dd>Indicates that the requested source node replication mode cannot be supported by the physical switch; this specifically means in this context that the physical switch lacks the capability to support source node replication mode. This error occurs when a controller attempts to set source node replication mode for one of the logical switches that the physical switch is keeping context for. An NVC that observes this error should take appropriate action (for example reverting the logical switch to service node replication mode). It is recommended that an NVC be proactive and test for support of source node replication by using a test logical switch on vtep physical switch nodes and then trying to change the replication mode to source node on this logical switch, checking for error. The NVC could remember this capability per vtep physical switch. Using mixed replication modes on a given logical switch is not recommended. Service node replication mode is considered a basic requirement since it only requires sending a packet to a single transport node, hence it is not expected that a switch should report that service node mode cannot be supported.</dd>
</dl>

<p><i>Common Column:</i></p>
<p>The overall purpose of this column is described under <b>Common</b> <b>Column</b> at the beginning of this document.</p>
<dl> 
<dt><b>other_config</b>: map of string-string pairs</dt> 

</dl> <h2>Tunnel TABLE</h2>
<p>A tunnel created by a <b>Physical_Switch</b>.</p> <h3>Summary:</h3>
<dl> 
<dt><b>local</b></dt> 
<dd><b>Physical_Locator</b></dd> 
<dt><b>remote</b></dt> 
<dd><b>Physical_Locator</b></dd> 
<dt><i>Bidirectional Forwarding Detection (BFD):</i></dt> 

</dl>
<dl> 
<dt><i>BFD Local Configuration:</i></dt> 

</dl>
<dl> 
<dt><b>bfd_config_local : bfd_dst_mac</b></dt> 
<dd>optional string</dd> 
<dt><b>bfd_config_local : bfd_dst_ip</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i>BFD Remote Configuration:</i></dt> 

</dl>
<dl> 
<dt><b>bfd_config_remote : bfd_dst_mac</b></dt> 
<dd>optional string</dd> 
<dt><b>bfd_config_remote : bfd_dst_ip</b></dt> 
<dd>optional string</dd>
</dl>
<dl> 
<dt><i>BFD Parameters:</i></dt> 

</dl>
<dl> 
<dt><b>bfd_params : enable</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>bfd_params : min_rx</b></dt> 
<dd>optional string, containing an integer, at least 1</dd> 
<dt><b>bfd_params : min_tx</b></dt> 
<dd>optional string, containing an integer, at least 1</dd> 
<dt><b>bfd_params : decay_min_rx</b></dt> 
<dd>optional string, containing an integer</dd> 
<dt><b>bfd_params : forwarding_if_rx</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>bfd_params : cpath_down</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>bfd_params : check_tnl_key</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd>
</dl>
<dl> 
<dt><i>BFD Status:</i></dt> 

</dl>
<dl> 
<dt><b>bfd_status : enabled</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>bfd_status : state</b></dt> 
<dd>optional string, one of <b>admin_down</b>, <b>down</b>, <b>init</b>, or <b>up</b></dd> 
<dt><b>bfd_status : forwarding</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd> 
<dt><b>bfd_status : diagnostic</b></dt> 
<dd>optional string</dd> 
<dt><b>bfd_status : remote_state</b></dt> 
<dd>optional string, one of <b>admin_down</b>, <b>down</b>, <b>init</b>, or <b>up</b></dd> 
<dt><b>bfd_status : remote_diagnostic</b></dt> 
<dd>optional string</dd> 
<dt><b>bfd_status : info</b></dt> 
<dd>optional string</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>local</b>: <b>Physical_Locator</b></dt> 
<dd>Tunnel end-point local to the physical switch.</dd> 
<dt><b>remote</b>: <b>Physical_Locator</b></dt> 
<dd>Tunnel end-point remote to the physical switch.</dd>
</dl>

<p><i>Bidirectional Forwarding Detection (BFD):</i></p>
<p>BFD, defined in RFC 5880, allows point to point detection of connectivity failures by occasional transmission of BFD control messages. VTEPs are expected to implement BFD.</p>
<p>BFD operates by regularly transmitting BFD control messages at a rate negotiated independently in each direction. Each endpoint specifies the rate at which it expects to receive control messages, and the rate at which it’s willing to transmit them. An endpoint which fails to receive BFD control messages for a period of three times the expected reception rate will signal a connectivity fault. In the case of a unidirectional connectivity issue, the system not receiving BFD control messages will signal the problem to its peer in the messages it transmits.</p>
<p>A hardware VTEP is expected to use BFD to determine reachability of devices at the end of the tunnels with which it exchanges data. This can enable the VTEP to choose a functioning service node among a set of service nodes providing high availability. It also enables the NVC to report the health status of tunnels.</p>
<p>In many cases the BFD peer of a hardware VTEP will be an Open vSwitch instance. The Open vSwitch implementation of BFD aims to comply faithfully with the requirements put forth in RFC 5880. Open vSwitch does not implement the optional Authentication or ``Echo Mode’’ features.</p>

<p><i>BFD Local Configuration:</i></p>
<p>The HSC writes the key-value pairs in the <b>bfd_config_local</b> column to specify the local configurations to be used for BFD sessions on this tunnel.</p>
<dl> 
<dt><b>bfd_config_local : bfd_dst_mac</b>: optional string</dt> 
<dd>Set to an Ethernet address in the form <i>xx</i>:<i>xx</i>:<i>xx</i>:<i>xx</i>:<i>xx</i>:<i>xx</i> to set the MAC expected as destination for received BFD packets. The default is <b>00:23:20:00:00:01</b>.</dd> 
<dt><b>bfd_config_local : bfd_dst_ip</b>: optional string</dt> 
<dd>Set to an IPv4 address to set the IP address that is expected as destination for received BFD packets. The default is <b>169.254.1.0</b>.</dd>
</dl>

<p><i>BFD Remote Configuration:</i></p>
<p>The <b>bfd_config_remote</b> column is the remote counterpart of the <b>bfd_config_local</b> column. The NVC writes the key-value pairs in this column.</p>
<dl> 
<dt><b>bfd_config_remote : bfd_dst_mac</b>: optional string</dt> 
<dd>Set to an Ethernet address in the form <i>xx</i>:<i>xx</i>:<i>xx</i>:<i>xx</i>:<i>xx</i>:<i>xx</i> to set the destination MAC to be used for transmitted BFD packets. The default is <b>00:23:20:00:00:01</b>.</dd> 
<dt><b>bfd_config_remote : bfd_dst_ip</b>: optional string</dt> 
<dd>Set to an IPv4 address to set the IP address used as destination for transmitted BFD packets. The default is <b>169.254.1.1</b>.</dd>
</dl>

<p><i>BFD Parameters:</i></p>
<p>The NVC sets up key-value pairs in the <b>bfd_params</b> column to enable and configure BFD.</p>
<dl> 
<dt><b>bfd_params : enable</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>True to enable BFD on this <b>Tunnel</b>. If not specified, BFD will not be enabled by default.</dd> 
<dt><b>bfd_params : min_rx</b>: optional string, containing an integer, at least 1</dt> 
<dd>The shortest interval, in milliseconds, at which this BFD session offers to receive BFD control messages. The remote endpoint may choose to send messages at a slower rate. Defaults to <b>1000</b>.</dd> 
<dt><b>bfd_params : min_tx</b>: optional string, containing an integer, at least 1</dt> 
<dd>The shortest interval, in milliseconds, at which this BFD session is willing to transmit BFD control messages. Messages will actually be transmitted at a slower rate if the remote endpoint is not willing to receive as quickly as specified. Defaults to <b>100</b>.</dd> 
<dt><b>bfd_params : decay_min_rx</b>: optional string, containing an integer</dt> 
<dd>An alternate receive interval, in milliseconds, that must be greater than or equal to <b>bfd_params:min_rx</b>. The implementation should switch from <b>bfd_params:min_rx</b> to <b>bfd_params:decay_min_rx</b> when there is no obvious incoming data traffic at the tunnel, to reduce the CPU and bandwidth cost of monitoring an idle tunnel. This feature may be disabled by setting a value of 0. This feature is reset whenever <b>bfd_params:decay_min_rx</b> or <b>bfd_params:min_rx</b> changes.</dd> 
<dt><b>bfd_params : forwarding_if_rx</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>When <b>true</b>, traffic received on the <b>Tunnel</b> is used to indicate the capability of packet I/O. BFD control packets are still transmitted and received. At least one BFD control packet must be received every 100 * <b>bfd_params:min_rx</b> amount of time. Otherwise, even if traffic is received, the <b>bfd_params:forwarding</b> will be <b>false</b>.</dd> 
<dt><b>bfd_params : cpath_down</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Set to true to notify the remote endpoint that traffic should not be forwarded to this system for some reason other than a connectivity failure on the interface being monitored. The typical underlying reason is ``concatenated path down,’’ that is, that connectivity beyond the local system is down. Defaults to false.</dd> 
<dt><b>bfd_params : check_tnl_key</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Set to true to make BFD accept only control messages with a tunnel key of zero. By default, BFD accepts control messages with any tunnel key.</dd>
</dl>

<p><i>BFD Status:</i></p>
<p>The VTEP sets key-value pairs in the <b>bfd_status</b> column to report the status of BFD on this tunnel. When BFD is not enabled, with <b>bfd_params:enable</b>, the HSC clears all key-value pairs from <b>bfd_status</b>.</p>
<dl> 
<dt><b>bfd_status : enabled</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Set to true if the BFD session has been successfully enabled. Set to false if the VTEP cannot support BFD or has insufficient resources to enable BFD on this tunnel. The NVC will disable the BFD monitoring on the other side of the tunnel once this value is set to false.</dd> 
<dt><b>bfd_status : state</b>: optional string, one of <b>admin_down</b>, <b>down</b>, <b>init</b>, or <b>up</b></dt> 
<dd>Reports the state of the BFD session. The BFD session is fully healthy and negotiated if <b>UP</b>.</dd> 
<dt><b>bfd_status : forwarding</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>Reports whether the BFD session believes this <b>Tunnel</b> may be used to forward traffic. Typically this means the local session is signaling <b>UP</b>, and the remote system isn’t signaling a problem such as concatenated path down.</dd> 
<dt><b>bfd_status : diagnostic</b>: optional string</dt> 
<dd>A diagnostic code specifying the local system’s reason for the last change in session state. The error messages are defined in section 4.1 of [RFC 5880].</dd> 
<dt><b>bfd_status : remote_state</b>: optional string, one of <b>admin_down</b>, <b>down</b>, <b>init</b>, or <b>up</b></dt> 
<dd>Reports the state of the remote endpoint’s BFD session.</dd> 
<dt><b>bfd_status : remote_diagnostic</b>: optional string</dt> 
<dd>A diagnostic code specifying the remote system’s reason for the last change in session state. The error messages are defined in section 4.1 of [RFC 5880].</dd> 
<dt><b>bfd_status : info</b>: optional string</dt> 
<dd>A short message providing further information about the BFD status (possibly including reasons why BFD could not be enabled).</dd>
</dl> <h2>Physical_Port TABLE</h2>
<p>A port within a <b>Physical_Switch</b>.</p> <h3>Summary:</h3>
<dl> 
<dt><b>vlan_bindings</b></dt> 
<dd>map of integer-<b>Logical_Switch</b> pairs, key in range 0 to 4,095</dd> 
<dt><b>acl_bindings</b></dt> 
<dd>map of integer-<b>ACL</b> pairs, key in range 0 to 4,095</dd> 
<dt><b>vlan_stats</b></dt> 
<dd>map of integer-<b>Logical_Binding_Stats</b> pairs, key in range 0 to 4,095</dd> 
<dt><i>Identification:</i></dt> 

</dl>
<dl> 
<dt><b>name</b></dt> 
<dd>string</dd> 
<dt><b>description</b></dt> 
<dd>string</dd>
</dl><dl> 
<dt><i>Error Notification:</i></dt> 

</dl>
<dl> 
<dt><b>port_fault_status : invalid_vlan_map</b></dt> 
<dd>none</dd> 
<dt><b>port_fault_status : invalid_ACL_binding</b></dt> 
<dd>none</dd> 
<dt><b>port_fault_status : unspecified_fault</b></dt> 
<dd>none</dd>
</dl><dl> 
<dt><i>Common Column:</i></dt> 

</dl>
<dl> 
<dt><b>other_config</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>vlan_bindings</b>: map of integer-<b>Logical_Switch</b> pairs, key in range 0 to 4,095</dt> 
<dd>Identifies how VLANs on the physical port are bound to logical switches. If, for example, the map contains a (VLAN, logical switch) pair, a packet that arrives on the port in the VLAN is considered to belong to the paired logical switch. A value of zero in the VLAN field means that untagged traffic on the physical port is mapped to the logical switch.</dd> 
<dt><b>acl_bindings</b>: map of integer-<b>ACL</b> pairs, key in range 0 to 4,095</dt> 
<dd>Attach Access Control Lists (ACLs) to the physical port. The column consists of a map of VLAN tags to <b>ACL</b>s. If the value of the VLAN tag in the map is 0, this means that the ACL is associated with the entire physical port. Non-zero values mean that the ACL is to be applied only on packets carrying that VLAN tag value. Switches will not necessarily support matching on the VLAN tag for all ACLs, and unsupported ACL bindings will cause errors to be reported. The binding of an ACL to a specific VLAN and the binding of an ACL to the entire physical port should not be combined on a single physical port. That is, a mix of zero and non-zero keys in the map is not recommended.</dd> 
<dt><b>vlan_stats</b>: map of integer-<b>Logical_Binding_Stats</b> pairs, key in range 0 to 4,095</dt> 
<dd>Statistics for VLANs bound to logical switches on the physical port. An implementation that fully supports such statistics would populate this column with a mapping for every VLAN that is bound in <b>vlan_bindings</b>. An implementation that does not support such statistics or only partially supports them would not populate this column or partially populate it, respectively. A value of zero in the VLAN field refers to untagged traffic on the physical port.</dd>
</dl>

<p><i>Identification:</i></p>
<dl> 
<dt><b>name</b>: string</dt> 
<dd>Symbolic name for the port. The name ought to be unique within a given <b>Physical_Switch</b>, but the database is not capable of enforcing this.</dd> 
<dt><b>description</b>: string</dt> 
<dd>An extended description for the port.</dd>
</dl>

<p><i>Error Notification:</i></p>
<p>An entry in this column indicates to the NVC that the physical port has encountered a fault. The switch must clear this column when the error has been cleared.</p>
<dl> 
<dt><b>port_fault_status : invalid_vlan_map</b>: none</dt> 
<dd>Indicates that a VLAN-to-logical-switch mapping requested by the controller could not be instantiated by the switch because of a conflict with local configuration.</dd> 
<dt><b>port_fault_status : invalid_ACL_binding</b>: none</dt> 
<dd>Indicates that an error has occurred in associating an ACL with a port.</dd> 
<dt><b>port_fault_status : unspecified_fault</b>: none</dt> 
<dd>Indicates that an error has occurred on the port but that no more specific information is available.</dd>
</dl>

<p><i>Common Column:</i></p>
<p>The overall purpose of this column is described under <b>Common</b> <b>Column</b> at the beginning of this document.</p>
<dl> 
<dt><b>other_config</b>: map of string-string pairs</dt> 

</dl> <h2>Logical_Binding_Stats TABLE</h2>
<p>Reports statistics for the <b>Logical_Switch</b> with which a VLAN on a <b>Physical_Port</b> is associated.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Statistics:</i></dt> 

</dl>
<dl> 
<dt><b>packets_from_local</b></dt> 
<dd>integer</dd> 
<dt><b>bytes_from_local</b></dt> 
<dd>integer</dd> 
<dt><b>packets_to_local</b></dt> 
<dd>integer</dd> 
<dt><b>bytes_to_local</b></dt> 
<dd>integer</dd>
</dl> <h3>Details:</h3>
<p><i>Statistics:</i></p>
<p>These statistics count only packets to which the binding applies.</p>
<dl> 
<dt><b>packets_from_local</b>: integer</dt> 
<dd>Number of packets sent by the <b>Physical_Switch</b>.</dd> 
<dt><b>bytes_from_local</b>: integer</dt> 
<dd>Number of bytes in packets sent by the <b>Physical_Switch</b>.</dd> 
<dt><b>packets_to_local</b>: integer</dt> 
<dd>Number of packets received by the <b>Physical_Switch</b>.</dd> 
<dt><b>bytes_to_local</b>: integer</dt> 
<dd>Number of bytes in packets received by the <b>Physical_Switch</b>.</dd>
</dl> <h2>Logical_Switch TABLE</h2>
<p>A logical Ethernet switch, whose implementation may span physical and virtual media, possibly crossing L3 domains via tunnels; a logical layer-2 domain; an Ethernet broadcast domain.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Per Logical-Switch Tunnel Key:</i></dt> 

</dl>
<dl> 
<dt><b>tunnel_key</b></dt> 
<dd>optional integer</dd>
</dl><dl> 
<dt><i>Replication Mode:</i></dt> 

</dl>
<dl> 
<dt><b>replication_mode</b></dt> 
<dd>optional string, either <b>service_node</b> or <b>source_node</b></dd>
</dl><dl> 
<dt><i>Identification:</i></dt> 

</dl>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>description</b></dt> 
<dd>string</dd>
</dl><dl> 
<dt><i>Common Column:</i></dt> 

</dl>
<dl> 
<dt><b>other_config</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<p><i>Per Logical-Switch Tunnel Key:</i></p>
<p>Tunnel protocols tend to have a field that allows the tunnel to be partitioned into sub-tunnels: VXLAN has a VNI, GRE has a key, CAPWAP has a WSI, and so on. We call these generically ``tunnel keys.’’ Given that one needs to use a tunnel key at all, there are at least two reasonable ways to assign their values:</p> <dl> 
<dt>•</dt> 
<dd>Per <b>Logical_Switch</b>+<b>Physical_Locator</b> pair. That is, each logical switch may be assigned a different tunnel key on every <b>Physical_Locator</b>. This model is especially flexible.</dd>
<dd>In this model, <b>Physical_Locator</b> carries the tunnel key. Therefore, one <b>Physical_Locator</b> record will exist for each logical switch carried at a given IP destination.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Per <b>Logical_Switch</b>. That is, every tunnel associated with a particular logical switch carries the same tunnel key, regardless of the <b>Physical_Locator</b> to which the tunnel is addressed. This model may ease switch implementation because it imposes fewer requirements on the hardware datapath.</dd>
<dd>In this model, <b>Logical_Switch</b> carries the tunnel key. Therefore, one <b>Physical_Locator</b> record will exist for each IP destination.</dd></dl> <dl> 
<dt><b>tunnel_key</b>: optional integer</dt> 
<dd>This column is used only in the tunnel key per <b>Logical_Switch</b> model (see above), because only in that model is there a tunnel key associated with a logical switch.</dd> 
 
<dd>For <b>vxlan_over_ipv4</b> encapsulation, when the tunnel key per <b>Logical_Switch</b> model is in use, this column is the VXLAN VNI that identifies a logical switch. It must be in the range 0 to 16,777,215.</dd>
</dl>

<p><i>Replication Mode:</i></p>
<p>For handling L2 broadcast, multicast and unknown unicast traffic, packets can be sent to all members of a logical switch referenced by a physical switch. There are different modes to replicate the packets. The default mode of replication is to send the traffic to a service node, which can be a hypervisor, server or appliance, and let the service node handle replication to other transport nodes (hypervisors or other VTEP physical switches). This mode is called service node replication. An alternate mode of replication, called source node replication involves the source node sending to all other transport nodes. Hypervisors are always responsible for doing their own replication for locally attached VMs in both modes. Service node replication mode is the default and considered a basic requirement because it only requires sending the packet to a single transport node.</p>
<dl> 
<dt><b>replication_mode</b>: optional string, either <b>service_node</b> or <b>source_node</b></dt> 
<dd>This optional column defines the replication mode per <b>Logical_Switch</b>. There are 2 valid values, <b>service_node</b> and <b>source_node</b>. If the column is not set, the replication mode defaults to service_node.</dd>
</dl>

<p><i>Identification:</i></p>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>Symbolic name for the logical switch.</dd> 
<dt><b>description</b>: string</dt> 
<dd>An extended description for the logical switch, such as its switch login banner.</dd>
</dl>

<p><i>Common Column:</i></p>
<p>The overall purpose of this column is described under <b>Common</b> <b>Column</b> at the beginning of this document.</p>
<dl> 
<dt><b>other_config</b>: map of string-string pairs</dt> 

</dl> <h2>Ucast_Macs_Local TABLE</h2>
<p>Mapping of unicast MAC addresses to tunnels (physical locators). This table is written by the HSC, so it contains the MAC addresses that have been learned on physical ports by a VTEP.</p> <h3>Summary:</h3>
<dl> 
<dt><b>MAC</b></dt> 
<dd>string</dd> 
<dt><b>logical_switch</b></dt> 
<dd><b>Logical_Switch</b></dd> 
<dt><b>locator</b></dt> 
<dd><b>Physical_Locator</b></dd> 
<dt><b>ipaddr</b></dt> 
<dd>string</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>MAC</b>: string</dt> 
<dd>A MAC address that has been learned by the VTEP.</dd> 
<dt><b>logical_switch</b>: <b>Logical_Switch</b></dt> 
<dd>The Logical switch to which this mapping applies.</dd> 
<dt><b>locator</b>: <b>Physical_Locator</b></dt> 
<dd>The physical locator to be used to reach this MAC address. In this table, the physical locator will be one of the tunnel IP addresses of the appropriate VTEP.</dd> 
<dt><b>ipaddr</b>: string</dt> 
<dd>The IP address to which this MAC corresponds. Optional field for the purpose of ARP supression.</dd>
</dl> <h2>Ucast_Macs_Remote TABLE</h2>
<p>Mapping of unicast MAC addresses to tunnels (physical locators). This table is written by the NVC, so it contains the MAC addresses that the NVC has learned. These include VM MAC addresses, in which case the physical locators will be hypervisor IP addresses. The NVC will also report MACs that it has learned from other HSCs in the network, in which case the physical locators will be tunnel IP addresses of the corresponding VTEPs.</p> <h3>Summary:</h3>
<dl> 
<dt><b>MAC</b></dt> 
<dd>string</dd> 
<dt><b>logical_switch</b></dt> 
<dd><b>Logical_Switch</b></dd> 
<dt><b>locator</b></dt> 
<dd><b>Physical_Locator</b></dd> 
<dt><b>ipaddr</b></dt> 
<dd>string</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>MAC</b>: string</dt> 
<dd>A MAC address that has been learned by the NVC.</dd> 
<dt><b>logical_switch</b>: <b>Logical_Switch</b></dt> 
<dd>The Logical switch to which this mapping applies.</dd> 
<dt><b>locator</b>: <b>Physical_Locator</b></dt> 
<dd>The physical locator to be used to reach this MAC address. In this table, the physical locator will be either a hypervisor IP address or a tunnel IP addresses of another VTEP.</dd> 
<dt><b>ipaddr</b>: string</dt> 
<dd>The IP address to which this MAC corresponds. Optional field for the purpose of ARP supression.</dd>
</dl> <h2>Mcast_Macs_Local TABLE</h2>
<p>Mapping of multicast MAC addresses to tunnels (physical locators). This table is written by the HSC, so it contains the MAC addresses that have been learned on physical ports by a VTEP. These may be learned by IGMP snooping, for example. This table also specifies how to handle unknown unicast and broadcast packets.</p> <h3>Summary:</h3>
<dl> 
<dt><b>MAC</b></dt> 
<dd>string</dd> 
<dt><b>logical_switch</b></dt> 
<dd><b>Logical_Switch</b></dd> 
<dt><b>locator_set</b></dt> 
<dd><b>Physical_Locator_Set</b></dd> 
<dt><b>ipaddr</b></dt> 
<dd>string</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>MAC</b>: string</dt> 
<dd>A MAC address that has been learned by the VTEP.</dd> 
 
<dd>The keyword <b>unknown-dst</b> is used as a special ``Ethernet address’’ that indicates the locations to which packets in a logical switch whose destination addresses do not otherwise appear in <b>Ucast_Macs_Local</b> (for unicast addresses) or <b>Mcast_Macs_Local</b> (for multicast addresses) should be sent.</dd> 
<dt><b>logical_switch</b>: <b>Logical_Switch</b></dt> 
<dd>The Logical switch to which this mapping applies.</dd> 
<dt><b>locator_set</b>: <b>Physical_Locator_Set</b></dt> 
<dd>The physical locator set to be used to reach this MAC address. In this table, the physical locator set will be contain one or more tunnel IP addresses of the appropriate VTEP(s).</dd> 
<dt><b>ipaddr</b>: string</dt> 
<dd>The IP address to which this MAC corresponds. Optional field for the purpose of ARP supression.</dd>
</dl> <h2>Mcast_Macs_Remote TABLE</h2>
<p>Mapping of multicast MAC addresses to tunnels (physical locators). This table is written by the NVC, so it contains the MAC addresses that the NVC has learned. This table also specifies how to handle unknown unicast and broadcast packets.</p>
<p>Multicast packet replication may be handled by a service node, in which case the physical locators will be IP addresses of service nodes. If the VTEP supports replication onto multiple tunnels, using source node replication, then this may be used to replicate directly onto VTEP-hypervisor or VTEP-VTEP tunnels.</p> <h3>Summary:</h3>
<dl> 
<dt><b>MAC</b></dt> 
<dd>string</dd> 
<dt><b>logical_switch</b></dt> 
<dd><b>Logical_Switch</b></dd> 
<dt><b>locator_set</b></dt> 
<dd><b>Physical_Locator_Set</b></dd> 
<dt><b>ipaddr</b></dt> 
<dd>string</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>MAC</b>: string</dt> 
<dd>A MAC address that has been learned by the NVC.</dd> 
 
<dd>The keyword <b>unknown-dst</b> is used as a special ``Ethernet address’’ that indicates the locations to which packets in a logical switch whose destination addresses do not otherwise appear in <b>Ucast_Macs_Remote</b> (for unicast addresses) or <b>Mcast_Macs_Remote</b> (for multicast addresses) should be sent.</dd> 
<dt><b>logical_switch</b>: <b>Logical_Switch</b></dt> 
<dd>The Logical switch to which this mapping applies.</dd> 
<dt><b>locator_set</b>: <b>Physical_Locator_Set</b></dt> 
<dd>The physical locator set to be used to reach this MAC address. In this table, the physical locator set will be either a set of service nodes when service node replication is used or the set of transport nodes (defined as hypervisors or VTEPs) participating in the associated logical switch, when source node replication is used. When service node replication is used, the VTEP should send packets to one member of the locator set that is known to be healthy and reachable, which could be determined by BFD. When source node replication is used, the VTEP should send packets to all members of the locator set.</dd> 
<dt><b>ipaddr</b>: string</dt> 
<dd>The IP address to which this MAC corresponds. Optional field for the purpose of ARP supression.</dd>
</dl> <h2>Logical_Router TABLE</h2>
<p>A logical router, or VRF. A logical router may be connected to one or more logical switches. Subnet addresses and interface addresses may be configured on the interfaces.</p> <h3>Summary:</h3>
<dl> 
<dt><b>switch_binding</b></dt> 
<dd>map of string-<b>Logical_Switch</b> pairs</dd> 
<dt><b>static_routes</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>acl_binding</b></dt> 
<dd>map of string-<b>ACL</b> pairs</dd> 
<dt><i>Identification:</i></dt> 

</dl>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>description</b></dt> 
<dd>string</dd>
</dl><dl> 
<dt><i>Error Notification:</i></dt> 

</dl>
<dl> 
<dt><b>LR_fault_status : invalid_ACL_binding</b></dt> 
<dd>none</dd> 
<dt><b>LR_fault_status : unspecified_fault</b></dt> 
<dd>none</dd>
</dl><dl> 
<dt><i>Common Column:</i></dt> 

</dl>
<dl> 
<dt><b>other_config</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>switch_binding</b>: map of string-<b>Logical_Switch</b> pairs</dt> 
<dd>Maps from an IPv4 or IPv6 address prefix in CIDR notation to a logical switch. Multiple prefixes may map to the same switch. By writing a 32-bit (or 128-bit for v6) address with a /N prefix length, both the router’s interface address and the subnet prefix can be configured. For example, 192.68.1.1/24 creates a /24 subnet for the logical switch attached to the interface and assigns the address 192.68.1.1 to the router interface.</dd> 
<dt><b>static_routes</b>: map of string-string pairs</dt> 
<dd>One or more static routes, mapping IP prefixes to next hop IP addresses.</dd> 
<dt><b>acl_binding</b>: map of string-<b>ACL</b> pairs</dt> 
<dd>Maps ACLs to logical router interfaces. The router interfaces are indicated using IP address notation, and must be the same interfaces created in the <b>switch_binding</b> column. For example, an ACL could be associated with the logical router interface with an address of 192.68.1.1 as defined in the example above.</dd>
</dl>

<p><i>Identification:</i></p>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>Symbolic name for the logical router.</dd> 
<dt><b>description</b>: string</dt> 
<dd>An extended description for the logical router.</dd>
</dl>

<p><i>Error Notification:</i></p>
<p>An entry in this column indicates to the NVC that the HSC has encountered a fault in configuring state related to the logical router.</p>
<dl> 
<dt><b>LR_fault_status : invalid_ACL_binding</b>: none</dt> 
<dd>Indicates that an error has occurred in associating an ACL with a logical router port.</dd> 
<dt><b>LR_fault_status : unspecified_fault</b>: none</dt> 
<dd>Indicates that an error has occurred in configuring the logical router but that no more specific information is available.</dd>
</dl>

<p><i>Common Column:</i></p>
<p>The overall purpose of this column is described under <b>Common</b> <b>Column</b> at the beginning of this document.</p>
<dl> 
<dt><b>other_config</b>: map of string-string pairs</dt> 

</dl> <h2>Arp_Sources_Local TABLE</h2>
<p>MAC address to be used when a VTEP issues ARP requests on behalf of a logical router.</p>
<p>A distributed logical router is implemented by a set of VTEPs (both hardware VTEPs and vswitches). In order for a given VTEP to populate the local ARP cache for a logical router, it issues ARP requests with a source MAC address that is unique to the VTEP. A single per-VTEP MAC can be re-used across all logical networks. This table contains the MACs that are used by the VTEPs of a given HSC. The table provides the mapping from MAC to physical locator for each VTEP so that replies to the ARP requests can be sent back to the correct VTEP using the appropriate physical locator.</p> <h3>Summary:</h3>
<dl> 
<dt><b>src_mac</b></dt> 
<dd>string</dd> 
<dt><b>locator</b></dt> 
<dd><b>Physical_Locator</b></dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>src_mac</b>: string</dt> 
<dd>The source MAC to be used by a given VTEP.</dd> 
<dt><b>locator</b>: <b>Physical_Locator</b></dt> 
<dd>The <b>Physical_Locator</b> to use for replies to ARP requests from this MAC address.</dd>
</dl> <h2>Arp_Sources_Remote TABLE</h2>
<p>MAC address to be used when a remote VTEP issues ARP requests on behalf of a logical router.</p>
<p>This table is the remote counterpart of <b>Arp_sources_local</b>. The NVC writes this table to notify the HSC of the MACs that will be used by remote VTEPs when they issue ARP requests on behalf of a distributed logical router.</p> <h3>Summary:</h3>
<dl> 
<dt><b>src_mac</b></dt> 
<dd>string</dd> 
<dt><b>locator</b></dt> 
<dd><b>Physical_Locator</b></dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>src_mac</b>: string</dt> 
<dd>The source MAC to be used by a given VTEP.</dd> 
<dt><b>locator</b>: <b>Physical_Locator</b></dt> 
<dd>The <b>Physical_Locator</b> to use for replies to ARP requests from this MAC address.</dd>
</dl> <h2>Physical_Locator_Set TABLE</h2>
<p>A set of one or more <b>Physical_Locator</b>s.</p>
<p>This table exists only because OVSDB does not have a way to express the type ``map from string to one or more <b>Physical_Locator</b> records.’’</p> <h3>Summary:</h3>
<dl> 
<dt><b>locators</b></dt> 
<dd>immutable set of 1 or more <b>Physical_Locator</b>s</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>locators</b>: immutable set of 1 or more <b>Physical_Locator</b>s</dt> 

</dl> <h2>Physical_Locator TABLE</h2>
<p>Identifies an endpoint to which logical switch traffic may be encapsulated and forwarded.</p>
<p>The <b>vxlan_over_ipv4</b> encapsulation, the only encapsulation defined so far, can use either tunnel key model described in the ``Per Logical-Switch Tunnel Key’’ section in the <b>Logical_Switch</b> table. When the tunnel key per <b>Logical_Switch</b> model is in use, the <b>tunnel_key</b> column in the <b>Logical_Switch</b> table is filled with a VNI and the <b>tunnel_key</b> column in this table is empty; in the key-per-tunnel model, the opposite is true. The former model is older, and thus likely to be more widely supported. See the ``Per Logical-Switch Tunnel Key’’ section in the <b>Logical_Switch</b> table for further discussion of the model.</p> <h3>Summary:</h3>
<dl> 
<dt><b>encapsulation_type</b></dt> 
<dd>immutable string, must be <b>vxlan_over_ipv4</b></dd> 
<dt><b>dst_ip</b></dt> 
<dd>immutable string</dd> 
<dt><b>tunnel_key</b></dt> 
<dd>optional integer</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>encapsulation_type</b>: immutable string, must be <b>vxlan_over_ipv4</b></dt> 
<dd>The type of tunneling encapsulation.</dd> 
<dt><b>dst_ip</b>: immutable string</dt> 
<dd>For <b>vxlan_over_ipv4</b> encapsulation, the IPv4 address of the VXLAN tunnel endpoint.</dd> 
 
<dd>We expect that this column could be used for IPv4 or IPv6 addresses in encapsulations to be introduced later.</dd> 
<dt><b>tunnel_key</b>: optional integer</dt> 
<dd>This column is used only in the tunnel key per <b>Logical_Switch</b>+<b>Physical_Locator</b> model (see above).</dd> 
 
<dd>For <b>vxlan_over_ipv4</b> encapsulation, when the <b>Logical_Switch</b>+<b>Physical_Locator</b> model is in use, this column is the VXLAN VNI. It must be in the range 0 to 16,777,215.</dd>
</dl> <h2>ACL_entry TABLE</h2>
<p>Describes the individual entries that comprise an Access Control List.</p>
<p>Each entry in the table is a single rule to match on certain header fields. While there are a large number of fields that can be matched on, most hardware cannot match on arbitrary combinations of fields. It is common to match on either L2 fields (described below in the L2 group of columns) or L3/L4 fields (the L3/L4 group of columns) but not both. The hardware switch controller may log an error if an ACL entry requires it to match on an incompatible mixture of fields.</p> <h3>Summary:</h3>
<dl> 
<dt><b>sequence</b></dt> 
<dd>integer</dd> 
<dt><i>L2 fields:</i></dt> 

</dl>
<dl> 
<dt><b>source_mac</b></dt> 
<dd>optional string</dd> 
<dt><b>dest_mac</b></dt> 
<dd>optional string</dd> 
<dt><b>ethertype</b></dt> 
<dd>optional string</dd>
</dl><dl> 
<dt><i>L3/L4 fields:</i></dt> 

</dl>
<dl> 
<dt><b>source_ip</b></dt> 
<dd>optional string</dd> 
<dt><b>source_mask</b></dt> 
<dd>optional string</dd> 
<dt><b>dest_ip</b></dt> 
<dd>optional string</dd> 
<dt><b>dest_mask</b></dt> 
<dd>optional string</dd> 
<dt><b>protocol</b></dt> 
<dd>optional integer</dd> 
<dt><b>source_port_min</b></dt> 
<dd>optional integer</dd> 
<dt><b>source_port_max</b></dt> 
<dd>optional integer</dd> 
<dt><b>dest_port_min</b></dt> 
<dd>optional integer</dd> 
<dt><b>dest_port_max</b></dt> 
<dd>optional integer</dd> 
<dt><b>tcp_flags</b></dt> 
<dd>optional integer</dd> 
<dt><b>tcp_flags_mask</b></dt> 
<dd>optional integer</dd> 
<dt><b>icmp_type</b></dt> 
<dd>optional integer</dd> 
<dt><b>icmp_code</b></dt> 
<dd>optional integer</dd>
</dl><dl> 
<dt><b>direction</b></dt> 
<dd>string, either <b>egress</b> or <b>ingress</b></dd> 
<dt><b>action</b></dt> 
<dd>string, either <b>deny</b> or <b>permit</b></dd> 
<dt><i>Error Notification:</i></dt> 

</dl>
<dl> 
<dt><b>acle_fault_status : invalid_acl_entry</b></dt> 
<dd>none</dd> 
<dt><b>acle_fault_status : unspecified_fault</b></dt> 
<dd>none</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>sequence</b>: integer</dt> 
<dd>The sequence number for the ACL entry for the purpose of ordering entries in an ACL. Lower numbered entries are matched before higher numbered entries.</dd>
</dl>

<p><i>L2 fields:</i></p>
<dl> 
<dt><b>source_mac</b>: optional string</dt> 
<dd>Source MAC address, in the form <i>xx</i>:<i>xx</i>:<i>xx</i>:<i>xx</i>:<i>xx</i>:<i>xx</i></dd> 
<dt><b>dest_mac</b>: optional string</dt> 
<dd>Destination MAC address, in the form <i>xx</i>:<i>xx</i>:<i>xx</i>:<i>xx</i>:<i>xx</i>:<i>xx</i></dd> 
<dt><b>ethertype</b>: optional string</dt> 
<dd>Ethertype in hexadecimal, in the form <i>0xAAAA</i></dd>
</dl>

<p><i>L3/L4 fields:</i></p>
<dl> 
<dt><b>source_ip</b>: optional string</dt> 
<dd>Source IP address, in the form <i>xx.xx.xx.xx</i> for IPv4 or appropriate colon-separated hexadecimal notation for IPv6.</dd> 
<dt><b>source_mask</b>: optional string</dt> 
<dd>Mask that determines which bits of source_ip to match on, in the form <i>xx.xx.xx.xx</i> for IPv4 or appropriate colon-separated hexadecimal notation for IPv6.</dd> 
<dt><b>dest_ip</b>: optional string</dt> 
<dd>Destination IP address, in the form <i>xx.xx.xx.xx</i> for IPv4 or appropriate colon-separated hexadecimal notation for IPv6.</dd> 
<dt><b>dest_mask</b>: optional string</dt> 
<dd>Mask that determines which bits of dest_ip to match on, in the form <i>xx.xx.xx.xx</i> for IPv4 or appropriate colon-separated hexadecimal notation for IPv6.</dd> 
<dt><b>protocol</b>: optional integer</dt> 
<dd>Protocol number in the IPv4 header, or value of the &quot;next header&quot; field in the IPv6 header.</dd> 
<dt><b>source_port_min</b>: optional integer</dt> 
<dd>Lower end of the range of source port values. The value specified is included in the range.</dd> 
<dt><b>source_port_max</b>: optional integer</dt> 
<dd>Upper end of the range of source port values. The value specified is included in the range.</dd> 
<dt><b>dest_port_min</b>: optional integer</dt> 
<dd>Lower end of the range of destination port values. The value specified is included in the range.</dd> 
<dt><b>dest_port_max</b>: optional integer</dt> 
<dd>Upper end of the range of destination port values. The value specified is included in the range.</dd> 
<dt><b>tcp_flags</b>: optional integer</dt> 
<dd>Integer representing the value of TCP flags to match. For example, the SYN flag is the second least significant bit in the TCP flags. Hence a value of 2 would indicate that the &quot;SYN&quot; flag should be set (assuming an appropriate mask).</dd> 
<dt><b>tcp_flags_mask</b>: optional integer</dt> 
<dd>Integer representing the mask to apply when matching TCP flags. For example, a value of 2 would imply that the &quot;SYN&quot; flag should be matched and all other flags ignored.</dd> 
<dt><b>icmp_type</b>: optional integer</dt> 
<dd>ICMP type to be matched.</dd> 
<dt><b>icmp_code</b>: optional integer</dt> 
<dd>ICMP code to be matched.</dd> 
<dt><b>direction</b>: string, either <b>egress</b> or <b>ingress</b></dt> 
<dd>Direction of traffic to match on the specified port, either &quot;ingress&quot; (toward the logical switch or router) or &quot;egress&quot; (leaving the logical switch or router).</dd> 
<dt><b>action</b>: string, either <b>deny</b> or <b>permit</b></dt> 
<dd>Action to take for this rule, either &quot;permit&quot; or &quot;deny&quot;.</dd>
</dl>

<p><i>Error Notification:</i></p>
<p>An entry in this column indicates to the NVC that the ACL could not be configured as requested. The switch must clear this column when the error has been cleared.</p>
<dl> 
<dt><b>acle_fault_status : invalid_acl_entry</b>: none</dt> 
<dd>Indicates that an ACL entry requested by the controller could not be instantiated by the switch, e.g. because it requires an unsupported combination of fields to be matched.</dd> 
<dt><b>acle_fault_status : unspecified_fault</b>: none</dt> 
<dd>Indicates that an error has occurred in configuring the ACL entry but no more specific information is available.</dd>
</dl> <h2>ACL TABLE</h2>
<p>Access Control List table. Each ACL is constructed as a set of entries from the <b>ACL_entry</b> table. Packets that are not matched by any entry in the ACL are allowed by default.</p> <h3>Summary:</h3>
<dl> 
<dt><b>acl_entries</b></dt> 
<dd>set of 1 or more <b>ACL_entry</b>s</dd> 
<dt><b>acl_name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><i>Error Notification:</i></dt> 

</dl>
<dl> 
<dt><b>acl_fault_status : invalid_acl</b></dt> 
<dd>none</dd> 
<dt><b>acl_fault_status : resource_shortage</b></dt> 
<dd>none</dd> 
<dt><b>acl_fault_status : unspecified_fault</b></dt> 
<dd>none</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>acl_entries</b>: set of 1 or more <b>ACL_entry</b>s</dt> 
<dd>A set of references to entries in the <b>ACL_entry</b> table.</dd> 
<dt><b>acl_name</b>: string (must be unique within table)</dt> 
<dd>A human readable name for the ACL, which may (for example) be displayed on the switch CLI.</dd>
</dl>

<p><i>Error Notification:</i></p>
<p>An entry in this column indicates to the NVC that the ACL could not be configured as requested. The switch must clear this column when the error has been cleared.</p>
<dl> 
<dt><b>acl_fault_status : invalid_acl</b>: none</dt> 
<dd>Indicates that an ACL requested by the controller could not be instantiated by the switch, e.g., because it requires an unsupported combination of fields to be matched.</dd> 
<dt><b>acl_fault_status : resource_shortage</b>: none</dt> 
<dd>Indicates that an ACL requested by the controller could not be instantiated by the switch due to a shortage of resources (e.g. TCAM space).</dd> 
<dt><b>acl_fault_status : unspecified_fault</b>: none</dt> 
<dd>Indicates that an error has occurred in configuring the ACL but no more specific information is available.</dd>
</dl>

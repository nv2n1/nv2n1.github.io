---
title: "ovn-ic-sb(5)"
name: "ovn-ic-sb"
section: "5"
letter: "o"
url: "/docs/linux/man/5-ovn-ic-sb/"
description: "ovn-ic-sb – OVN_IC_Southbound database schema"
---

<p>ovn-ic-sb – OVN_IC_Southbound database schema</p>
<p>This database holds configuration and state for interconnecting different OVN deployments. The content of the database is populated and used by the <b>ovn-ic</b> program in each OVN deployment, and not supposed to be directly used by CMS or end user.</p>
<p>The OVN Interconnection Southbound database is shared by <b>ovn-ic</b> program in each OVN deployment. It contains interconnection information from all related OVN deployments, and is used as the intermediate store for each OVN deployment to exchange the information. The <b>ovn-ic</b> program in each deployment is responsible for syncing the data between this database and the its own northbound and southbound databases.</p> <h3>Database Structure</h3>
<p>The OVN Interconnection Southbound database contains classes of data with different properties, as described in the sections below.</p>

<p><i>Availability Zone Specific Information</i></p>
<p>These tables contain objects that are availability zone specific. Each object is owned and populated by one availability zone, and read by other availability zones.</p>
<p>The <b>Availability_Zone</b>, <b>Gateway</b>, <b>Encap</b> and <b>Port_Binding</b> tables are the availability zone specific tables.</p>

<p><i>Global Information</i></p>
<p>The data that does not belong to any specific availability zone but is common for all availability zones.</p>
<p>The <b>Datapath_Binding</b> table contains the common datapath binding information.</p>

<p><i>Common Columns</i></p>
<p>Each of the tables in this database contains a special column, named <b>external_ids</b>. This column has the same form and purpose each place it appears.</p> <dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>Key-value pairs for use by <b>ovn-ic</b>.</dd>
</dl> <h2>TABLE SUMMARY</h2>
<p>The following list summarizes the purpose of each of the tables in the <b>OVN_IC_Southbound</b> database. Each table is described in more detail on a later page.</p>
<dl> 
<dt>Table</dt> 
<dd>Purpose</dd>
</dl>
<dl> 
<dt><b>IC_SB_Global</b></dt> 
<dd>IC Southbound configuration</dd> 
<dt><b>Availability_Zone</b></dt> 
<dd>Availability Zone Information</dd> 
<dt><b>Gateway</b></dt> 
<dd>Interconnection Gateway Information</dd> 
<dt><b>Encap</b></dt> 
<dd>Encapsulation Types</dd> 
<dt><b>Datapath_Binding</b></dt> 
<dd>Transit Switch Datapath Bindings</dd> 
<dt><b>Port_Binding</b></dt> 
<dd>Transit Port Bindings</dd> 
<dt><b>Route</b></dt> 
<dd>Route</dd> 
<dt><b>Connection</b></dt> 
<dd>OVSDB client connections.</dd> 
<dt><b>SSL</b></dt> 
<dd>SSL configuration.</dd> 
<dt><b>Service_Monitor</b></dt> 
<dd>Service_Monitor configuration.</dd> 
<dt><b>Address_Set</b></dt> 
<dd>Address Sets</dd>
</dl> <h2>IC_SB_Global TABLE</h2>
<p>Interconnection Southbound configuration. This table must have exactly one row.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Status:</i></dt> 

</dl>
<dl> 
<dt><b>nb_ic_cfg</b></dt> 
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
<dt><i>Connection Options:</i></dt> 

</dl>
<dl> 
<dt><b>connections</b></dt> 
<dd>set of <b>Connection</b>s</dd> 
<dt><b>ssl</b></dt> 
<dd>optional <b>SSL</b></dd>
</dl> <h3>Details:</h3>
<p><i>Status:</i></p>
<p>This column allow a client to track the overall configuration state of the system.</p>
<dl> 
<dt><b>nb_ic_cfg</b>: integer</dt> 
<dd>Sequence number for the configuration. When a CMS or <b>ovn-ic-nbctl</b> updates the Interconnect northbound database, it increments the <b>nb_ic_cfg</b> column in the <b>NB_IC_Global</b> table in the Interconnect northbound database. when <b>OVN-ICs</b> updates the southbound database to bring it up to date with these changes, one <b>OVN-IC</b> updates this column to the same value.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd> 
<dt><b>options</b>: map of string-string pairs</dt> 

</dl>

<p><i>Connection Options:</i></p>
<dl> 
<dt><b>connections</b>: set of <b>Connection</b>s</dt> 
<dd>Database clients to which the Open vSwitch database server should connect or on which it should listen, along with options for how these connections should be configured. See the <b>Connection</b> table for more information.</dd> 
<dt><b>ssl</b>: optional <b>SSL</b></dt> 
<dd>Global SSL/TLS configuration.</dd>
</dl> <h2>Availability_Zone TABLE</h2>
<p>Each row in this table represents an Availability Zone. Each OVN deployment is considered an availability zone from OVN control plane perspective, with its own central components, such as northbound and southbound databases and <b>ovn-northd</b> daemon.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>nb_ic_cfg</b></dt> 
<dd>integer</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>A name that uniquely identifies the availability zone.</dd> 
<dt><b>nb_ic_cfg</b>: integer</dt> 
<dd>This column is used by the <b>OVN-IC</b> to inform that this IC instance is aligned with the changes in INB</dd>
</dl> <h2>Gateway TABLE</h2>
<p>Each row in this table represents a interconnection gateway chassis in an availability zone.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>availability_zone</b></dt> 
<dd><b>Availability_Zone</b></dd> 
<dt><b>hostname</b></dt> 
<dd>string</dd> 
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
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>The name of the gateway. See <b>name</b> column of the OVN Southbound database’s <b>Chassis</b> table.</dd> 
<dt><b>availability_zone</b>: <b>Availability_Zone</b></dt> 
<dd>The availability zone that the gateway belongs to.</dd> 
<dt><b>hostname</b>: string</dt> 
<dd>The hostname of the gateway.</dd>
</dl>

<p><i>Common Columns:</i></p>
<p>The overall purpose of these columns is described under <b>Common</b> <b>Columns</b> at the beginning of this document.</p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 

</dl>

<p><i>Encapsulation Configuration:</i></p>
<p>OVN uses encapsulation to transmit logical dataplane packets between gateways.</p>
<dl> 
<dt><b>encaps</b>: set of 1 or more <b>Encap</b>s</dt> 
<dd>Points to supported encapsulation configurations to transmit logical dataplane packets to this gateway. Each entry is a <b>Encap</b> record that describes the configuration. See <b>encaps</b> column of the OVN Southbound database’s <b>Chassis</b> table.</dd>
</dl> <h2>Encap TABLE</h2>
<p>The <b>encaps</b> column in the <b>Gateway</b> table refers to rows in this table to identify how OVN may transmit logical dataplane packets to this gateway.</p> <h3>Summary:</h3>
<dl> 
<dt><b>type</b></dt> 
<dd>string, either <b>geneve</b> or <b>vxlan</b></dd> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>ip</b></dt> 
<dd>string</dd> 
<dt><b>gateway_name</b></dt> 
<dd>string</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>type</b>: string, either <b>geneve</b> or <b>vxlan</b></dt> 
<dd>The encapsulation to use to transmit packets to this gateway. See <b>type</b> column of the OVN Southbound database’s <b>Encap</b> table.</dd> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>Options for configuring the encapsulation, which may be <b>type</b> specific. See <b>options</b> column of the OVN Southbound database’s <b>Encap</b> table.</dd> 
<dt><b>ip</b>: string</dt> 
<dd>The IPv4 address of the encapsulation tunnel endpoint.</dd> 
<dt><b>gateway_name</b>: string</dt> 
<dd>The name of the gateway that created this encap.</dd>
</dl> <h2>Datapath_Binding TABLE</h2>
<p>Each row in this table represents a logical datapath for a transit logical switch configured in the OVN Interconnection Northbound database’s <b>Transit_Switch</b> table.</p> <h3>Summary:</h3>
<dl> 
<dt><b>transit_switch</b></dt> 
<dd>string</dd> 
<dt><b>type</b></dt> 
<dd>optional string, either <b>transit-router</b> or <b>transit-switch</b></dd> 
<dt><b>nb_ic_uuid</b></dt> 
<dd>optional uuid</dd> 
<dt><b>tunnel_key</b></dt> 
<dd>integer, in range 1 to 16,777,215</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>transit_switch</b>: string</dt> 
<dd>The name of the transit logical switch or router that is configured in the OVN Interconnection Northbound database’s <b>Transit_Switch</b> or <b>Transit_Router</b> table. Note: The name of transit router is stored in the same column due to the backward compatibility.</dd> 
<dt><b>type</b>: optional string, either <b>transit-router</b> or <b>transit-switch</b></dt> 
<dd>Can be one of <b>transit-switch</b> or <b>transit-router</b></dd> 
<dt><b>nb_ic_uuid</b>: optional uuid</dt> 
<dd>This is the UUID of the corresponding northbound IC logical datapath represented by this southbound <b>Datapath_Binding</b>.</dd> 
<dt><b>tunnel_key</b>: integer, in range 1 to 16,777,215</dt> 
<dd>The tunnel key value to which the logical datapath is bound. The key can be generated by any <b>ovn-ic</b> but the same key is shared by all availability zones so that the logical datapaths can be peered across them. A tunnel key for transit switch datapath binding must be globally unique.</dd> 
 
<dd>For more information about the meanings of a tunnel key, see <b>tunnel_key</b> column of the OVN Southbound database’s <b>Datapath_Binding</b> table.</dd>
</dl>

<p><i>Common Columns:</i></p>
<p>The overall purpose of these columns is described under <b>Common</b> <b>Columns</b> at the beginning of this document.</p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 

</dl> <h2>Port_Binding TABLE</h2>
<p>Each row in this table binds a logical port on the transit switch to a physical gateway and a tunnel key. Each port on the transit switch belongs to a specific availability zone.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Core Features:</i></dt> 

</dl>
<dl> 
<dt><b>transit_switch</b></dt> 
<dd>string</dd> 
<dt><b>logical_port</b></dt> 
<dd>string (must be unique within table)</dd> 
<dt><b>availability_zone</b></dt> 
<dd><b>Availability_Zone</b></dd> 
<dt><b>encap</b></dt> 
<dd>optional weak reference to <b>Encap</b></dd> 
<dt><b>gateway</b></dt> 
<dd>string</dd> 
<dt><b>tunnel_key</b></dt> 
<dd>integer, in range 1 to 32,767</dd> 
<dt><b>address</b></dt> 
<dd>string</dd> 
<dt><b>type</b></dt> 
<dd>optional string, either <b>transit-router-port</b> or <b>transit-switch-port</b></dd> 
<dt><b>nb_ic_uuid</b></dt> 
<dd>optional uuid</dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<p><i>Core Features:</i></p>
<dl> 
<dt><b>transit_switch</b>: string</dt> 
<dd>The name of the transit switch that the corresponding logical port belongs to.</dd> 
<dt><b>logical_port</b>: string (must be unique within table)</dt> 
<dd>A logical port, taken from <b>name</b> in the OVN_Northbound database’s <b>Logical_Switch_Port</b> table. The logical port name must be unique across all availability zones.</dd> 
<dt><b>availability_zone</b>: <b>Availability_Zone</b></dt> 
<dd>The availability zone that the port belongs to.</dd> 
<dt><b>encap</b>: optional weak reference to <b>Encap</b></dt> 
<dd>Points to supported encapsulation configurations to transmit logical dataplane packets to this gateway. Each entry is a <b>Encap</b> record that describes the configuration.</dd> 
<dt><b>gateway</b>: string</dt> 
<dd>The name of the gateway that this port is physically located.</dd> 
<dt><b>tunnel_key</b>: integer, in range 1 to 32,767</dt> 
<dd>A number that represents the logical port in the key (e.g. Geneve TLV) field carried within tunnel protocol packets. The key can be generated by any <b>ovn-ic</b> but the same key is shared by all availability zones so that the packets can go through the datapath pipelines of different availability zones.</dd> 
 
<dd>The tunnel ID must be unique within the scope of a logical datapath.</dd> 
 
<dd>For more information about tunnel key, see <b>tunnel_key</b> column of the OVN Southbound database’s <b>Port_Binding</b> table.</dd> 
<dt><b>address</b>: string</dt> 
<dd>The Ethernet address and IP addresses used by the corresponding logical router port peering with the transit switch port. It is a string combined with the value of <b>mac</b> column followed by the values in <b>networks</b> column in <b>Logical_Router_Port</b> table.</dd> 
<dt><b>type</b>: optional string, either <b>transit-router-port</b> or <b>transit-switch-port</b></dt> 
<dd>Can be one of <b>switch-port</b> or <b>router-port</b></dd> 
<dt><b>nb_ic_uuid</b>: optional uuid</dt> 
<dd>This is the UUID of the corresponding northbound IC logical datapath represented by this southbound <b>Datapath_Binding</b>.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Route TABLE</h2>
<p>Each row in this table represents a route advertised.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Core Features:</i></dt> 

</dl>
<dl> 
<dt><b>transit_switch</b></dt> 
<dd>string</dd> 
<dt><b>availability_zone</b></dt> 
<dd><b>Availability_Zone</b></dd> 
<dt><b>route_table</b></dt> 
<dd>string</dd> 
<dt><b>ip_prefix</b></dt> 
<dd>string</dd> 
<dt><b>nexthop</b></dt> 
<dd>string</dd> 
<dt><b>origin</b></dt> 
<dd>string, one of <b>connected-dynamic</b>, <b>connected</b>, <b>loadbalancer</b>, or <b>static</b></dd>
</dl><dl> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl><dl> 
<dt><i>Options:</i></dt> 

</dl>
<dl> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>options : override-connected</b></dt> 
<dd>optional string, either <b>true</b> or <b>false</b></dd>
</dl> <h3>Details:</h3>
<p><i>Core Features:</i></p>
<dl> 
<dt><b>transit_switch</b>: string</dt> 
<dd>The name of the transit switch, upon which the route is advertised.</dd> 
<dt><b>availability_zone</b>: <b>Availability_Zone</b></dt> 
<dd>The availability zone that has advertised the route.</dd> 
<dt><b>route_table</b>: string</dt> 
<dd>Route table within which this route was created. Empty value means <i>&lt;main&gt;</i> routing table.</dd> 
 
<dd>Routes for directly-connected networks will be learned to <i>&lt;main&gt;</i> routing table and if Logical Routers have more than one Transit Switch, which interconnects them, directly-connected routes will be added via each transit switch port and configured as ECMP routes. Additionally, these routes will be advertised to other AZ and learned into route table that has the same name in the remote logical router. When learned, these routes are automatically marked with the <b>override-connected</b> option, giving them higher priority than any local connected route with same prefix in that route table. This enables policy-based routing scenarios where traffic processed within a specific route table can be forcibly forwarded to remote AZ even when local connected route exists.</dd> 
 
<dd>Static routes within route tables will be advertised and learned only if interconnecting transit switch’s LRPs will have same value in <b>options:route_table</b> as NB <b>route_table</b> or ICSB <b>route_table</b> value respectively.</dd> 
<dt><b>ip_prefix</b>: string</dt> 
<dd>IP prefix of this route (e.g. 192.168.100.0/24).</dd> 
<dt><b>nexthop</b>: string</dt> 
<dd>Nexthop IP address for this route.</dd> 
<dt><b>origin</b>: string, one of <b>connected-dynamic</b>, <b>connected</b>, <b>loadbalancer</b>, or <b>static</b></dt> 
<dd>Can be one of <b>connected</b>, <b>static</b>, <b>connected-dynamic</b> or <b>loadbalancer</b>. Routes to directly-connected subnets - LRP’s CIDRs are inserted to OVN IC SB DB with <b>connected</b> value in <b>origin</b>. Static routes are inserted to OVN IC SB DB with <b>static</b> value. Routes for LB VIPs are inserted in OVN IC SB DB with <b>loadbalancer</b> value. Routes learned from dynamic routing are inserted in OVN IC SB DB with <b>connected-dynamic</b> value. Next when route is learned to another AZ NB DB by ovn-ic, route origin is synced to <b>options:origin</b>.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl>

<p><i>Options:</i></p>
<dl> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>This column provides general key/value settings. The supported options are described individually below.</dd> 
<dt><b>options : override-connected</b>: optional string, either <b>true</b> or <b>false</b></dt> 
<dd>This option is a copy of its Northbound DB counterpart.</dd> 
 
<dd>For connected routes this option is set to true if there is a route table associated with given connected route, i.e. <b>route_table</b> is not empty.</dd>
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
<dd>The specified SSL/TLS <i>port</i> on the given <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address. A valid SSL/TLS configuration must be provided when this form is used, this configuration can be specified via command-line options or the <b>SSL</b> table.</dd>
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

</dl> <h2>Service_Monitor TABLE</h2> <h3>Summary:</h3>
<dl> 
<dt><b>type</b></dt> 
<dd>optional string, must be <b>load-balancer</b></dd> 
<dt><b>ip</b></dt> 
<dd>string</dd> 
<dt><b>protocol</b></dt> 
<dd>optional string, either <b>tcp</b> or <b>udp</b></dd> 
<dt><b>port</b></dt> 
<dd>integer, in range 0 to 65,535</dd> 
<dt><b>logical_port</b></dt> 
<dd>string</dd> 
<dt><b>src_ip</b></dt> 
<dd>string</dd> 
<dt><b>src_mac</b></dt> 
<dd>string</dd> 
<dt><b>status</b></dt> 
<dd>optional string, one of <b>error</b>, <b>offline</b>, or <b>online</b></dd> 
<dt><b>target_availability_zone</b></dt> 
<dd>string</dd> 
<dt><b>source_availability_zone</b></dt> 
<dd>string</dd> 
<dt><b>options</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>type</b>: optional string, must be <b>load-balancer</b></dt> 
<dd>The type of the service. Only the value &quot;load-balancer&quot; is supported.</dd> 
<dt><b>ip</b>: string</dt> 
<dd>IP of the service to be monitored. Copy from SBDB record.</dd> 
<dt><b>protocol</b>: optional string, either <b>tcp</b> or <b>udp</b></dt> 
<dd>The protocol of the service. Copy from source Southbound Database record.</dd> 
<dt><b>port</b>: integer, in range 0 to 65,535</dt> 
<dd>The TCP or UDP port of the service. Copy from source Southbound Database record.</dd> 
<dt><b>logical_port</b>: string</dt> 
<dd>The VIF of the logical port on which the service is running. The <b>ovn-controller</b> that binds this <b>logical_port</b> monitors the service by sending periodic monitor packets. Copy from source Southbound Database record.</dd> 
<dt><b>src_ip</b>: string</dt> 
<dd>Source IPv4 or IPv6 address to use in the service monitor packet. Copy from source Southbound Database record.</dd> 
<dt><b>src_mac</b>: string</dt> 
<dd>Source Ethernet address to use in the service monitor packet. Copy from Southbound Database record.</dd> 
<dt><b>status</b>: optional string, one of <b>error</b>, <b>offline</b>, or <b>online</b></dt> 
<dd>The health status of the service monitor, synchronized from target Southbound Database.</dd> 
<dt><b>target_availability_zone</b>: string</dt> 
<dd>The Availability Zone where the monitored service endpoint is located.</dd> 
<dt><b>source_availability_zone</b>: string</dt> 
<dd>Availability Zone that initiated this monitor entry in ICSB and retains ownership for lifecycle management.</dd> 
<dt><b>options</b>: map of string-string pairs</dt> 
<dd>Same as in Table Service_Monitor in SBDB. Copy from source SBDB record.</dd> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>Same as in Table Service_Monitor in SBDB. Copy from source SBDB record.</dd>
</dl> <h2>Address_Set TABLE</h2>
<p>Each row in this table represents an advertised Address_Set. The combination of <b>name</b> and <b>availability_zone</b> is unique: each availability zone may advertise at most one address set with a given name. If multiple availability zones advertise address sets with the same name, a learning availability zone will merge the addresses from all of them into a single Northbound <b>Address_Set</b> entry.</p> <h3>Summary:</h3>
<dl> 
<dt><b>name</b></dt> 
<dd>string</dd> 
<dt><b>addresses</b></dt> 
<dd>set of strings</dd> 
<dt><b>availability_zone</b></dt> 
<dd><b>Availability_Zone</b></dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<dl> 
<dt><b>name</b>: string</dt> 
<dd>A name for the address set. Names are ASCII and must match <b>[a-zA-Z_.][a-zA-Z_.0-9]*</b>.</dd> 
<dt><b>addresses</b>: set of strings</dt> 
<dd>The set of addresses in string form.</dd> 
<dt><b>availability_zone</b>: <b>Availability_Zone</b></dt> 
<dd>The availability zone that has advertised the Address_Set.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl>

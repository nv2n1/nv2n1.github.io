---
title: "ovn-ic-nb(5)"
name: "ovn-ic-nb"
section: "5"
letter: "o"
url: "/docs/linux/man/5-ovn-ic-nb/"
description: "ovn-ic-nb – OVN_IC_Northbound database schema"
---

<p>ovn-ic-nb – OVN_IC_Northbound database schema</p>
<p>This database is the interface for cloud management system (CMS), such as OpenStack, to configure OVN interconnection settings. The CMS produces almost all of the contents of the database. The <b>ovn-ic</b> program monitors the database contents, transforms it, and stores it into the <b>OVN_IC_Southbound</b> database.</p>
<p>We generally speak of ``the’’ CMS, but one can imagine scenarios in which multiple CMSes manage different parts of OVN interconnection.</p> <h3>External IDs</h3>
<p>Each of the tables in this database contains a special column, named <b>external_ids</b>. This column has the same form and purpose each place it appears.</p> <dl> 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>Key-value pairs for use by the CMS. The CMS might use certain pairs, for example, to identify entities in its own configuration that correspond to those in this database.</dd>
</dl> <h2>TABLE SUMMARY</h2>
<p>The following list summarizes the purpose of each of the tables in the <b>OVN_IC_Northbound</b> database. Each table is described in more detail on a later page.</p>
<dl> 
<dt>Table</dt> 
<dd>Purpose</dd>
</dl>
<dl> 
<dt><b>IC_NB_Global</b></dt> 
<dd>IC Northbound configuration</dd> 
<dt><b>Transit_Switch</b></dt> 
<dd>Transit logical switch</dd> 
<dt><b>Transit_Router</b></dt> 
<dd>Transit logical router</dd> 
<dt><b>Transit_Router_Port</b></dt> 
<dd>Transit logical router</dd> 
<dt><b>Transit_Switch_Port</b></dt> 
<dd>Transit logical switch port</dd> 
<dt><b>SSL</b></dt> 
<dd>SSL configuration.</dd> 
<dt><b>Connection</b></dt> 
<dd>OVSDB client connections.</dd>
</dl> <h2>IC_NB_Global TABLE</h2>
<p>Northbound configuration for OVN interconnection. This table must have exactly one row.</p> <h3>Summary:</h3>
<dl> 
<dt><i>Status:</i></dt> 

</dl>
<dl> 
<dt><b>nb_ic_cfg</b></dt> 
<dd>integer</dd> 
<dt><b>sb_ic_cfg</b></dt> 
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
<dt><b>options : ic_probe_interval</b></dt> 
<dd>optional string</dd> 
<dt><b>options : vxlan_mode</b></dt> 
<dd>optional string</dd>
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
<p>These columns allow a client to track the overall configuration state of the system.</p>
<dl> 
<dt><b>nb_ic_cfg</b>: integer</dt> 
<dd>Sequence number for client to increment. When a client modifies the interconnect northbound database configuration and wishes to wait for <b>OVN-ICs</b> to handle this change and update the Interconnect southbound database, it may increment this sequence number.</dd> 
<dt><b>sb_ic_cfg</b>: integer</dt> 
<dd>Sequence number that one <b>OVN-IC</b> sets to the value of <b>nb_ic_cfg</b> after waiting to all the <b>OVN-ICs</b> finish applying their changes to interconnect southbound database.</dd>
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
<dt><b>options : ic_probe_interval</b>: optional string</dt> 
<dd>The inactivity probe interval of the connection to the OVN IC Northbound and Southbound databases from <b>ovn-ic</b>, in milliseconds. If the value is zero, it disables the connection keepalive feature.</dd> 
 
<dd>If the value is nonzero, then it will be forced to a value of at least 1000 ms.</dd> 
<dt><b>options : vxlan_mode</b>: optional string</dt> 
<dd>This field allows the client to enable VXLAN as encapsulation protocol for for cross-AZ traffic. Default value is false.</dd>
</dl>

<p><i>Connection Options:</i></p>
<dl> 
<dt><b>connections</b>: set of <b>Connection</b>s</dt> 
<dd>Database clients to which the Open vSwitch database server should connect or on which it should listen, along with options for how these connections should be configured. See the <b>Connection</b> table for more information.</dd> 
<dt><b>ssl</b>: optional <b>SSL</b></dt> 
<dd>Global SSL/TLS configuration.</dd>
</dl> <h2>Transit_Switch TABLE</h2>
<p>Each row represents one transit logical switch for interconnection between different OVN deployments (availability zones).</p> <h3>Summary:</h3>
<dl> 
<dt><i>Naming:</i></dt> 

</dl>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd>
</dl><dl> 
<dt><b>ports</b></dt> 
<dd>set of <b>Transit_Switch_Port</b>s</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>other_config</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<p><i>Naming:</i></p>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>A name that uniquely identifies the transit logical switch.</dd> 
<dt><b>ports</b>: set of <b>Transit_Switch_Port</b>s</dt> 
<dd>The transit switch’s <b>Transit_Switch_Port</b> ports.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>other_config</b>: map of string-string pairs</dt> 
 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Transit_Router TABLE</h2>
<p>Each row represents one transit logical router for interconnection between different OVN deployments (availability zones).</p> <h3>Summary:</h3>
<dl> 
<dt><i>Naming:</i></dt> 

</dl>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd>
</dl><dl> 
<dt><b>ports</b></dt> 
<dd>set of <b>Transit_Router_Port</b>s</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>other_config</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<p><i>Naming:</i></p>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>A name that uniquely identifies the transit logical router.</dd> 
<dt><b>ports</b>: set of <b>Transit_Router_Port</b>s</dt> 
<dd>The router’s ports.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>other_config</b>: map of string-string pairs</dt> 
 
<dt><b>external_ids</b>: map of string-string pairs</dt> 
<dd>See <b>External IDs</b> at the beginning of this document.</dd>
</dl> <h2>Transit_Router_Port TABLE</h2>
<p>Each row represents one transit logical router for interconnection between different OVN deployments (availability zones).</p> <h3>Summary:</h3>
<dl> 
<dt><i>Naming:</i></dt> 

</dl>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd>
</dl><dl> 
<dt><b>mac</b></dt> 
<dd>string</dd> 
<dt><b>chassis</b></dt> 
<dd>string</dd> 
<dt><b>tr_uuid</b></dt> 
<dd>uuid</dd> 
<dt><b>networks</b></dt> 
<dd>set of strings</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>other_config</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<p><i>Naming:</i></p>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>A name that uniquely identifies the transit logical router port.</dd> 
<dt><b>mac</b>: string</dt> 
<dd>The Ethernet address that belongs to this router port.</dd> 
<dt><b>chassis</b>: string</dt> 
<dd>The chassis this router port should be bound to.</dd> 
<dt><b>tr_uuid</b>: uuid</dt> 
<dd>This is the UUID of the northbound IC logical datapath this port is associated with.</dd> 
<dt><b>networks</b>: set of strings</dt> 
<dd>The IP addresses and netmasks of the router port. For example, <b>192.168.0.1/24</b> indicates that the router’s IP address is 192.168.0.1 and that packets destined to 192.168.0.<i>x</i> should be routed to this port. These are optional.</dd> 
 
<dd>A logical router port always adds a link-local IPv6 address (fe80::/64) automatically generated from the interface’s MAC address using the modified EUI-64 format.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>other_config</b>: map of string-string pairs</dt> 

</dl> <h2>Transit_Switch_Port TABLE</h2>
<p>Each row represents one transit logical switch port for interconnection between different OVN deployments (availability zones).</p> <h3>Summary:</h3>
<dl> 
<dt><i>Naming:</i></dt> 

</dl>
<dl> 
<dt><b>name</b></dt> 
<dd>string (must be unique within table)</dd>
</dl><dl> 
<dt><b>type</b></dt> 
<dd>string</dd> 
<dt><b>chassis</b></dt> 
<dd>string</dd> 
<dt><b>peer</b></dt> 
<dd>string</dd> 
<dt><b>addresses</b></dt> 
<dd>set of strings</dd> 
<dt><i>Common Columns:</i></dt> 

</dl>
<dl> 
<dt><b>other_config</b></dt> 
<dd>map of string-string pairs</dd> 
<dt><b>external_ids</b></dt> 
<dd>map of string-string pairs</dd>
</dl> <h3>Details:</h3>
<p><i>Naming:</i></p>
<dl> 
<dt><b>name</b>: string (must be unique within table)</dt> 
<dd>A name that uniquely identifies the transit logical switch port.</dd> 
<dt><b>type</b>: string</dt> 
<dd>The type of the port. Set to <b>router</b> for a port connected to a logical router, or leave empty for a VIF port.</dd> 
<dt><b>chassis</b>: string</dt> 
<dd>The chassis this switch port should be bound to. If empty, the port is local to all availability zones.</dd> 
<dt><b>peer</b>: string</dt> 
<dd>The name of the peer logical router port, used when <b>type</b> is <b>router</b>.</dd> 
<dt><b>addresses</b>: set of strings</dt> 
<dd>The addresses associated with this port.</dd>
</dl>

<p><i>Common Columns:</i></p>
<dl> 
<dt><b>other_config</b>: map of string-string pairs</dt> 
 
<dt><b>external_ids</b>: map of string-string pairs</dt> 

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

</dl>

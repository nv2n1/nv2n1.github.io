---
title: "ctdb(7)"
name: "ctdb"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctdb/"
description: "ctdb – Clustered TDB"
---

<p>ctdb – Clustered TDB</p> <h2>DESCRIPTION</h2>
<p>CTDB is a clustered database component in clustered Samba that provides a high-availability load-sharing CIFS server cluster.</p>
<p>The main functions of CTDB are:</p>

<p>•Provide a clustered version of the TDB database with automatic rebuild/recovery of the databases upon node failures.</p>

<p>•Monitor nodes in the cluster and services running on each node.</p>

<p>•Manage a pool of public IP addresses that are used to provide services to clients. Alternatively, CTDB can be used with LVS.</p>
<p>Combined with a cluster filesystem CTDB provides a full high-availablity (HA) environment for services such as clustered Samba, NFS and other services.</p>
<p>In addition to the CTDB manual pages there is much more information available at <b>https://wiki.samba.org/index.php/CTDB_and_Clustered_Samba</b>.</p> <h2>ANATOMY OF A CTDB CLUSTER</h2>
<p>A CTDB cluster is a collection of nodes with 2 or more network interfaces. All nodes provide network (usually file/NAS) services to clients. Data served by file services is stored on shared storage (usually a cluster filesystem) that is accessible by all nodes.</p>
<p>CTDB provides an &quot;all active&quot; cluster, where services are load balanced across all nodes.</p> <h2>CLUSTER LEADER</h2>
<p>CTDB uses a <i>cluster leader and follower</i> model of cluster management. All nodes in a cluster elect one node to be the leader. The leader node coordinates privileged operations such as database recovery and IP address failover.</p>
<p>CTDB previously referred to the leader as the <i>recovery master</i> or <i>recmaster</i>. References to these terms may still be found in documentation and code.</p> <h2>CLUSTER LOCK</h2>
<p>CTDB uses a cluster lock to assert its privileged role in the cluster. This node takes the cluster lock when it becomes leader and holds the lock until it is no longer leader. The <i>cluster lock</i> helps CTDB to avoid a <i>split brain</i>, where a cluster becomes partitioned and each partition attempts to operate independently. Issues that can result from a split brain include file data corruption, because file locking metadata may not be tracked correctly.</p>
<p>CTDB previously referred to the cluster lock as the <i>recovery lock</i>. The abbreviation <i>reclock</i> is still used - just &quot;clock&quot; would be confusing.</p>
<p><i>CTDB is unable configure a default cluster lock</i>, because this would depend on factors such as cluster filesystem mountpoints. However, <i>running CTDB without a cluster lock is not recommended</i> as there will be no split brain protection.</p>
<p>When a cluster lock is configured it is used as the election mechanism. Nodes race to take the cluster lock and the winner is the cluster leader. This avoids problems when a node wins an election but is unable to take the lock - this can occur if a cluster becomes partitioned (for example, due to a communication failure) and a different leader is elected by the nodes in each partition, or if the cluster filesystem has a high failover latency.</p>
<p>By default, the cluster lock is implemented using a file (specified by <i>cluster lock</i> in the [cluster] section of <b>ctdb.conf</b>(5)) residing in shared storage (usually) on a cluster filesystem. To support a cluster lock the cluster filesystem must support lock coherence. See <b><a href="/docs/linux/man/1-ping_pong/">ping_pong</a></b>(1) for more details.</p>
<p>The cluster lock can also be implemented using an arbitrary cluster mutex helper (or call-out). This is indicated by using an exclamation point ('!') as the first character of the <i>cluster lock</i> parameter. For example, a value of <b>!/usr/bin/myhelper cluster</b> would run the given helper with the specified arguments. The helper will continue to run as long as it holds its mutex. See ctdb/doc/cluster_mutex_helper.txt in the source tree, and related code, for clues about writing helpers.</p>
<p>When a file is specified for the <i>cluster lock</i> parameter (i.e. no leading '!') the file lock is implemented by a default helper (<b>/usr/libexec/ctdb/ctdb_mutex_fcntl_helper</b>). This helper has arguments as follows:</p>

 <pre><b>ctdb_mutex_fcntl_helper</b> <i>FILE</i> [<i>RECHECK-INTERVAL</i>]
      </pre> 
<p><b>ctdb_mutex_fcntl_helper</b> will take a lock on FILE and then check every RECHECK-INTERVAL seconds to ensure that FILE still exists and that its inode number is unchanged from when the lock was taken. The default value for RECHECK-INTERVAL is 5.</p>
<p>CTDB does sanity checks to ensure that the cluster lock is held as expected.</p> <h2>PRIVATE VS PUBLIC ADDRESSES</h2>
<p>Each node in a CTDB cluster has multiple IP addresses assigned to it:</p>

<p>•A single private IP address that is used for communication between nodes.</p>

<p>•One or more public IP addresses that are used to provide NAS or other services.</p>
 <h3>Private address</h3>
<p>Each node is configured with a unique, permanently assigned private address. This address is configured by the operating system. This address uniquely identifies a physical node in the cluster and is the address that CTDB daemons will use to communicate with the CTDB daemons on other nodes.</p>
<p>Private addresses are listed in the file /etc/ctdb/nodes). This file contains the list of private addresses for all nodes in the cluster, one per line. This file must be the same on all nodes in the cluster.</p>
<p>Some users like to put this configuration file in their cluster filesystem. A symbolic link or the <i>nodes list</i> parameter can be used.</p>
<p>Private addresses should not be used by clients to connect to services provided by the cluster.</p>
<p>It is strongly recommended that the private addresses are configured on a private network that is separate from client networks. This is because <i>the CTDB protocol is both unauthenticated and unencrypted</i>. If clients share the private network then steps need to be taken to stop injection of packets to relevant ports on the private addresses. It is also likely that CTDB protocol traffic between nodes could leak sensitive information if it can be intercepted or manipulated.</p>
<p>In summary, the private network should not be accessible by untrusted sources. We can't say &quot;must not&quot; because this can't be enforced by CTDB, so we can only make a strong recommendation. However, for this reason, future bugs in the CTDB protocol used over the private network will be fixed as regular bugs without following the Samba security process. The same is true of local CTDB protocols used for Unix domain socket and other communication.</p>
<p>Example /etc/ctdb/nodes for a four node cluster:</p>
 <pre>192.168.1.1
192.168.1.2
192.168.1.3
192.168.1.4
      </pre> <h3>Public addresses</h3>
<p>Public addresses are used to provide services to clients. Public addresses are not configured at the operating system level and are not permanently associated with a particular node. Instead, they are managed by CTDB and are assigned to interfaces on physical nodes at runtime.</p>
<p>The CTDB cluster will assign/reassign these public addresses across the available healthy nodes in the cluster. When one node fails, its public addresses will be taken over by one or more other nodes in the cluster. This ensures that services provided by all public addresses are always available to clients, as long as there are nodes available capable of hosting this address.</p>
<p>The public address configuration is stored in /etc/ctdb/public_addresses on each node. This file contains a list of the public addresses that the node is capable of hosting, one per line. Each entry also contains the netmask and the interface to which the address should be assigned. If this file is missing then no public addresses are configured.</p>
<p>Some users who have the same public addresses on all nodes like to put this configuration file in their cluster filesystem. A symbolic link should be used in this case.</p>
<p>Example /etc/ctdb/public_addresses for a node that can host 4 public addresses, on 2 different interfaces:</p>
 <pre>10.1.1.1/24 eth1
10.1.1.2/24 eth1
10.1.2.1/24 eth2
10.1.2.2/24 eth2
      </pre> <p>In many cases the public addresses file will be the same on all nodes. However, it is possible to use different public address configurations on different nodes.</p>
<p>Example: 4 nodes partitioned into two subgroups:</p>
 <pre>Node 0:/etc/ctdb/public_addresses
	10.1.1.1/24 eth1
	10.1.1.2/24 eth1
Node 1:/etc/ctdb/public_addresses
	10.1.1.1/24 eth1
	10.1.1.2/24 eth1
Node 2:/etc/ctdb/public_addresses
	10.1.2.1/24 eth2
	10.1.2.2/24 eth2
Node 3:/etc/ctdb/public_addresses
	10.1.2.1/24 eth2
	10.1.2.2/24 eth2
      </pre> <p>In this example nodes 0 and 1 host two public addresses on the 10.1.1.x network while nodes 2 and 3 host two public addresses for the 10.1.2.x network.</p>
<p>Public address 10.1.1.1 can be hosted by either of nodes 0 or 1 and will be available to clients as long as at least one of these two nodes are available.</p>
<p>If both nodes 0 and 1 become unavailable then public address 10.1.1.1 also becomes unavailable. 10.1.1.1 can not be failed over to nodes 2 or 3 since these nodes do not have this public address configured.</p>
<p>The <b>ctdb ip</b> command can be used to view the current assignment of public addresses to physical nodes.</p> <h2>NODE STATUS</h2>
<p>The current status of each node in the cluster can be viewed by the <b>ctdb status</b> command.</p>
<p>A node can be in one of the following states:</p>
<p>OK</p>
<p>This node is healthy and fully functional. It hosts public addresses to provide services.</p>
<p>DISCONNECTED</p>
<p>This node is not reachable by other nodes via the private network. It is not currently participating in the cluster. It <i>does not</i> host public addresses to provide services. It might be shut down.</p>
<p>DISABLED</p>
<p>This node has been administratively disabled. This node is partially functional and participates in the cluster. However, it <i>does not</i> host public addresses to provide services.</p>
<p>UNHEALTHY</p>
<p>A service provided by this node has failed a health check and should be investigated. This node is partially functional and participates in the cluster. However, it <i>does not</i> host public addresses to provide services. Unhealthy nodes should be investigated and may require an administrative action to rectify.</p>
<p>BANNED</p>
<p>CTDB is not behaving as designed on this node. For example, it may have failed too many recovery attempts. Such nodes are banned from participating in the cluster for a configurable time period before they attempt to rejoin the cluster. A banned node <i>does not</i> host public addresses to provide services. All banned nodes should be investigated and may require an administrative action to rectify.</p>
<p>STOPPED</p>
<p>This node has been administratively exclude from the cluster. A stopped node does no participate in the cluster and <i>does not</i> host public addresses to provide services. This state can be used while performing maintenance on a node.</p>
<p>PARTIALLYONLINE</p>
<p>A node that is partially online participates in a cluster like a healthy (OK) node. Some interfaces to serve public addresses are down, but at least one interface is up. See also <b>ctdb ifaces</b>.</p> <h2>CAPABILITIES</h2>
<p>Cluster nodes can have several different capabilities enabled. These are listed below.</p>
<p>LEADER</p>
<p>Indicates that a node can become the CTDB cluster leader. The current leader is decided via an election held by all active nodes with this capability.</p><p>Default is YES.</p> <p>LMASTER</p>
<p>Indicates that a node can be the location master (LMASTER) for database records. The LMASTER always knows which node has the latest copy of a record in a volatile database.</p><p>Default is YES.</p> <p>The LEADER and LMASTER capabilities can be disabled when CTDB is used to create a cluster spanning across WAN links. In this case CTDB acts as a WAN accelerator.</p> <h2>LVS</h2>
<p>LVS is a mode where CTDB presents one single IP address for the entire cluster. This is an alternative to using public IP addresses and round-robin DNS to loadbalance clients across the cluster.</p>
<p>This is similar to using a layer-4 loadbalancing switch but with some restrictions.</p>
<p>One extra LVS public address is assigned on the public network to each LVS group. Each LVS group is a set of nodes in the cluster that presents the same LVS address public address to the outside world. Normally there would only be one LVS group spanning an entire cluster, but in situations where one CTDB cluster spans multiple physical sites it might be useful to have one LVS group for each site. There can be multiple LVS groups in a cluster but each node can only be member of one LVS group.</p>
<p>Client access to the cluster is load-balanced across the HEALTHY nodes in an LVS group. If no HEALTHY nodes exists then all nodes in the group are used, regardless of health status. CTDB will, however never load-balance LVS traffic to nodes that are BANNED, STOPPED, DISABLED or DISCONNECTED. The <b>ctdb lvs</b> command is used to show which nodes are currently load-balanced across.</p>
<p>In each LVS group, one of the nodes is selected by CTDB to be the LVS leader. This node receives all traffic from clients coming in to the LVS public address and multiplexes it across the internal network to one of the nodes that LVS is using. When responding to the client, that node will send the data back directly to the client, bypassing the LVS leader node. The command <b>ctdb lvs leader</b> will show which node is the current LVS leader.</p>
<p>The path used for a client I/O is:</p>

<p>1.Client sends request packet to LVS leader.</p>

<p>2.LVS leader passes the request on to one node across the internal network.</p>

<p>3.Selected node processes the request.</p>

<p>4.Node responds back to client.</p>
<p>This means that all incoming traffic to the cluster will pass through one physical node, which limits scalability. You can send more data to the LVS address that one physical node can multiplex. This means that you should not use LVS if your I/O pattern is write-intensive since you will be limited in the available network bandwidth that node can handle. LVS does work very well for read-intensive workloads where only smallish READ requests are going through the LVS leader bottleneck and the majority of the traffic volume (the data in the read replies) goes straight from the processing node back to the clients. For read-intensive i/o patterns you can achieve very high throughput rates in this mode.</p>
<p>Note: you can use LVS and public addresses at the same time.</p>
<p>If you use LVS, you must have a permanent address configured for the public interface on each node. This address must be routable and the cluster nodes must be configured so that all traffic back to client hosts are routed through this interface. This is also required in order to allow samba/winbind on the node to talk to the domain controller. This LVS IP address can not be used to initiate outgoing traffic.</p>
<p>Make sure that the domain controller and the clients are reachable from a node <i>before</i> you enable LVS. Also ensure that outgoing traffic to these hosts is routed out through the configured public interface.</p> <h3>Configuration</h3>
<p>To activate LVS on a CTDB node you must specify the <i>CTDB_LVS_PUBLIC_IFACE</i>, <i>CTDB_LVS_PUBLIC_IP</i> and <i>CTDB_LVS_NODES</i> configuration variables. <i>CTDB_LVS_NODES</i> specifies a file containing the private address of all nodes in the current node's LVS group.</p>
<p>Example:</p>
 <pre>CTDB_LVS_PUBLIC_IFACE=eth1
CTDB_LVS_PUBLIC_IP=10.1.1.237
CTDB_LVS_NODES=/etc/ctdb/lvs_nodes
	</pre> <p>Example /etc/ctdb/lvs_nodes:</p>
 <pre>192.168.1.2
192.168.1.3
192.168.1.4
      </pre> <p>Normally any node in an LVS group can act as the LVS leader. Nodes that are highly loaded due to other demands maybe flagged with the &quot;follower-only&quot; option in the <i>CTDB_LVS_NODES</i> file to limit the LVS functionality of those nodes.</p>
<p>LVS nodes file that excludes 192.168.1.4 from being the LVS leader node:</p>
 <pre>192.168.1.2
192.168.1.3
192.168.1.4 follower-only
      </pre> <h2>TRACKING AND RESETTING TCP CONNECTIONS</h2>
<p>CTDB tracks TCP connections from clients to public IP addresses, on known ports. When an IP address moves from one node to another, all existing TCP connections to that IP address are reset. The node taking over this IP address will also send gratuitous ARPs (for IPv4, or neighbour advertisement, for IPv6). This allows clients to reconnect quickly, rather than waiting for TCP timeouts, which can be very long.</p>
<p>It is important that established TCP connections do not survive a release and take of a public IP address on the same node. Such connections can get out of sync with sequence and ACK numbers, potentially causing a disruptive ACK storm.</p> <h2>NAT GATEWAY</h2>
<p>NAT gateway (NATGW) is an optional feature that is used to configure fallback routing for nodes. This allows cluster nodes to connect to external services (e.g. DNS, AD, NIS and LDAP) when they do not host any public addresses (e.g. when they are unhealthy).</p>
<p>This also applies to node startup because CTDB marks nodes as UNHEALTHY until they have passed a &quot;monitor&quot; event. In this context, NAT gateway helps to avoid a &quot;chicken and egg&quot; situation where a node needs to access an external service to become healthy.</p>
<p>Another way of solving this type of problem is to assign an extra static IP address to a public interface on every node. This is simpler but it uses an extra IP address per node, while NAT gateway generally uses only one extra IP address.</p> <h3>Operation</h3>
<p>One extra NATGW public address is assigned on the public network to each NATGW group. Each NATGW group is a set of nodes in the cluster that shares the same NATGW address to talk to the outside world. Normally there would only be one NATGW group spanning an entire cluster, but in situations where one CTDB cluster spans multiple physical sites it might be useful to have one NATGW group for each site.</p>
<p>There can be multiple NATGW groups in a cluster but each node can only be member of one NATGW group.</p>
<p>In each NATGW group, one of the nodes is selected by CTDB to be the NATGW leader and the other nodes are consider to be NATGW followers. NATGW followers establish a fallback default route to the NATGW leader via the private network. When a NATGW follower hosts no public IP addresses then it will use this route for outbound connections. The NATGW leader hosts the NATGW public IP address and routes outgoing connections from follower nodes via this IP address. It also establishes a fallback default route.</p> <h3>Configuration</h3>
<p>NATGW is usually configured similar to the following example configuration:</p>
 <pre>CTDB_NATGW_NODES=/etc/ctdb/natgw_nodes
CTDB_NATGW_PRIVATE_NETWORK=192.168.1.0/24
CTDB_NATGW_PUBLIC_IP=10.0.0.227/24
CTDB_NATGW_PUBLIC_IFACE=eth0
CTDB_NATGW_DEFAULT_GATEWAY=10.0.0.1
      </pre> <p>Normally any node in a NATGW group can act as the NATGW leader. Some configurations may have special nodes that lack connectivity to a public network. In such cases, those nodes can be flagged with the &quot;follower-only&quot; option in the <i>CTDB_NATGW_NODES</i> file to limit the NATGW functionality of those nodes.</p>
<p>See the NAT GATEWAY section in <b>ctdb-script.options</b>(5) for more details of NATGW configuration.</p> <h3>Implementation details</h3>
<p>When the NATGW functionality is used, one of the nodes is selected to act as a NAT gateway for all the other nodes in the group when they need to communicate with the external services. The NATGW leader is selected to be a node that is most likely to have usable networks.</p>
<p>The NATGW leader hosts the NATGW public IP address <i>CTDB_NATGW_PUBLIC_IP</i> on the configured public interfaces <i>CTDB_NATGW_PUBLIC_IFACE</i> and acts as a router, masquerading outgoing connections from follower nodes via this IP address. If <i>CTDB_NATGW_DEFAULT_GATEWAY</i> is set then it also establishes a fallback default route to the configured this gateway with a metric of 10. A metric 10 route is used so it can co-exist with other default routes that may be available.</p>
<p>A NATGW follower establishes its fallback default route to the NATGW leader via the private network <i>CTDB_NATGW_PRIVATE_NETWORK</i>with a metric of 10. This route is used for outbound connections when no other default route is available because the node hosts no public addresses. A metric 10 routes is used so that it can co-exist with other default routes that may be available when the node is hosting public addresses.</p>
<p><i>CTDB_NATGW_STATIC_ROUTES</i> can be used to have NATGW create more specific routes instead of just default routes.</p>
<p>This is implemented in the 11.natgw eventscript. Please see the eventscript file and the NAT GATEWAY section in <b>ctdb-script.options</b>(5) for more details.</p> <h2>POLICY ROUTING</h2>
<p>Policy routing is an optional CTDB feature to support complex network topologies. Public addresses may be spread across several different networks (or VLANs) and it may not be possible to route packets from these public addresses via the system's default route. Therefore, CTDB has support for policy routing via the 13.per_ip_routing eventscript. This allows routing to be specified for packets sourced from each public address. The routes are added and removed as CTDB moves public addresses between nodes.</p> <h3>Configuration variables</h3>
<p>There are 4 configuration variables related to policy routing: <i>CTDB_PER_IP_ROUTING_CONF</i>, <i>CTDB_PER_IP_ROUTING_RULE_PREF</i>, <i>CTDB_PER_IP_ROUTING_TABLE_ID_LOW</i>, <i>CTDB_PER_IP_ROUTING_TABLE_ID_HIGH</i>. See the POLICY ROUTING section in <b>ctdb-script.options</b>(5) for more details.</p> <h3>Configuration</h3>
<p>The format of each line of <i>CTDB_PER_IP_ROUTING_CONF</i> is:</p>
 <pre>&lt;public_address&gt; &lt;network&gt; [ &lt;gateway&gt; ]
      </pre> <p>Leading whitespace is ignored and arbitrary whitespace may be used as a separator. Lines that have a &quot;public address&quot; item that doesn't match an actual public address are ignored. This means that comment lines can be added using a leading character such as '#', since this will never match an IP address.</p>
<p>A line without a gateway indicates a link local route.</p>
<p>For example, consider the configuration line:</p>
 <pre>  192.168.1.99	192.168.1.0/24
      </pre> <p>If the corresponding public_addresses line is:</p>
 <pre>  192.168.1.99/24     eth2,eth3
      </pre> <p><i>CTDB_PER_IP_ROUTING_RULE_PREF</i> is 100, and CTDB adds the address to eth2 then the following routing information is added:</p>
 <pre>  ip rule add from 192.168.1.99 pref 100 table ctdb.192.168.1.99
  ip route add 192.168.1.0/24 dev eth2 table ctdb.192.168.1.99
      </pre> <p>This causes traffic from 192.168.1.99 to 192.168.1.0/24 go via eth2.</p>
<p>The <b>ip rule</b> command will show (something like - depending on other public addresses and other routes on the system):</p>
 <pre>  0:		from all lookup local 
  100:		from 192.168.1.99 lookup ctdb.192.168.1.99
  32766:	from all lookup main 
  32767:	from all lookup default 
      </pre> <p><b>ip route show table ctdb.192.168.1.99</b> will show:</p>
 <pre>  192.168.1.0/24 dev eth2 scope link
      </pre> <p>The usual use for a line containing a gateway is to add a default route corresponding to a particular source address. Consider this line of configuration:</p>
 <pre>  192.168.1.99	0.0.0.0/0	192.168.1.1
      </pre> <p>In the situation described above this will cause an extra routing command to be executed:</p>
 <pre>  ip route add 0.0.0.0/0 via 192.168.1.1 dev eth2 table ctdb.192.168.1.99
      </pre> <p>With both configuration lines, <b>ip route show table ctdb.192.168.1.99</b> will show:</p>
 <pre>  192.168.1.0/24 dev eth2 scope link 
  default via 192.168.1.1 dev eth2 
      </pre> <h3>Sample configuration</h3>
<p>Here is a more complete example configuration.</p>
 <pre>/etc/ctdb/public_addresses:
  192.168.1.98	eth2,eth3
  192.168.1.99	eth2,eth3
/etc/ctdb/policy_routing:
  192.168.1.98 192.168.1.0/24
  192.168.1.98 192.168.200.0/24	192.168.1.254
  192.168.1.98 0.0.0.0/0 	192.168.1.1
  192.168.1.99 192.168.1.0/24
  192.168.1.99 192.168.200.0/24	192.168.1.254
  192.168.1.99 0.0.0.0/0 	192.168.1.1
      </pre> <p>The routes local packets as expected, the default route is as previously discussed, but packets to 192.168.200.0/24 are routed via the alternate gateway 192.168.1.254.</p> <h2>NOTIFICATIONS</h2>
<p>When certain state changes occur in CTDB, it can be configured to perform arbitrary actions via notifications. For example, sending SNMP traps or emails when a node becomes unhealthy or similar.</p>
<p>The notification mechanism runs all executable files ending in &quot;.script&quot; in /etc/ctdb/events/notification/, ignoring any failures and continuing to run all files.</p>
<p>CTDB currently generates notifications after CTDB changes to these states:</p>
<p>init</p>
<p>setup</p>
<p>startup</p>
<p>healthy</p>
<p>unhealthy</p> <h2>LOG LEVELS</h2>
<p>Valid log levels, in increasing order of verbosity, are:</p>
<p>ERROR</p>
<p>WARNING</p>
<p>NOTICE</p>
<p>INFO</p>
<p>DEBUG</p> <h2>REMOTE CLUSTER NODES</h2>
<p>It is possible to have a CTDB cluster that spans across a WAN link. For example where you have a CTDB cluster in your datacentre but you also want to have one additional CTDB node located at a remote branch site. This is similar to how a WAN accelerator works but with the difference that while a WAN-accelerator often acts as a Proxy or a MitM, in the ctdb remote cluster node configuration the Samba instance at the remote site IS the genuine server, not a proxy and not a MitM, and thus provides 100% correct CIFS semantics to clients.</p>
<p>See the cluster as one single multihomed samba server where one of the NICs (the remote node) is very far away.</p>
<p>NOTE: This does require that the cluster filesystem you use can cope with WAN-link latencies. Not all cluster filesystems can handle WAN-link latencies! Whether this will provide very good WAN-accelerator performance or it will perform very poorly depends entirely on how optimized your cluster filesystem is in handling high latency for data and metadata operations.</p>
<p>To activate a node as being a remote cluster node you need to set the following two parameters in /etc/ctdb/ctdb.conf for the remote node:</p>
 <pre>[legacy]
  lmaster capability = false
  leader capability = false
	</pre> <p>Verify with the command &quot;ctdb getcapabilities&quot; that that node no longer has the leader or the lmaster capabilities.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ctdb/">ctdb</a></b>(1), <b><a href="/docs/linux/man/1-ctdbd/">ctdbd</a></b>(1), <b>ctdb_diagnostics</b>(1), <b><a href="/docs/linux/man/1-ltdbtool/">ltdbtool</a></b>(1), <b><a href="/docs/linux/man/1-onnode/">onnode</a></b>(1), <b><a href="/docs/linux/man/1-ping_pong/">ping_pong</a></b>(1), <b>ctdb.conf</b>(5), <b>ctdb-script.options</b>(5), <b>ctdb.sysconfig</b>(5), <b><a href="/docs/linux/man/7-ctdb-statistics/">ctdb-statistics</a></b>(7), <b><a href="/docs/linux/man/7-ctdb-tunables/">ctdb-tunables</a></b>(7), <b>https://wiki.samba.org/index.php/CTDB_and_Clustered_Samba</b>, <b>http://ctdb.samba.org/</b></p> <h2>AUTHOR</h2>
<p>This documentation was written by Ronnie Sahlberg, Amitay Isaacs, Martin Schwenke</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Andrew Tridgell, Ronnie Sahlberg <br/>
</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see <b>http://www.gnu.org/licenses</b>.</p>

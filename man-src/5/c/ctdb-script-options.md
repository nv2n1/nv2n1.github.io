---
title: "ctdb-script.options(5)"
name: "ctdb-script-options"
section: "5"
letter: "c"
url: "/docs/linux/man/5-ctdb-script-options/"
description: "ctdb-script.options – CTDB scripts configuration files"
---

<p>ctdb-script.options – CTDB scripts configuration files</p> <h2>DESCRIPTION</h2> <h3>Location</h3>
<p>Each CTDB script has 2 possible locations for its configuration options:</p>
<p>/etc/ctdb/script.options</p>
<p>This is a catch-all global file for general purpose scripts and for options that are used in multiple event scripts.</p>
<p><i>SCRIPT</i>.options</p>
<p>That is, options for <i>SCRIPT</i> are placed in a file alongside the script, with a &quot;.script&quot; suffix added. This style is usually recommended for event scripts.</p><p>Options in this script-specific file override those in the global file.</p> <h3>Contents</h3>
<p>These files should include simple shell-style variable assignments and shell-style comments.</p> <h3>Monitoring Thresholds</h3>
<p>Event scripts can monitor resources or services. When a problem is detected, it may be better to warn about a problem rather than to immediately fail monitoring and mark a node as unhealthy. CTDB provides support for event scripts to do threshold-based monitoring.</p>
<p>A threshold setting looks like <i>WARNING_THRESHOLD</i><i>[:ERROR_THRESHOLD]</i>. If the number of problems is ≥ WARNING_THRESHOLD then the script will log a warning and continue. If the number problems is ≥ ERROR_THRESHOLD then the script will log an error and exit with failure, causing monitoring to fail. Note that ERROR_THRESHOLD is optional, and follows the optional colon (:) separator.</p> <h2>NETWORK CONFIGURATION</h2> <h3>10.interface</h3>
<p>This event script handles public IP address release and takeover, as well as monitoring interfaces used by public IP addresses.</p>
<p>CTDB_KILLTCP_USE_SS_KILL=yes|try|no</p>
<p>Whether to use <b>ss -K/--kill</b> to reset incoming TCP connections to public IP addresses during <b>releaseip</b>.</p><p>CTDB's standard method of resetting incoming TCP connections during <b>releaseip</b> is via its custom <b>ctdb_killtcp</b> command. This uses network trickery to reset each connection: send a &quot;tickle ACK&quot;, capture the reply to extract the TCP sequence number, send a reset (containing the correct sequence number).</p>
<p><b>ss -K</b> has been supported in <b>ss</b> since iproute 4.5 in March 2016 and in the Linux kernel since 4.4 in December 2015. However, the required kernel configuration item CONFIG_INET_DIAG_DESTROY is disabled by default. Although enabled in Debian kernels since ~2017 and in Ubuntu since at least 18.04, this has only recently been enabled in distributions such as RHEL. There seems to be no way, including running <b>ss -K</b>, to determine if this is supported, so use of this feature needs to be configurable. When available, it should be the fastest, most reliable way of killing connections.</p>
<p>Supported values are:</p>
<p>yes</p>
<p>Use <b>ss -K</b> and make no other attempt to kill any remaining connections. This is sane on modern Linux distributions that are guaranteed to have CONFIG_INET_DIAG_DESTROY enabled.</p>
<p>try</p>
<p>Attempt to use <b>ss -K</b> and fall back to <b>ctdb_killtcp</b> for any remaining connections. This may be a good value when <b>ss</b> supports the <b>-K</b> option but it is uncertain whether CONFIG_INET_DIAG_DESTROY is enabled.</p>
<p>no</p>
<p>Never attempt to use <b>ss -K</b>. Rely only on <b>ctdb_killtcp</b>.</p>
<p>Default is &quot;no&quot;.</p> <p>CTDB_PARTIALLY_ONLINE_INTERFACES=yes|no</p>
<p>Whether one or more offline interfaces should cause a monitor event to fail if there are other interfaces that are up. If this is &quot;yes&quot; and a node has some interfaces that are down then <b>ctdb status</b> will display the node as &quot;PARTIALLYONLINE&quot;.</p><p>Note that CTDB_PARTIALLY_ONLINE_INTERFACES=yes is not generally compatible with NAT gateway or LVS. NAT gateway relies on the interface configured by CTDB_NATGW_PUBLIC_IFACE to be up and LVS replies on CTDB_LVS_PUBLIC_IFACE to be up. CTDB does not check if these options are set in an incompatible way so care is needed to understand the interaction.</p>
<p>Default is &quot;no&quot;.</p> <h3>11.natgw</h3>
<p>Provides CTDB's NAT gateway functionality.</p>
<p>NAT gateway is used to configure fallback routing for nodes when they do not host any public IP addresses. For example, it allows unhealthy nodes to reliably communicate with external infrastructure. One node in a NAT gateway group will be designated as the NAT gateway leader node and other (follower) nodes will be configured with fallback routes via the NAT gateway leader node. For more information, see the NAT GATEWAY section in <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7).</p>
<p>CTDB_NATGW_DEFAULT_GATEWAY=<i>IPADDR</i></p>
<p>IPADDR is an alternate network gateway to use on the NAT gateway leader node. If set, a fallback default route is added via this network gateway.</p><p>No default. Setting this variable is optional - if not set that no route is created on the NAT gateway leader node.</p> <p>CTDB_NATGW_NODES=<i>FILENAME</i></p>
<p>FILENAME contains the list of nodes that belong to the same NAT gateway group.</p><p>File format:</p>
 <pre><i>IPADDR</i> [follower-only]
	      </pre> <p>IPADDR is the private IP address of each node in the NAT gateway group.</p>
<p>If &quot;follower-only&quot; is specified then the corresponding node can not be the NAT gateway leader node. In this case <i>CTDB_NATGW_PUBLIC_IFACE</i> and <i>CTDB_NATGW_PUBLIC_IP</i> are optional and unused.</p>
<p>No default, usually /etc/ctdb/natgw_nodes when enabled.</p> <p>CTDB_NATGW_PRIVATE_NETWORK=<i>IPADDR/MASK</i></p>
<p>IPADDR/MASK is the private sub-network that is internally routed via the NAT gateway leader node. This is usually the private network that is used for node addresses.</p><p>No default.</p> <p>CTDB_NATGW_PUBLIC_IFACE=<i>IFACE</i></p>
<p>IFACE is the network interface on which the CTDB_NATGW_PUBLIC_IP will be configured.</p><p>No default.</p> <p>CTDB_NATGW_PUBLIC_IP=<i>IPADDR/MASK</i></p>
<p>IPADDR/MASK indicates the IP address that is used for outgoing traffic (originating from CTDB_NATGW_PRIVATE_NETWORK) on the NAT gateway leader node. This <i>must not</i> be a configured public IP address.</p><p>No default.</p> <p>CTDB_NATGW_STATIC_ROUTES=<i>IPADDR/MASK[@GATEWAY]</i> ...</p>
<p>Each IPADDR/MASK identifies a network or host to which NATGW should create a fallback route, instead of creating a single default route. This can be used when there is already a default route, via an interface that can not reach required infrastructure, that overrides the NAT gateway default route.</p><p>If GATEWAY is specified then the corresponding route on the NATGW leader node will be via GATEWAY. Such routes are created even if <i>CTDB_NATGW_DEFAULT_GATEWAY</i> is not specified. If GATEWAY is not specified for some networks then routes are only created on the NATGW leader node for those networks if <i>CTDB_NATGW_DEFAULT_GATEWAY</i> is specified.</p>
<p>This should be used with care to avoid causing traffic to unnecessarily double-hop through the NAT gateway leader, even when a node is hosting public IP addresses. Each specified network or host should probably have a corresponding automatically created link route or static route to avoid this.</p>
<p>No default.</p> <p><b>Example</b> <br/>
</p>  <pre>CTDB_NATGW_NODES=/etc/ctdb/natgw_nodes
CTDB_NATGW_PRIVATE_NETWORK=192.168.1.0/24
CTDB_NATGW_DEFAULT_GATEWAY=10.0.0.1
CTDB_NATGW_PUBLIC_IP=10.0.0.227/24
CTDB_NATGW_PUBLIC_IFACE=eth0
	</pre> <p>A variation that ensures that infrastructure (ADS, DNS, ...) directly attached to the public network (10.0.0.0/24) is always reachable would look like this:</p>
 <pre>CTDB_NATGW_NODES=/etc/ctdb/natgw_nodes
CTDB_NATGW_PRIVATE_NETWORK=192.168.1.0/24
CTDB_NATGW_PUBLIC_IP=10.0.0.227/24
CTDB_NATGW_PUBLIC_IFACE=eth0
CTDB_NATGW_STATIC_ROUTES=10.0.0.0/24
	</pre> <p>Note that <i>CTDB_NATGW_DEFAULT_GATEWAY</i> is not specified.</p> <h3>13.per_ip_routing</h3>
<p>Provides CTDB's policy routing functionality.</p>
<p>A node running CTDB may be a component of a complex network topology. In particular, public addresses may be spread across several different networks (or VLANs) and it may not be possible to route packets from these public addresses via the system's default route. Therefore, CTDB has support for policy routing via the 13.per_ip_routing eventscript. This allows routing to be specified for packets sourced from each public address. The routes are added and removed as CTDB moves public addresses between nodes.</p>
<p>For more information, see the POLICY ROUTING section in <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7).</p>
<p>CTDB_PER_IP_ROUTING_CONF=<i>FILENAME</i></p>
<p>FILENAME contains elements for constructing the desired routes for each source address.</p><p>The special FILENAME value <b>__auto_link_local__</b> indicates that no configuration file is provided and that CTDB should generate reasonable link-local routes for each public IP address.</p>
<p>File format:</p>
 <pre>		<i>IPADDR</i> <i>DEST-IPADDR/MASK</i> [<i>GATEWAY-IPADDR</i>]
	      </pre> <p>No default, usually /etc/ctdb/policy_routing when enabled.</p> <p>CTDB_PER_IP_ROUTING_RULE_PREF=<i>NUM</i></p>
<p>NUM sets the priority (or preference) for the routing rules that are added by CTDB.</p><p>This should be (strictly) greater than 0 and (strictly) less than 32766. A priority of 100 is recommended, unless this conflicts with a priority already in use on the system. See <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), for more details.</p> <p>CTDB_PER_IP_ROUTING_TABLE_ID_LOW=<i>LOW-NUM</i>, CTDB_PER_IP_ROUTING_TABLE_ID_HIGH=<i>HIGH-NUM</i></p>
<p>CTDB determines a unique routing table number to use for the routing related to each public address. LOW-NUM and HIGH-NUM indicate the minimum and maximum routing table numbers that are used.</p><p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8) uses some reserved routing table numbers below 255. Therefore, CTDB_PER_IP_ROUTING_TABLE_ID_LOW should be (strictly) greater than 255.</p>
<p>CTDB uses the standard file /etc/iproute2/rt_tables to maintain a mapping between the routing table numbers and labels. The label for a public address <i>ADDR</i> will look like ctdb.<i>addr</i>. This means that the associated rules and routes are easy to read (and manipulate).</p>
<p>No default, usually 1000 and 9000.</p> <p><b>Example</b> <br/>
</p>  <pre>CTDB_PER_IP_ROUTING_CONF=/etc/ctdb/policy_routing
CTDB_PER_IP_ROUTING_RULE_PREF=100
CTDB_PER_IP_ROUTING_TABLE_ID_LOW=1000
CTDB_PER_IP_ROUTING_TABLE_ID_HIGH=9000
	</pre> <h3>91.lvs</h3>
<p>Provides CTDB's LVS functionality.</p>
<p>For a general description see the LVS section in <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7).</p>
<p>CTDB_LVS_NODES=<i>FILENAME</i></p>
<p>FILENAME contains the list of nodes that belong to the same LVS group.</p><p>File format:</p>
 <pre><i>IPADDR</i> [follower-only]
	      </pre> <p>IPADDR is the private IP address of each node in the LVS group.</p>
<p>If &quot;follower-only&quot; is specified then the corresponding node can not be the LVS leader node. In this case <i>CTDB_LVS_PUBLIC_IFACE</i> and <i>CTDB_LVS_PUBLIC_IP</i> are optional and unused.</p>
<p>No default, usually /etc/ctdb/lvs_nodes when enabled.</p> <p>CTDB_LVS_PUBLIC_IFACE=<i>INTERFACE</i></p>
<p>INTERFACE is the network interface that clients will use to connection to <i>CTDB_LVS_PUBLIC_IP</i>. This is optional for follower-only nodes. No default.</p>
<p>CTDB_LVS_PUBLIC_IP=<i>IPADDR</i></p>
<p>CTDB_LVS_PUBLIC_IP is the LVS public address. No default.</p> <h2>SERVICE CONFIGURATION</h2>
<p>CTDB can be configured to manage and/or monitor various NAS (and other) services via its eventscripts.</p>
<p>In the simplest case CTDB will manage a service. This means the service will be started and stopped along with CTDB, CTDB will monitor the service and CTDB will do any required reconfiguration of the service when public IP addresses are failed over.</p> <h3>20.multipathd</h3>
<p>Provides CTDB's Linux multipathd service management.</p>
<p>It can monitor multipath devices to ensure that active paths are available.</p>
<p>CTDB_MONITOR_MPDEVICES=<i>MP-DEVICE-LIST</i></p>
<p>MP-DEVICE-LIST is a list of multipath devices for CTDB to monitor?</p><p>No default.</p> <h3>31.clamd</h3>
<p>This event script provide CTDB's ClamAV anti-virus service management.</p>
<p>This eventscript is not enabled by default. Use <b>ctdb enablescript</b> to enable it.</p>
<p>CTDB_CLAMD_SOCKET=<i>FILENAME</i></p>
<p>FILENAME is the socket to monitor ClamAV.</p><p>No default.</p> <h3>40.vsftpd</h3>
<p>Provides CTDB's vsftpd service management.</p>
<p>CTDB_VSFTPD_MONITOR_THRESHOLDS=<i>THRESHOLDS</i></p>
<p>THRESHOLDS indicates how many consecutive monitoring attempts need to report that vsftpd is not listening on TCP port 21 before a warning is logged and before monitoring fails. See the Monitoring Thresholds for a description of how monitoring thresholds work.</p><p>Default is 1:2.</p> <h3>48.netbios</h3>
<p>Provides CTDB's NetBIOS service management.</p>
<p>CTDB_SERVICE_NMB=<i>SERVICE</i></p>
<p>Distribution specific SERVICE for managing nmbd.</p><p>Default is distribution-dependant.</p> <h3>49.winbind</h3>
<p>Provides CTDB's Samba winbind service management.</p>
<p>CTDB_SERVICE_WINBIND=<i>SERVICE</i></p>
<p>Distribution specific SERVICE for managing winbindd.</p><p>Default is &quot;winbind&quot;.</p> <p>CTDB_SAMBA_INTERFACES_FILE=<i>FILENAME</i></p>
<p>Generates FILENAME, containing an smb.conf snippet with an interfaces setting that includes interfaces for configured CTDB public IP addresses. This file then needs to be explicitly included in smb.conf.</p><p>For example, if public IP addresses are defined on interfaces eth0 and eth1, and this is set to /etc/samba/interfaces.conf, then that file will contain the following before smbd is started:</p>
 <pre>     bind interfaces only = yes
     interfaces = lo eth0 eth1
	    </pre> <p>This can be useful for limiting the interfaces used by SMB multichannel.</p>
<p>Default is to not generate a file.</p> <p>CTDB_SAMBA_INTERFACES_EXTRA=<i>INTERFACE-LIST</i></p>
<p>A space separated list to provide additional interfaces to bind.</p><p>Default is empty - no extra interfaces are added.</p> <h3>50.samba</h3>
<p>Provides the core of CTDB's Samba file service management.</p>
<p>CTDB_SAMBA_CHECK_PORTS=<i>PORT-LIST</i></p>
<p>When monitoring Samba, check TCP ports in space-separated PORT-LIST.</p><p>Default is to monitor ports that Samba is configured to listen on.</p> <p>CTDB_SAMBA_SKIP_SHARE_CHECK=yes|no</p>
<p>As part of monitoring, should CTDB skip the check for the existence of each directory configured as share in Samba. This may be desirable if there is a large number of shares.</p><p>Default is no.</p> <p>CTDB_SERVICE_SMB=<i>SERVICE</i></p>
<p>Distribution specific SERVICE for managing smbd.</p><p>Default is distribution-dependant.</p> <h3>60.nfs</h3>
<p>This event script provides CTDB's NFS service management.</p>
<p>This includes parameters for the kernel NFS server. Alternative NFS subsystems (such as <b>NFS-Ganesha</b>[1]) can be integrated using <i>CTDB_NFS_CALLOUT</i>.</p>
<p>CTDB_NFS_CALLOUT=<i>COMMAND</i></p>
<p>COMMAND specifies the path to a callout to handle interactions with the configured NFS system, including startup, shutdown, monitoring.</p><p>Default is the included <b>nfs-linux-kernel-callout</b>.</p> <p>CTDB_NFS_CHECKS_DIR=<i>DIRECTORY</i></p>
<p>Specifies the path to a DIRECTORY containing files that describe how to monitor the responsiveness of NFS RPC services. See the README file for this directory for an explanation of the contents of these &quot;check&quot; files.</p><p>CTDB_NFS_CHECKS_DIR can be used to point to different sets of checks for different NFS servers.</p>
<p>One way of using this is to have it point to, say, /etc/ctdb/nfs-checks-enabled.d and populate it with symbolic links to the desired check files. This avoids duplication and is upgrade-safe.</p>
<p>Default is /etc/ctdb/nfs-checks.d, which contains NFS RPC checks suitable for Linux kernel NFS.</p> <p>CTDB_NFS_EXPORTS_FILE=<i>FILE</i></p>
<p>Set FILE as the path of the file containing NFS exports, for use by the NFS callout (see CTDB_NFS_CALLOUT, above). This is used for share checks when CTDB_NFS_SKIP_SHARE_CHECK is not set to &quot;yes&quot;. This is most useful with NFS-Ganesha, since it supports configuration include files and exports may be stored in a separate file.</p><p>Default is /var/lib/nfs/etab for nfs-linux-kernel-callout, /etc/ganesha/ganesha.conf for nfs-ganesha-callout.</p> <p>CTDB_NFS_SHARED_STATE_DIR=<i>DIRECTORY</i></p>
<p>DIRECTORY where clustered NFS shared state will be located. DIRECTORY should be in a cluster filesystem that is shared between the nodes. No default.</p>
<p>CTDB_NFS_SKIP_SHARE_CHECK=yes|no</p>
<p>As part of monitoring, should CTDB skip the check for the existence of each directory exported via NFS. This may be desirable if there is a large number of exports.</p><p>Default is no.</p> <p>CTDB_RPCINFO_LOCALHOST=<i>IPADDR</i>|<i>HOSTNAME</i></p>
<p>IPADDR or HOSTNAME indicates the address that <b>rpcinfo</b> should connect to when doing <b>rpcinfo</b> check on IPv4 RPC service during monitoring. Optimally this would be &quot;localhost&quot;. However, this can add some performance overheads.</p><p>Default is &quot;127.0.0.1&quot;.</p> <p>CTDB_RPCINFO_LOCALHOST6=<i>IPADDR</i>|<i>HOSTNAME</i></p>
<p>IPADDR or HOSTNAME indicates the address that <b>rpcinfo</b> should connect to when doing <b>rpcinfo</b> check on IPv6 RPC service during monitoring. Optimally this would be &quot;localhost6&quot; (or similar). However, this can add some performance overheads.</p><p>Default is &quot;::1&quot;.</p> <p>CTDB_STATD_CALLOUT_SHARED_STORAGE=<i>LOCATION</i></p>
<p>LOCATION where NFSv3 statd state will be stored. Valid values are:</p><p>persistent_db[:<i>TDB</i>]</p>
<p>Data is queued to local storage and then dequeued to TDB during monitor events. This means there is a window where locking state may be lost. However, this works around performance limitations in CTDB's persistent database handling.</p><p>If :TDB is omitted then TDB defaults to ctdb_statd_callout.tdb.</p> <p>shared_dir[:<i>DIRECTORY</i>]</p>
<p>DIRECTORY is a directory in a cluster filesystem that is shared between the nodes. If DIRECTORY is relative (i.e. does not start with '/') then it is appended to CTDB_NFS_SHARED_STATE_DIR. If :DIRECTORY is omitted then DIRECTORY defaults to statd.</p><p>Using a shared directory may result in performance and/or stability problems. rpc.statd is single-threaded and its HA callout is called synchronously, causing any latency introduced by the callout to be cumulative. Stability issues are most likely if thousands of clients reclaim locks after failover and use of the cluster filesystem introduces too much additional latency. Too much latency in in the HA callout may cause rpc.statd to fail health monitoring.</p> <p>none</p>
<p>No cluster-aware handling of NFSv3 statd state is done. NFSv3 lock reclaim will not occur and applications that use locking over NFSv3 are likely to lose or corrupt data.</p><p>This should be used with care and only in the case where no applications are using POSIX locks in NFSv3 mounts. It should probably be considered an option to test the latency of statd_callout, without including any storage costs.</p> <h3>70.iscsi</h3>
<p>Provides CTDB's Linux iSCSI tgtd service management.</p>
<p>CTDB_START_ISCSI_SCRIPTS=<i>DIRECTORY</i></p>
<p>DIRECTORY on shared storage containing scripts to start tgtd for each public IP address.</p><p>No default.</p> <h2>DATABASE HANDLING</h2>
<p>CTDB checks the consistency of databases during startup and provides a facility to backup persistent databases.</p> <h3>95.database</h3>
<p>CTDB_MAX_CORRUPT_DB_BACKUPS=<i>NUM</i></p>
<p>NUM is the maximum number of volatile TDB database backups to be kept (for each database) when a corrupt database is found during startup. Volatile TDBs are zeroed during startup so backups are needed to debug any corruption that occurs before a restart.</p><p>Default is 10.</p> <p>CTDB_PERSISTENT_DB_BACKUP_DIR=<i>DIRECTORY</i></p>
<p>Create a daily backup tarball for all persistent TDBs in DIRECTORY. Note that DIRECTORY must exist or no backups will be created.</p><p>Given that persistent databases are fully replicated, duplication is avoid by only creating backups on the current leader node. To maintain a complete, single set of backups, it makes sense for DIRECTORY to be in a cluster filesystem.</p>
<p>This creates the backup from the <b>monitor</b> event, which should be fine because backing up persistent databases is a local operation. Users who do not wish do create backups during the <b>monitor</b> event can choose not to use this option and instead run <b>/etc/ctdb/ctdb-backup-persistent-tdbs.sh -l </b><b></b><i>DIRECTORY</i> on all nodes using a <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) job, which will also need to manually manage backup pruning.</p>
<p>No default. No daily backups are created.</p> <p>CTDB_PERSISTENT_DB_BACKUP_LIMIT=<i>COUNT</i></p>
<p>Keep at most COUNT backups in CTDB_PERSISTENT_DB_BACKUP_DIR. Note that if additional manual backups are created in this directory then these will count towards the limit.</p><p>Default is 14.</p> <h2>SYSTEM RESOURCE MONITORING</h2> <h3>05.system</h3>
<p>Provides CTDB's filesystem and memory usage monitoring.</p>
<p>CTDB can experience seemingly random (performance and other) issues if system resources become too constrained. Options in this section can be enabled to allow certain system resources to be checked. They allows warnings to be logged and nodes to be marked unhealthy when system resource usage reaches the configured thresholds.</p>
<p>Some checks are enabled by default. It is recommended that these checks remain enabled or are augmented by extra checks. There is no supported way of completely disabling the checks.</p>
<p>CTDB_MONITOR_FILESYSTEM_USAGE=<i>FS-LIMIT-LIST</i></p>
<p>FS-LIMIT-LIST is a space-separated list of <i>FILESYSTEM</i>:<i>WARN_LIMIT</i>[:<i>UNHEALTHY_LIMIT</i>] triples indicating that warnings should be logged if the space used on FILESYSTEM reaches WARN_LIMIT%. If usage reaches UNHEALTHY_LIMIT then the node should be flagged unhealthy. Either WARN_LIMIT or UNHEALTHY_LIMIT may be left blank, meaning that check will be omitted.</p><p>Default is to warn for each filesystem containing a database directory (volatile database directory, persistent database directory, state database directory) with a threshold of 90%.</p> <p>CTDB_MONITOR_MEMORY_USAGE=<i>MEM-LIMITS</i></p>
<p>MEM-LIMITS takes the form <i>WARN_LIMIT</i>[:<i>UNHEALTHY_LIMIT</i>] indicating that warnings should be logged if memory usage reaches WARN_LIMIT%. If usage reaches UNHEALTHY_LIMIT then the node should be flagged unhealthy. Either WARN_LIMIT or UNHEALTHY_LIMIT may be left blank, meaning that check will be omitted.</p><p>Default is 80, so warnings will be logged when memory usage reaches 80%.</p> <h2>EVENT SCRIPT DEBUGGING</h2> <h3>debug-hung-script.sh</h3>
<p>CTDB_DEBUG_HUNG_SCRIPT_STACKPAT=<i>REGEXP</i></p>
<p>REGEXP specifies interesting processes for which stack traces should be logged when debugging hung eventscripts and those processes are matched in pstree output. REGEXP is an extended regexp so choices are separated by pipes ('|'). However, REGEXP should not contain parentheses. See also the <b>ctdb.conf</b>(5) [event] &quot;debug script&quot; option.</p><p>Default is &quot;exportfs|rpcinfo&quot;.</p> <h2>FILES</h2>
<p>/etc/ctdb/script.options</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ctdbd/">ctdbd</a></b>(1), <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7), <b>http://ctdb.samba.org/</b></p> <h2>AUTHOR</h2>
<p>This documentation was written by Amitay Isaacs, Martin Schwenke</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Andrew Tridgell, Ronnie Sahlberg <br/>
</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see <b>http://www.gnu.org/licenses</b>.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>NFS-Ganesha</dd>
</dl>
<p>https://github.com/nfs-ganesha/nfs-ganesha/wiki</p>

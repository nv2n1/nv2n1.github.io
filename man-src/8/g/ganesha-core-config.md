---
title: "ganesha-core-config(8)"
name: "ganesha-core-config"
section: "8"
letter: "g"
url: "/docs/linux/man/8-ganesha-core-config/"
description: "ganesha-core-config – NFS Ganesha Core Configuration File"
---

<p>ganesha-core-config – NFS Ganesha Core Configuration File</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ganesha/ganesha.conf</code></pre><h2>DESCRIPTION</h2>
<p>NFS-Ganesha reads the configuration data from: | /etc/ganesha/ganesha.conf</p>
<p>This file lists NFS related core config options.</p> <h3>NFS_CORE_PARAM {}</h3>
<p>Core parameters:</p> <dl> 
<dt><b>HAProxy_Hosts (host list, empty)</b></dt> 
<dd>This is the list of hosts that can serve as HAProxy load balancers/proxies that will use the HAProxy protocol to indicate to Ganesha the actual end client IP address. This parameter may be repeated to extend the list. <p>Host list entries can take on one of the following forms:</p> </dd>
</dl> <p>* Match any host @name Netgroup name x.x.x.x/y IPv4 network address, IPv6 addresses are also allowed</p>
<p>but the format is too complex to show here</p>
<dl> 
<dt><b>wildcarded If the string contains at least one ? or *</b></dt> 
<dd>character (and is not simply &quot;*&quot;), the string is used to pattern match host names. Note that [] may also be used, but the pattern MUST have at least one ? or *</dd> 
<dt><b>hostname Match a single host (match is by IP address, all</b></dt> 
<dd>addresses returned by getaddrinfo will match, the getaddrinfo call is made at config parsing time)</dd>
</dl>
<p>IP address Match a single host</p>
<dl> 
<dt><b>NFS_Port (uint16, range 0 to UINT16_MAX, default 2049)</b></dt> 
<dd>Port number used by NFS Protocol.</dd> 
<dt><b>MNT_Port (uint16, range 0 to UINT16_MAX, default 0)</b></dt> 
<dd>Port number used by MNT Protocol.</dd> 
<dt><b>NLM_Port (uint16, range 0 to UINT16_MAX, default 0)</b></dt> 
<dd>Port number used by NLM Protocol.</dd> 
<dt><b>Rquota_Port (uint16, range 0 to UINT16_MAX, default 875)</b></dt> 
<dd>Port number used by Rquota Protocol.</dd> 
<dt><b>NFS_RDMA_Port (uint16, range 0 to UINT16_MAX, default 20049)</b></dt> 
<dd>Port number used by NFS Over RDMA Protocol.</dd> 
<dt><b>NFS_RDMA_Protocol_Versions(enum list, default [4.0])</b></dt> 

</dl> <dl> 
<dt><b>Possible values:</b></dt> 
<dd>(NONE, 3, v3, NFS3, NFSv3, 4.0, v4.0, NFS4.0, NFSv4.0, 4.1, v4.1, NFS4.1, NFSv4.1, 4.2, v4.2, NFS4.2, NFSv4.2, ALL)</dd>
</dl>
<p>Supported NFS Version for NFS Over RDMA. By default, NFSv3, NFSv4.0, NFSv4.1 &amp; NFSv4.2 are enabled.</p>
<dl> 
<dt><b>Monitoring_Addr(IPv4 or IPv6 addr, default 0.0.0.0)</b></dt> 
<dd>The address to which to bind for listening the monitoring port. If not specified, then makes use of Bind_Addr config value.</dd> 
<dt><b>Monitoring_Port (uint16, range 0 to UINT16_MAX, default 9587)</b></dt> 
<dd>Port number used to export monitoring metrics.</dd> 
<dt><b>Enable_Dynamic_Metrics (bool, default true)</b></dt> 
<dd>Whether to create metrics labels on the fly based on client-ip, export name, etc. Provides more debugging information, but significantly reduces performance. Enabled by default for backward compatibility.</dd> 
<dt><b>Enable_Metrics (bool, default false)</b></dt> 
<dd>Controls whether metrics collection is enabled, even when the USE_MONITORING macro is defined. This option provides additional flexibility to enable or disable the monitoring module based on configuration, regardless of the compile-time macro setting.</dd> 
<dt><b>Bind_addr(IPv4 or IPv6 addr, default 0.0.0.0)</b></dt> 
<dd>The address to which to bind for our listening port.</dd> 
<dt><b>Interface_Name(string, default NULL)</b></dt> 
<dd>If present, binds all TCP sockets to the specified interface. If not present, has no effect. On systems with mutliple NICs, this option will ensure all TCP traffic goes through a specified interface.</dd> 
<dt><b>NFS_Program(uint32, range 1 to INT32_MAX, default 100003)</b></dt> 
<dd>RPC program number for NFS.</dd> 
<dt><b>MNT_Program(uint32, range 1 to INT32_MAX, default 100005)</b></dt> 
<dd>RPC program number for MNT.</dd> 
<dt><b>NLM_Program(uint32, range 1 to INT32_MAX, default 100021)</b></dt> 
<dd>RPC program number for NLM.</dd> 
<dt><b>Drop_IO_Errors(bool, default false)</b></dt> 
<dd>For NFSv3, whether to drop rather than reply to requests yielding I/O errors. It results in client retry.</dd> 
<dt><b>Drop_Inval_Errors(bool, default false)</b></dt> 
<dd>For NFSv3, whether to drop rather than reply to requests yielding invalid argument errors. False by default and settable with Drop_Inval_Errors.</dd> 
<dt><b>Drop_Delay_Errors(bool, default false)</b></dt> 
<dd>For NFSv3, whether to drop rather than reply to requests yielding delay errors. False by default and settable with Drop_Delay_Errors.</dd> 
<dt><b>Plugins_Dir(path, default &quot;/usr/lib64/ganesha&quot;)</b></dt> 
<dd>Path to the directory containing server specific modules</dd> 
<dt><b>Enable_NFS_Stats(bool, default true)</b></dt> 
<dd>Whether to collect performance statistics. By default the performance counting is enabled. Enable_NFS_Stats can be enabled or disabled dynamically via ganesha_stats.</dd> 
<dt><b>Enable_Fast_Stats(bool, default false)</b></dt> 
<dd>Whether to use fast stats. If enabled this will skip statistics counters collection for per client and per export.</dd> 
<dt><b>Enable_FSAL_Stats(bool, default false)</b></dt> 
<dd>Whether to count and collect FSAL specific performance statistics. Enable_FSAL_Stats can be enabled or disabled dynamically via ganesha_stats</dd> 
<dt><b>Enable_FULLV3_Stats(bool, default false)</b></dt> 
<dd>Whether to count and collect &quot;detailed statistics&quot; for NFSv3. Enable_FULLV3_Stats can be enabled or disabled dynamically via ganesha_stats.</dd> 
<dt><b>Enable_FULLV4_Stats(bool, default false)</b></dt> 
<dd>Whether to count and collect &quot;detailed statistics&quot; for NFSv4. Enable_FULLV4_Stats can be enabled or disabled dynamically via ganesha_stats.</dd> 
<dt><b>Enable_CLNT_AllOps_Stats(bool, default false)</b></dt> 
<dd>Whether to count and collect statistics for all NFS operations requested by NFS clients. Enable_CLNT_AllOps_Stats can be enabled or disabled dynamically via ganesha_stats.</dd> 
<dt><b>Short_File_Handle(bool, default false)</b></dt> 
<dd>Whether to use short NFS file handle to accommodate VMware NFS client. Enable this if you have a VMware NFSv3 client. VMware NFSv3 client has a max limit of 56 byte file handles.</dd> 
<dt><b>Manage_Gids_Expiration(int64, range 0 to 7*24*60*60, default 30*60)</b></dt> 
<dd>How long the server will trust information it got by calling getgroups() when &quot;Manage_Gids = TRUE&quot; is used in a export entry.</dd> 
<dt><b>heartbeat_freq(uint32, range 0 to 5000 default 1000)</b></dt> 
<dd>Frequency of dbus health heartbeat in ms.</dd> 
<dt><b>Enable_NLM(bool, default true)</b></dt> 
<dd>Whether to support the Network Lock Manager protocol.</dd> 
<dt><b>Disable_NLM_SHARE(bool, default false)</b></dt> 
<dd>This option allows disabling support for the NLM4PROC_SHARE and NLM4PROC_UNSHARE RPC procedures that implement share reservations for NFSv3 via NLM. With this set to true, these procedures will fail.</dd> 
<dt><b>Blocked_Lock_Poller_Interval(int64, range 0 to 180, default 10)</b></dt> 
<dd>Polling interval for blocked lock polling thread</dd> 
<dt><b>Protocols(enum list, default [3,4,9P])</b></dt> 

</dl> <dl> 
<dt><b>Possible values:</b></dt> 
<dd>3, 4, NFS3, NFS4, V3, V4, NFSv3, NFSv4, 9P</dd>
</dl>
<p>Support for NFS Over RDMA: [3 or 4 or 3,4], nfsrdma, rpcrdma</p>
<p>The protocols that Ganesha will listen for. This is a hard limit, as this list determines which sockets are opened. This list can be restricted per export, but cannot be expanded.</p>
<dl> 
<dt><b>NSM_Use_Caller_Name(bool, default false)</b></dt> 
<dd>Whether to use the supplied name rather than the IP address in NSM operations.</dd> 
<dt><b>Clustered(bool, default true)</b></dt> 
<dd>Whether this Ganesha is part of a cluster of Ganeshas. Its vendor specific option.</dd> 
<dt><b>fsid_device(bool, default false)</b></dt> 
<dd>Whether to use device major/minor for fsid.</dd> 
<dt><b>fsid_override(bool, default false)</b></dt> 
<dd>Whether to use the Filesytem_id specified in an export definition to override the filesystem ID provided by the underlying filesystem. This enables the ability to export multiple directories from the same underlying filesystem.</dd> 
<dt><b>resolve_fs_retries(uint32_t, range 1 to 1000, default 10)</b></dt> 
<dd>How many times to attempt stat while resolving POSIX filesystems for exports.</dd> 
<dt><b>resolve_fs_delay(uint32_t, range 1 to 1000, default 100)</b></dt> 
<dd>How long to delay between stat attempts while resolving POSIX filesystems for exports.</dd> 
<dt><b>mount_path_pseudo(bool, default false)</b></dt> 
<dd>Whether to use Pseudo (true) or Path (false) for NFS v3 and 9P mounts. <p>This option defaults to false for backward compatibility, however, for new setups, it's strongly recommended to be set true since it then means the same server path for the mount is used for both v3 and v4.x.</p> <p>Note that as an export related option, it seems very desirable to be able to change this on config reload, unfortunately, at the moment it is NOT changeable on config reload. A restart is necessary to change this.</p> </dd> 
<dt><b>Dbus_Name_Prefix</b></dt> 
<dd>DBus name prefix. Required if one wants to run multiple ganesha instances on single host. The prefix should be different for every ganesha instance. If this is set, the dbus name will be &lt;prefix&gt;.org.ganesha.nfsd</dd> 
<dt><b>Enable_UDP(list, valid values [False, True, Mount, NLM, RQuota], default True)</b></dt> 
<dd>Whether to create UDP listeners for Mount, NFS, NLM, RQUOTA, and register them with portmapper. Set to false, e.g., to run as non-root. Set to Mount to enable only Mount UDP listener. Set to RQuota to enable only RQUOTA UDP listener. Multiple values can be combined, e.g., Mount, RQuota to enable only Mount and RQUOTA UDP listeners.</dd> 
<dt><b>Max_Uid_To_Group_Reqs(uint32, range 0 to INT32_MAX, default 0)</b></dt> 
<dd>Maximum number of concurrent uid2grp requests that can be made by ganesha. In environments with a slow Directory Service Provider, where users are part of large number of groups, and Manage_Gids is set to True, uid2grp queries made by ganesha can fail if a large number of them are made in parallel. This option throttles the number of concurrent uid2grp queries that ganesha makes.</dd> 
<dt><b>Enable_V3fh_Validation_For_V4(bool, default false)</b></dt> 
<dd>Set true to enforce when v3 file handle used for v4</dd> 
<dt><b>Readdir_Res_Size(uint32, range 4096 to 64*1024*1024, default 32*1024)</b></dt> 
<dd>Response size of readdir request. Suggested values are 4096,8192,16384 and 32768. Recommended 16384(16K) if readdir(ls command) operation performed on directory which has more files.</dd> 
<dt><b>Readdir_Max_Count(uint32, range 32 to 1024*1024, default 1024*1024)</b></dt> 
<dd>Maximum number of directory entries returned for a readdir request. Suggested values are 4096,8192,16384 and 32768. Recommended 16384(16K) if readdir(ls command) operation performed on directory which has more files.</dd> 
<dt><b>Getattrs_In_Complete_Read(bool, default true)</b></dt> 
<dd>Whether to call extra getattrs after read, in order to check file size and validate the EOF flag correctness. Needed for ESXi client compatibility when FSAL's don't set it correctly.</dd> 
<dt><b>Enable_malloc_trim(bool, default false)</b></dt> 
<dd>Set true to enable dynamic malloc_trim support.</dd> 
<dt><b>Malloc_trim_MinThreshold(uint32, range 1 to INT32_MAX, default 15*1024)</b></dt> 
<dd>Minimum threshold value to call malloc_trim. The malloc_trim will be called once memory allocation exceeds minimum value. Size in MB's. Note, this setting has no effect when Enable_malloc_trim is set to false.</dd> 
<dt><b>enable_rpc_cred_fallback(bool, default false)</b></dt> 
<dd>if Manage_Gids=True and group resolution fails, then use gid data from rpc request.</dd> 
<dt><b>Enable_Connection_Manager(bool, default false)</b></dt> 
<dd>When enabled, a client (from the same source IP address), is allowed to be connected to a single Ganesha server at a specific point in time. See details in connection_manager.h</dd> 
<dt><b>Connection_Manager_Timeout_sec(uint32, range 0 to UINT32_MAX, default 2*60)</b></dt> 
<dd>Timeout for waiting until client is fully disconnected from other Ganesha servers.</dd> 
<dt><b>Unique_Server_Id(uint32, range 0 to UINT32_MAX, default 0)</b></dt> 
<dd>Unique value to the ganesha node, to diffrintiate it for the rest of the node. will be used as prefix for the Client id, to make sure it is unique between ganesha nodes and file write verifier. if 0 is supplied server boot epoch time in seconds will be used</dd> 
<dt><b>Allow_Set_Io_Flusher_Fail(bool, default false)</b></dt> 
<dd>In linux, we need to set PR_SET_IO_FLUSHER to avoid a potential deadlock when mounting ganesha locally in a system that nears out memory. This is not possible due to lacking permissions in some environments (specifically unprivileged containers). If you are running in an unprivileged environment and you are sure your use case doesn't require setting PR_SET_IO_FLUSHER, you can enable this option and Ganesha will not fail on startup if it can't set it. For more info, see: &lt;https://git.kernel.org/torvalds/p/8d19f1c8e1937baf74e1962aae9f90fa3aeab463&gt;</dd>
</dl><h3>Parameters controlling TCP DRC behavior:</h3> <dl> 
<dt><b>DRC_Disabled(bool, default false)</b></dt> 
<dd>Whether to disable the DRC entirely.</dd> 
<dt><b>DRC_Recycle_Hiwat(uint32, range 1 to 1000000, default 1024)</b></dt> 
<dd>High water mark for number of DRCs in recycle queue.</dd> 
<dt><b>TCP_Npart(uint32, range 1 to 20, default 1)</b></dt> 
<dd>Number of partitions in the tree for the TCP DRC.</dd> 
<dt><b>DRC_TCP_Size(uint32, range 1 to 32767, default 1024)</b></dt> 
<dd>Maximum number of requests in a transport's DRC.</dd> 
<dt><b>DRC_TCP_Cachesz(uint32, range 1 to 255, default 127)</b></dt> 
<dd>Number of entries in the O(1) front-end cache to a TCP Duplicate Request Cache.</dd> 
<dt><b>DRC_TCP_Hiwat(uint32, range 1 to 256, default 64)</b></dt> 
<dd>High water mark for a TCP connection's DRC at which to start retiring entries if we can.</dd> 
<dt><b>DRC_TCP_Recycle_Npart(uint32, range 1 to 20, default 7)</b></dt> 
<dd>Number of partitions in the recycle tree that holds per-connection DRCs so they can be used on reconnection (or recycled.)</dd> 
<dt><b>DRC_TCP_Recycle_Expire_S(uint32, range 0 to 60*60, default 600)</b></dt> 
<dd>How long to wait (in seconds) before freeing the DRC of a disconnected client.</dd> 
<dt><b>DRC_TCP_Checksum(bool, default true)</b></dt> 
<dd>Whether to use a checksum to match requests as well as the XID</dd>
</dl><h3>Parameters controlling UDP DRC behavior:</h3> <dl> 
<dt><b>DRC_UDP_Npart(uint32, range 1 to 100, default 7)</b></dt> 
<dd>Number of partitions in the tree for the UDP DRC.</dd> 
<dt><b>DRC_UDP_Size(uint32, range 512, to 32768, default 32768)</b></dt> 
<dd>Maximum number of requests in the UDP DRC.</dd> 
<dt><b>DRC_UDP_Cachesz(uint32, range 1 to 2047, default 599)</b></dt> 
<dd>Number of entries in the O(1) front-end cache to the UDP Duplicate Request Cache.</dd> 
<dt><b>DRC_UDP_Hiwat(uint32, range 1 to 32768, default 16384)</b></dt> 
<dd>High water mark for the UDP DRC at which to start retiring entries if we can</dd> 
<dt><b>DRC_UDP_Checksum(bool, default true)</b></dt> 
<dd>Whether to use a checksum to match requests as well as the XID.</dd>
</dl><h3>Parameters affecting the relation with TIRPC:</h3> <dl> 
<dt><b>RPC_Max_Connections(uint32, range 1 to 1000000, default 1024)</b></dt> 
<dd>Maximum number of connections for TIRPC.</dd> 
<dt><b>RPC_Idle_Timeout_S(uint32, range 0 to 60*60, default 300)</b></dt> 
<dd>Idle timeout (seconds). Default to 300 seconds.</dd> 
<dt><b>MaxRPCSendBufferSize(uint32, range 1 to 1048576*9, default 1048576)</b></dt> 
<dd>Size of RPC send buffer.</dd> 
<dt><b>MaxRPCRecvBufferSize(uint32, range 1 to 1048576*9, default 1048576)</b></dt> 
<dd>Size of RPC receive buffer.</dd> 
<dt><b>RPC_Max_RDMA_Connections(uint32, range 1 to 1024, default 64)</b></dt> 
<dd>Maximum number of RDMA connections for TIRPC. Limiting the number of RDMA connections to 64 by default to avoid memory exhaustion.</dd> 
<dt><b>MaxRPCRdmaCredits(uint32, range 1 to 4096, default 64)</b></dt> 
<dd>Max credits of RDMA channel, representing the max number of outstanding NFS operations on the channel.</dd> 
<dt><b>RPC_Ioq_ThrdMax(uint32, range 1 to 1024*128 default 200)</b></dt> 
<dd>TIRPC ioq max simultaneous io threads</dd> 
<dt><b>RPC_GSS_Npart(uint32, range 1 to 1021, default 13)</b></dt> 
<dd>Partitions in GSS ctx cache table</dd> 
<dt><b>RPC_GSS_Max_Ctx(uint32, range 1 to 1048576, default 16384)</b></dt> 
<dd>Max GSS contexts in cache. Default 16k</dd> 
<dt><b>RPC_GSS_Max_Gc(uint32, range 1 to 1048576, default 200)</b></dt> 
<dd>Max entries to expire in one idle check</dd>
</dl><h3>Parameters for TCP:</h3> <dl> 
<dt><b>Enable_TCP_keepalive(bool, default true)</b></dt> 
<dd>Whether tcp sockets should use SO_KEEPALIVE</dd> 
<dt><b>TCP_KEEPCNT(UINT32, range 0 to 255, default 0 -&gt; use system defaults)</b></dt> 
<dd>Maximum number of TCP probes before dropping the connection</dd> 
<dt><b>TCP_KEEPIDLE(UINT32, range 0 to 65535, default 0 -&gt; use system defaults)</b></dt> 
<dd>Idle time before TCP starts to send keepalive probes</dd> 
<dt><b>TCP_KEEPINTVL(INT32, range 0 to 65535, default 0 -&gt; use system defaults)</b></dt> 
<dd>Time between each keepalive probe</dd>
</dl><h3>NFS_IP_NAME {}</h3> <dl> 
<dt><b>Index_Size(uint32, range 1 to 51, default 17)</b></dt> 
<dd>Configuration for hash table for NFS Name/IP map.</dd> 
<dt><b>Expiration_Time(uint32, range 1 to 60*60*24, default 3600)</b></dt> 
<dd>Expiration time for ip-name mappings.</dd>
</dl><h3>NFS_KRB5 {}</h3>
<p><b>PrincipalName(string, default &quot;nfs&quot;)</b></p> <dl> 
<dt><b>KeytabPath(path, default &quot;&quot;)</b></dt> 
<dd>Kerberos keytab.</dd> 
<dt><b>CCacheDir(path, default &quot;/var/run/ganesha&quot;)</b></dt> 
<dd>The ganesha credential cache.</dd> 
<dt><b>Active_krb5(bool, default false)</b></dt> 
<dd>Whether to activate Kerberos 5. Defaults to true (if Kerberos support is compiled in)</dd>
</dl><h3>DIRECTORY_SERVICES {}</h3> <dl> 
<dt><b>DomainName(string, default &quot;localdomain&quot;)</b></dt> 
<dd>Domain to use if we aren't using the nfsidmap.</dd> 
<dt><b>Idmapping_Active(bool, default true)</b></dt> 
<dd>Whether to enable idmapping</dd> 
<dt><b>Idmapped_User_Time_Validity(int64, range -1 to INT64_MAX, default -1)</b></dt> 
<dd>Cache validity in seconds for idmapped-user entries. The default value is -1, which indicates fallback to older config -- &quot;NFS_CORE_PARAM.Manage_Gids_Expiration&quot;, for backward compatibility.</dd> 
<dt><b>Idmapped_Group_Time_Validity(int64, range -1 to INT64_MAX, default -1)</b></dt> 
<dd>Cache validity in seconds for idmapped-group entries. The default value is -1, which indicates fallback to older config -- &quot;NFS_CORE_PARAM.Manage_Gids_Expiration&quot;, for backward compatibility.</dd> 
<dt><b>Root_Kerberos_Principal(enum list, values [none,nfs,root,host,all], default [all])</b></dt> 
<dd>List of primary users/service name parts of the principal that should be assigned root privilege. Setting &quot;all&quot; will assign root privilege to all the options. Setting &quot;none&quot; in the list will override the other options in the list.</dd> 
<dt><b>Cache_Users_Max_Count(uint32, range 0 to INT32_MAX, default INT32_MAX)</b></dt> 
<dd>Max number of cached idmapped users</dd> 
<dt><b>Cache_Groups_Max_Count(uint32, range 0 to INT32_MAX, default INT32_MAX)</b></dt> 
<dd>Max number of cached idmapped groups</dd> 
<dt><b>Cache_User_Groups_Max_Count(uint32, range 0 to INT32_MAX, default INT32_MAX)</b></dt> 
<dd>Max number of cached user-groups entries</dd> 
<dt><b>Negative_Cache_Time_Validity(int64, range 0 to INT64_MAX, default 300)</b></dt> 
<dd>Cache validity in seconds for negative entries</dd> 
<dt><b>Negative_Cache_Users_Max_Count(uint32, range 0 to INT32_MAX, default 50000)</b></dt> 
<dd>Max number of negative cache users (the ones that failed idmapping)</dd> 
<dt><b>Negative_Cache_Groups_Max_Count(uint32, range 0 to INT32_MAX, default 50000)</b></dt> 
<dd>Max number of negative cache groups (the ones that failed idmapping)</dd> 
<dt><b>Cache_Reaping_Interval(int64, range 0 to 3650*86400, default 0)</b></dt> 
<dd>Cache reaping interval in seconds for idmapped cached entites. Its default value is set to 0, which basically means that the cache-reaping is disabled.</dd> 
<dt><b>Max_Groups_Membership (uint32, range 0 to INT32_MAX, default 2000)</b></dt> 
<dd>Max number of groups we allow a user to be a member of.</dd> 
<dt><b>Pwutils_Use_Fully_Qualified_Names(bool, default false)</b></dt> 
<dd>Whether to use fully qualified names for idmapping with pw-utils</dd> 
<dt><b>Pwnam_Implementation (enum, default &quot;nsswitch&quot;)</b></dt> 
<dd>The implementation to use for pwnam idmapping</dd>
</dl> <ul> <li>nsswitch : use the system's nsswitch for idmapping</li> <li>sssd: use sssd directly for idmapping</li>
</ul>
<dl> 
<dt><b>Sssd_Implementation_Timeout(uint32, range 0 to INT32_MAX, default 30)</b></dt> 
<dd>The timeout to use for each direct to sssd idmapping operations, in seconds. This is effective only when using SSSD pwnam implementation. * A value of zero doesn't mean infinity.</dd> 
<dt><b>Sssd_Implementation_Skip_Cache(bool, default false)</b></dt> 
<dd>Whether to skip SSSD cache when performing SSSD direct idmapping operations. This is effective only when using SSSD pwnam implementation.</dd>
</dl><h3>NFSv4 {}</h3>
<p>This block is reloaded, however, only one parameter (Enforce_UTF8_Validation) is updated.</p> <dl> 
<dt><b>Sticky_Grace(bool, default false)</b></dt> 
<dd>Whether to disable the sticky grace.</dd> 
<dt><b>Graceless(bool, default false)</b></dt> 
<dd>Whether to disable the NFSv4 grace period.</dd> 
<dt><b>Lease_Lifetime(uint32, range 1 to 120, default 60)</b></dt> 
<dd>The NFSv4 lease lifetime.</dd> 
<dt><b>Grace_Period(uint32, range 0 to 180, default 90)</b></dt> 
<dd>The NFS grace period.</dd> 
<dt><b>DomainName(string, default NULL)</b></dt> 
<dd>This config param is deprecated. Use <i>DomainName</i> in <i>DIRECTORY_SERVICES</i> config section.</dd> 
<dt><b>IdmapConf(path, default &quot;/etc/idmapd.conf&quot;)</b></dt> 
<dd>Path to the idmap configuration file.</dd> 
<dt><b>UseGetpwnam(bool, default false if using idmap, true otherwise)</b></dt> 
<dd>Whether to use local password (PAM, on Linux) rather than nfsidmap.</dd> 
<dt><b>Allow_Numeric_Owners(bool, default true)</b></dt> 
<dd>Whether to allow bare numeric IDs in NFSv4 owner and group identifiers.</dd> 
<dt><b>Only_Numeric_Owners(bool, default false)</b></dt> 
<dd>Whether to ONLY use bare numeric IDs in NFSv4 owner and group identifiers.</dd> 
<dt><b>Delegations(bool, default false)</b></dt> 
<dd>Whether to allow delegations.</dd> 
<dt><b>Deleg_Recall_Retry_Delay(uint32_t, range 0 to 10, default 1)</b></dt> 
<dd>Delay after which server will retry a recall in case of failures</dd> 
<dt><b>Preserve_Unlinked(bool, default false)</b></dt> 
<dd>Whether to allow preserve unlinked. Refer to RFC5661, In traditional NFS, &quot;silly rename&quot; is used to handle open files deleted by another client by renaming them to hidden temporary names. With NFSv4.1, the OPEN4_RESULT_PRESERVE_UNLINKED flag allows the server to preserve unlinked files until all references are closed, eliminating the need for &quot;silly rename&quot; and simplifying client logic while ensuring efficient file lifecycle management. The support on NFS client is now generally available in RHEL8.7 and RHEL9.1.</dd> 
<dt><b>pnfs_mds(bool, default false)</b></dt> 
<dd>Whether this a pNFS MDS server. For FSAL Gluster, if this is true, set pnfs_mds in gluster block as well.</dd> 
<dt><b>pnfs_ds(bool, default false)</b></dt> 
<dd>Whether this a pNFS DS server.</dd> 
<dt><b>RecoveryBackend(enum, default &quot;fs&quot;)</b></dt> 
<dd>Use different backend for client info:</dd>
</dl> <ul> <li>fs : filesystem</li> <li>fs_ng: filesystem (better resiliency)</li> <li>rados_kv : rados key-value</li> <li>rados_ng : rados key-value (better resiliency)</li> <li>rados_cluster: clustered rados backend (active/active)</li> <li>none: Don't use any recovery backend</li>
</ul>
<dl> 
<dt><b>RecoveryBackendIPBased(bool, default false)</b></dt> 
<dd>Whether recovery backend to be used is based on the IP hosted by that Ganesha instance. By default the recovery backend is based on the node name / node id. The IP based recovery backend will help in assigning / removing IPs to Ganesha instances on the fly. Useful in case of virtual/floating IPs are in use and which need to be moved across for HA purpose.</dd> 
<dt><b>RecoveryRoot(path, default &quot;/var/lib/nfs/ganesha&quot;)</b></dt> 
<dd>Specify the root recovery directory for fs or fs_ng recovery backends.</dd> 
<dt><b>RecoveryDir(path, default &quot;v4recov&quot;)</b></dt> 
<dd>Specify the recovery directory name for fs or fs_ng recovery backends.</dd> 
<dt><b>RecoveryOldDir(path, &quot;v4old&quot;)</b></dt> 
<dd>Specify the recovery old directory name for fs recovery backend.</dd> 
<dt><b>Minor_Versions(enum list, values [0, 1, 2], default [0, 1, 2])</b></dt> 
<dd>List of supported NFSV4 minor version numbers.</dd> 
<dt><b>Slot_Table_Size(uint32, range 1 to 1024, default 64)</b></dt> 
<dd>Size of the NFSv4.1 slot table</dd> 
<dt><b>Enforce_UTF8_Validation(bool, default false)</b></dt> 
<dd>Set true to enforce valid UTF-8 for path components and compound tags. Updates dynamically when a new configuration is loaded via SIGHUP.</dd> 
<dt><b>Max_Client_Ids(uint32, range 0 to UINT32_MAX, default 0)</b></dt> 
<dd>Specify a max limit on number of NFS4 ClientIDs supported by the server. With filesystem recovery backend, each ClientID translates to one directory. With certain workloads, this could result in reaching inode limits of the filesystem that /var/lib/nfs/ganesha is part of. The above limit can be used as a guardrail to prevent getting into this situation.</dd> 
<dt><b>Server_Scope(string, default &quot;&quot;)</b></dt> 
<dd>Specify the value which is common for all cluster nodes. For e.g., Name of the cluster or cluster-id.</dd> 
<dt><b>Server_Owner(string, default &quot;&quot;)</b></dt> 
<dd>Connections to servers with the same server owner can be shared by the client. This is advertised to the client on EXCHANGE_ID.</dd> 
<dt><b>Virtual_Server(bool, default false)</b></dt> 
<dd>When set true, Ganesha will make each IP address appear to NFSv4 clients as a separate server (trunking will not be allowed).</dd> 
<dt><b>Ip_Based_Client_Owner_Separation(bool, default false)</b></dt> 
<dd>Whether to distinguish between clients based on their IP address in addition to the client owner identifier provided by them for NFS4.1 and above.</dd> 
<dt><b>Max_Open_States_Per_Client(uint32, range 0 to UINT32_MAX, default 0)</b></dt> 
<dd>Specify the maximum number of files that could be opened by a client. One misbehaving client could potentially open multiple files and exhaust the open FD limit allowed by ganesha's cgroup. Beyond this limit, client gets denied if it tries to open too many files. To disable set to ZERO.</dd> 
<dt><b>Expired_Client_Threshold(uint32, range 0 to 256, default 16)</b></dt> 
<dd>Specify the threshold of number of expired clients to be kept in memory post lease period, unless the number of unresponsive clients go over this limit. Ganesha keeps track of all expired clients in LRU fashion and picks the oldest expired client when the number of clients exceeds the max limit. This allows Ganesha to retain the open &amp; lock state and there by helping certain client workloads like MLPerf to run smoothly, even after a network partition.</dd> 
<dt><b>Max_Open_Files_For_Expired_Client(uint32, range 0 to UINT32_MAX, default 4000)</b></dt> 
<dd>Specify the maximum number of open files that an unresponsive client could have, beyond which Ganesha won't keep client intact in memory and expire it. Comes to play if the config Expired_Client_Threshold is not set to ZERO.</dd> 
<dt><b>Max_Alive_Time_For_Expired_Client(uint64, range 0 to UINT64_MAX, default 86400)</b></dt> 
<dd>Specify the max amount of time till which to keep the unresponsive client in memory, beyond which Ganesha would start reaping and expire it off. Comes to play if the config Expired_Client_Threshold is not set to ZERO.</dd> 
<dt><b>Blocking_Locks(bool, default true)</b></dt> 
<dd>Whether to allow blocking locks (READW_LT/WRITEW_LT) for NFSv4. When set to false, blocking lock requests will be treated as non-blocking locks (READ_LT/WRITE_LT). This means that if a lock cannot be granted immediately due to a conflict, the server will return NFS4ERR_DENIED instead of blocking the request and waiting for the lock to become available.</dd>
</dl><h3>RADOS_KV {}</h3> <dl> 
<dt><b>ceph_conf(string, no default)</b></dt> 
<dd>Connection to ceph cluster, should be file path for ceph configuration.</dd> 
<dt><b>userid(path, no default)</b></dt> 
<dd>User ID to ceph cluster.</dd> 
<dt><b>namespace(string, default NULL)</b></dt> 
<dd>RADOS Namespace in which to store objects</dd> 
<dt><b>pool(string, default &quot;nfs-ganesha&quot;)</b></dt> 
<dd>Pool for client info.</dd> 
<dt><b>grace_oid(string, default &quot;grace&quot;)</b></dt> 
<dd>Name of the object containing the rados_cluster grace DB</dd> 
<dt><b>nodeid(string, default result of gethostname())</b></dt> 
<dd>Unique node identifier within rados_cluster. If nodeid is numeric string, then internally a string is formed like &quot;node&lt;nodeid&gt;&quot; to register membership within rados_cluster. If nodeid is non-numeric string, then it is used as is. If no nodeid present, then hostname (returned via gethostname()) is used for registering the membership</dd>
</dl><h3>RADOS_URLS {}</h3> <dl> 
<dt><b>ceph_conf(string, no default)</b></dt> 
<dd>Connection to ceph cluster, should be file path for ceph configuration.</dd> 
<dt><b>userid(path, no default)</b></dt> 
<dd>User ID to ceph cluster.</dd> 
<dt><b>watch_url(url, no default)</b></dt> 
<dd>rados:// URL to watch for notifications of config changes. When a notification is received, the server will issue a SIGHUP to itself.</dd>
</dl><h3>FSAL_LIST {}</h3> <dl> 
<dt><b>name(string, no default)</b></dt> 
<dd>This allows listing of the FSALs that will be used. This assures that the config blocks for those FSALs will not result in an error if no exports are configured using that FSAL. This parameter takes a list of FSAL names and the parameter may be listed multiple times.</dd>
</dl>

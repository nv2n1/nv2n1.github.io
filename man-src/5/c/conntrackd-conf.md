---
title: "conntrackd.conf(5)"
name: "conntrackd-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-conntrackd-conf/"
description: "conntrackd.conf – configuration file for conntrackd daemon"
---

<p>conntrackd.conf – configuration file for conntrackd daemon</p>
 <h2>DESCRIPTION</h2>
<p><b>conntrackd.conf</b> is the main configuration file for the <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> daemon. It is loaded by calling `<i>conntrackd -C</i> <i>conntrackd.conf</i>'.</p>
<p>The format of this file is simple, using brackets for sections and key-value pairs for concrete configuration directives:</p>

<pre>	section1 {
		option1 value1
		option2 value2
	}
	section2 {
		option3 value3
		subsection1 {
			option4 value4
		}
	}</pre>
<p>You should consider this file as case-sensitive. Empty lines and lines starting with the '#' character are ignored.</p>
<p>Before starting to develop a new configuration, you may want to learn the concepts behind this technology at <i>http://conntrack-tools.netfilter.org/manual.html</i>.</p>
<p>There are complete configuration examples at the end of this man page.</p>
 <h2>SYNC</h2>
<p>This top-level section defines how <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> should handle synchronization with other cluster nodes.</p>
<p>There are 3 main synchronization modes or protocols: <b>NOTRACK</b>, <b>ALARM</b> and <b>FTFW</b>.</p>
<p>There are 3 transport protocols as well: <b>TCP</b>, <b>Multicast</b> and <b>UDP</b>.</p>
<p>You have to choose one synchronization mode and one transport protocol.</p>
<p>Also, there are some general options in this section.</p>
 <h3>Mode FTFW</h3>
<p>This mode is based on a reliable protocol that performs message tracking. Thus, the protocol can recover from message loss, re-ordering and corruption.</p>
<p>In this synchronization mode you may configure <b>ResendQueueSize</b>, <b>CommitTimeout</b>, <b>PurgeTimeout</b>, <b>ACKWindowSize</b> , <b>DisableExternalCache</b> and <b>StartupResync</b>.</p>

<dl> 
<dt><b>ResendQueueSize &lt;value&gt;</b></dt> 
<dd>Size of the resend queue (in objects). This is the maximum number of objects that can be stored waiting to be confirmed via acknowledgment. If you keep this value low, the daemon will have less chances to recover state-changes under message omission. On the other hand, if you keep this value high, the daemon will consume more memory to store dead objects. <p>Example: ResendQueueSize 131072</p> <p>Default is 131072 objects.</p>  </dd> 
<dt><b>CommitTimeout &lt;seconds&gt;</b></dt> 
<dd>This parameter allows you to set an initial fixed timeout for the committed entries when this node goes from backup to primary. This mechanism provides a way to purge entries that were not recovered appropriately after the specified fixed timeout. If you set a low value, TCP entries in Established states with no traffic may hang. For example, an SSH connection without KeepAlive enabled. <p>Example: CommitTimeout 180</p> <p>By default, this option is not set (the daemon uses an approximate timeout value calculation mechanism).</p>  </dd> 
<dt><b>PurgeTimeout &lt;seconds&gt;</b></dt> 
<dd>If the firewall replica goes from primary to backup, the `<i>conntrackd -t command</i>' is invoked in the script. This command schedules a flush of the table in N seconds. <p>This is useful to purge the connection tracking table of zombie entries and avoid clashes with old entries if you trigger several consecutive hand-overs.</p> <p>Default is 60 seconds.</p>  </dd> 
<dt><b>ACKWindowSize &lt;value&gt;</b></dt> 
<dd>Set the acknowledgment window size. If you decrease this value, the number of acknowledgments increases. More acknowledgments means more overhead as <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> has to handle more control messages. On the other hand, if you increase this value, the resend queue gets more populated. This results in more overhead in the queue releasing. <p>Example: ACKWindowSize 300</p> <p>If not set, default window size is 300 (value is based on some practical experiments measuring the cycles spent by the acknowledgment handling with oprofile).</p>  </dd> 
<dt><b>DisableExternalCache &lt;yes|no&gt;</b></dt> 
<dd>This clause allows you to disable the external cache. Thus, the state entries are directly injected into the kernel conntrack table. As a result, you save memory in user-space but you consume slots in the kernel conntrack table for backup state entries. Moreover, disabling the external cache means more CPU consumption. You need a <b>Linux kernel &gt;= 2.6.29</b> to use this feature. <p>If you are installing <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> for first time, please read the user manual and I encourage you to consider using the fail-over scripts instead of enabling this option!</p> <p>By default this is set to no, meaning the external cache is enabled.</p>  </dd> 
<dt><b>StartupResync &lt;yes|no&gt;</b></dt> 
<dd>Order conntrackd to request a complete conntrack table resync against the other node at startup. A single request will be made. <p>This is useful to get in sync with another node which has been running while we were down.</p> <p>Example: StartupResync yes</p> <p>By default, this clause is set to no.</p>  </dd>
</dl> <h3>Mode ALARM</h3>
<p>This mode is spamming. It is based on a alarm-based protocol that periodically re-sends the flow state to the backup firewall replicas. This protocol consumes a lot of bandwidth but it resolves synchronization problems fast.</p>
<p>In this synchronization mode you may configure <b>RefreshTime</b>, <b>CacheTimeout</b>, <b>CommitTimeout</b> and <b>PurgeTimeout</b>.</p>

<dl> 
<dt><b>RefreshTime &lt;seconds&gt;</b></dt> 
<dd>If a conntrack entry is not modified in &lt;= N seconds, then a message is broadcasted. For example, this mechanism may be used to resynchronize nodes that just joined the multicast group. <p>Example: RefreshTime 15</p>  </dd> 
<dt><b>CacheTimeout &lt;seconds&gt;</b></dt> 
<dd>If we don't receive a notification about the state of an entry in the external cache after N seconds, then remove it. <p>Example: CacheTimeout 180</p>  </dd> 
<dt><b>CommitTimeout &lt;seconds&gt;</b></dt> 
<dd>Same as in <b>FTFW</b> mode.  </dd> 
<dt><b>PurgeTimeout &lt;seconds&gt;</b></dt> 
<dd>Same as in <b>FTFW</b> mode.  </dd>
</dl> <h3>Mode NOTRACK</h3>
<p>Is the most simple mode as it is based on a best effort replication protocol, ie. unreliable protocol. This protocol sends and receives the state information without performing any specific checking.</p>
<p>In this synchronization mode you may configure <b>DisableInternalCache</b>, <b>DisableExternalCache</b>, <b>CommitTimeout</b>, <b>PurgeTimeout</b> and <b>StartupResync</b>.</p>

<dl> 
<dt><b>DisableInternalCache &lt;yes|no&gt;</b></dt> 
<dd>This clause allows you to disable the internal cache. Thus, the synchronization messages are directly sent through the dedicated link. <p>This option is set to no by default.</p>  </dd> 
<dt><b>DisableExternalCache &lt;yes|no&gt;</b></dt> 
<dd>Same as in <b>FTFW</b> mode.  </dd> 
<dt><b>CommitTimeout &lt;seconds&gt;</b></dt> 
<dd>Same as in <b>FTFW</b> mode.  </dd> 
<dt><b>PurgeTimeout &lt;seconds&gt;</b></dt> 
<dd>Same as in <b>FTFW</b> mode.  </dd> 
<dt><b>StartupResync &lt;yes|no&gt;</b></dt> 
<dd>Same as in <b>FTFW</b> mode.  </dd>
</dl> <h3>MULTICAST</h3>
<p>This section indicates to <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> to use multicast as transport mechanism between nodes of the firewall cluster.</p>
<p>Please note you can specify more than one dedicated link. Thus, if one dedicated link fails, the daemon can fail-over to another. Note that adding more than one dedicated link does not mean that state-updates will be sent to all of them. There is only one active dedicated link at a given moment.</p>
<p>The <i>Default</i> keyword indicates that this interface will be selected as the initial dedicated link. You can have up to 4 redundant dedicated links.</p>
<p>Note: use different multicast groups for every redundant link.</p>
<p>Example:</p>
<pre>	Multicast Default {
		IPv4_address 225.0.0.51
		Group 3781
		IPv4_interface 192.168.100.101
		Interface eth3
		SndSocketBuffer 1249280
		RcvSocketBuffer 1249280
		Checksum on
	}
	Multicast {
		IPv4_address 225.0.0.51
		Group 3782
		IPv4_interface 192.168.100.102
		Interface eth4
		SndSocketBuffer 1249280
		RcvSocketBuffer 1249280
		Checksum on
	}</pre>

<dl> 
<dt><b>IPv4_address &lt;address&gt;</b></dt> 
<dd>Multicast address: The address that you use as destination in the synchronization messages. You do not have to add this IP to any of your existing interfaces. <p>Example: IPv4_address 255.0.0.50</p>  </dd> 
<dt><b>Group &lt;number&gt;</b></dt> 
<dd>The multicast group that identifies the cluster. <p>Example: Group 3780</p> <p>If any doubt, do not modify this value.</p>  </dd> 
<dt><b>IPv4_interface &lt;address&gt;</b></dt> 
<dd>IP address of the interface that you are going to use to send the synchronization messages. Remember that you must use a dedicated link for the synchronization messages. <p>Example: IPv4_interface 192.168.100.100</p>  </dd> 
<dt><b>Interface &lt;name&gt;</b></dt> 
<dd>The name of the interface that you are going to use to send the synchronization messages. <p>Example: Interface eth2</p>  </dd> 
<dt><b>SndSocketBuffer &lt;number&gt;</b></dt> 
<dd>This transport protocol sender uses a buffer to enqueue the packets that are going to be transmitted. The default size of this socket buffer is available at <b>/proc/sys/net/core/wmem_default</b>. <p>This value determines the chances to have an overrun in the sender queue. The overrun results in packet loss, thus, losing state information that would have to be retransmitted. If you notice some packet loss, you may want to increase the size of the buffer. The system default size is usually around ~100 KBytes which is fairly small for busy firewalls.</p> <p>Note: The <b>NOTRACK</b> protocol is best effort, it is really recommended to increase the buffer size.</p> <p>Example: SndSocketBuffer 1249280</p>  </dd> 
<dt><b>RcvSocketBuffer &lt;number&gt;</b></dt> 
<dd>This transport protocol receiver uses a buffer to enqueue the packets that the socket is pending to handle. The default size of this socket buffer is available at <b>/proc/sys/net/core/rmem_default</b>. <p>This value determines the chances to have an overrun in the receiver queue. The overrun results in packet loss, thus, losing state information that would have to be retransmitted. If you notice some packet loss, you may want to increase the size of the buffer. The system default size is usually around ~100 KBytes which is fairly small for busy firewalls.</p> <p>Note: The <b>NOTRACK</b> protocol is best effort, it is really recommended to increase the buffer size.</p> <p>Example: RcvSocketBuffer 1249280</p>  </dd> 
<dt><b>Checksum &lt;yes|no&gt;</b></dt> 
<dd>Enable/Disable message checksumming. This is a good property to achieve fault-tolerance. In case of doubt, use it.  </dd>
</dl> <h3>UDP</h3>
<p>This section indicates to <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> to use UDP as transport mechanism between nodes of the firewall cluster.</p>
<p>As in the <b>Multicast</b> configuration, you may specify several fail-over dedicated links using the <i>Default</i> keyword.</p>
<p>Example:</p>
<pre>	UDP {
		IPv4_address 172.16.0.1
		IPv4_Destination_Address 172.16.0.2
		Port 3781
		Interface eth3
		SndSocketBuffer 1249280
		RcvSocketBuffer 1249280
		Checksum on
	}</pre>

<dl> 
<dt><b>IPv4_address &lt;address&gt;</b></dt> 
<dd>UDP IPv4 address that this firewall uses to listen to events. <p>Example: IPv4_address 192.168.2.100</p>  </dd> 
<dt><b>IPv6_address &lt;address&gt;</b></dt> 
<dd>UDP IPv6 address that this firewall uses to listen to events. <p>Example: IPv6_address fe80::215:58ff:fe28:5a27</p>  </dd> 
<dt><b>IPv4_Destination_Address &lt;address&gt;</b></dt> 
<dd>Destination IPv4 UDP address that receives events, ie. the other firewall's dedicated link address. <p>Example: IPv4_Destination_Address 192.168.2.101</p>  </dd> 
<dt><b>IPv6_Destionation_Address &lt;address&gt;</b></dt> 
<dd>Destination IPv6 UDP address that receives events, ie. the other firewall's dedicated link address. <p>Example: IPv6_Destination_Address fe80::2d0:59ff:fe2a:775c</p>  </dd> 
<dt><b>Port &lt;number&gt;</b></dt> 
<dd>UDP port used <p>Example: Port 3780</p>  </dd> 
<dt><b>Interface &lt;name&gt;</b></dt> 
<dd>Same as in the <b>Multicast</b> transport protocol configuration.  </dd> 
<dt><b>SndSocketBuffer &lt;number&gt;</b></dt> 
<dd>Same as in the <b>Multicast</b> transport protocol configuration.  </dd> 
<dt><b>RcvSocketBuffer &lt;number&gt;</b></dt> 
<dd>Same as in the <b>Multicast</b> transport protocol configuration.  </dd> 
<dt><b>Checksum &lt;yes|no&gt;</b></dt> 
<dd>Same as in the <b>Multicast</b> transport protocol configuration.   </dd>
</dl> <h3>TCP</h3>
<p>You can also use Unicast TCP to propagate events.</p>
<p>If you combine this transport with the <b>NOTRACK</b> mode, it becomes reliable.</p>
<p>The TCP transport protocol can be configured in exactly the same way as the <b>UDP</b> transport protocol.</p>
<p>As in the <b>Multicast</b> configuration, you may specify several fail-over dedicated links using the <i>Default</i> keyword.</p>
<p>Example:</p>
<pre>	TCP {
		IPv6_address fe80::215:58ff:fe28:5a27
		IPv6_Destination_Address fe80::215:58ff:fe28:5a27
		Port 3781
		Interface eth2
		SndSocketBuffer 1249280
		RcvSocketBuffer 1249280
		Checksum yes
	}</pre>
 <h3>OPTIONS</h3>
<p>Other unsorted options that are related to the synchronization protocol or transport mechanism.</p>

<dl> 
<dt><b>TCPWindowTracking &lt;yes|no&gt;</b></dt> 
<dd>TCP state-entries have window tracking disabled by default, you can enable it with this option. As said, default is off. This feature requires a <b>Linux kernel &gt;= 2.6.36</b>.  </dd> 
<dt><b>ExpectationSync &lt;on|{ list }&gt;</b></dt> 
<dd>Set this option on if you want to enable the synchronization of expectations. You have to specify the list of helpers that you want to enable. <p>This feature requires a <b>Linux kernel &gt;= 3.5</b>.</p> <p>Example, sync all expectations:</p> <pre>	ExpectationSync on</pre> <p>Example, sync given expectations:</p> <pre>	ExpectationSync {
		ftp
		ras
		q.931
		h.245
		sip
	}</pre> <p>By default, this option is disabled.</p>  </dd>
</dl> <h2>GENERAL</h2>
<p>This top-level section contains generic configuration directives for the <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> daemon.</p>

<dl> 
<dt><b>Systemd &lt;yes|no&gt;</b></dt> 
<dd>Enable <b><a href="/docs/linux/man/1-systemd/">systemd</a>(1)</b> runtime support if <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> is compiled with the proper configuration. Then you can use a service unit of <i>Type=notify</i>. <p>Obviously, this requires the init of your system to be <b><a href="/docs/linux/man/1-systemd/">systemd</a>(1)</b>.</p> <p>Note: <b><a href="/docs/linux/man/1-systemd/">systemd</a>(1)</b> watchdog is supported as well.</p> <p>Example: Systemd yes</p> <p>By default runtime support is enabled if conntrackd was built with the systemd feature. Otherwise is off.</p>  </dd> 
<dt><b>Nice &lt;value&gt;</b></dt> 
<dd>Deprecated. Conntrackd ignores this option and it will be removed in the future. Please note that you can run <b><a href="/docs/linux/man/1-nice/">nice</a>(1)</b> and <b><a href="/docs/linux/man/1-renice/">renice</a>(1)</b> externally. Also note that <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> now uses by default a RT scheduler.  </dd> 
<dt><b>HashSize &lt;value&gt;</b></dt> 
<dd>Number of buckets in the cache hashtable. The bigger it is, the closer it gets to <i>O(1)</i> at the cost of consuming more memory. Read some documents about tuning hashtables for further reference. <p>Example: HashSize 32768</p>  </dd> 
<dt><b>HashLimit &lt;value&gt;</b></dt> 
<dd>Maximum number of conntracks, it should be double of <b>/proc/sys/net/netfilter/nf_conntrack_max</b> since the daemon may keep some dead entries cached for possible retransmission during state synchronization. <p>Example: HashLimit 131072</p>  </dd> 
<dt><b>LogFile &lt;yes|no|filename&gt;</b></dt> 
<dd>Enable <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> to log to a file. <p>Example: LogFile no</p> <p>Default is no. Default logfile is <b>/var/log/conntrackd.log</b>.</p>  </dd> 
<dt><b>Syslog &lt;yes|no|facility&gt;</b></dt> 
<dd>Enable connection logging via Syslog. If you set the facility, use the same as in the <b>Stats</b> section, otherwise you'll get a warning message. <p>Example: Syslog local0</p> <p>Default is off.</p>  </dd> 
<dt><b>Lockfile &lt;filename&gt;</b></dt> 
<dd>Lockfile to be used by <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> (absolute path). <p>Example: LockFile /var/lock/conntrack.lock</p> <p>Default is <b>/var/lock/conntrack.lock</b>.</p>  </dd> 
<dt><b>NetlinkBufferSize &lt;value&gt;</b></dt> 
<dd>Netlink event socket buffer size. If you do not specify this clause, the default buffer size value in <b>/proc/sys/net/core/rmem_default</b> is used. This default value is usually around <b>100 Kbytes</b> which is fairly small for busy firewalls. This leads to event message dropping and high CPU consumption. <p>Example: NetlinkBufferSize 2097152</p>  </dd> 
<dt><b>NetlinkBufferSizeMaxGrowth &lt;value&gt;</b></dt> 
<dd>The daemon doubles the size of the netlink event socket buffer size if it detects netlink event message dropping. This clause sets the maximum buffer size growth that can be reached. <p>Example: NetlinkBufferSizeMaxGrowth 8388608</p>  </dd> 
<dt><b>NetlinkOverrunResync &lt;yes|no|value&gt;</b></dt> 
<dd>If the daemon detects that Netlink is dropping state-change events, it automatically schedules a resynchronization against the Kernel after 30 seconds (default value). Resynchronizations are expensive in terms of CPU consumption since the daemon has to get the full kernel state-table and purge state-entries that do not exist anymore. <p>Note: Be careful of setting a very small value here.</p> <p>Example: NetlinkOverrunResync yes</p> <p>The default value is <b>30</b> seconds. If not specified, the daemon assumes that this option is enabled and uses the default value.</p>  </dd> 
<dt><b>NetlinkEventsReliable &lt;yes|no&gt;</b></dt> 
<dd>If you want reliable event reporting over Netlink, set on this option. If you set on this clause, it is a good idea to set off <b>NetlinkOverrunResync</b>. <p>You need <b>Linux Kernel &gt;= 2.6.31</b> for this option to work.</p> <p>Example: NetlinkEventsReliable yes</p> <p>This option is off by default.</p>  </dd> 
<dt><b>PollSecs &lt;seconds&gt;</b></dt> 
<dd>By default, the daemon receives state updates following an event-driven model. You can modify this behaviour by switching to polling mode with this clause. <p>This clause tells <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> to dump the states in the kernel every N seconds. With regards to synchronization mode, the polling mode can only guarantee that long-lifetime states are recovered. The main advantage of this method is the reduction in the state replication at the cost of reducing the chances of recovering connections.</p> <p>Example: PollSecs 15</p>  </dd> 
<dt><b>EventIterationLimit &lt;value&gt;</b></dt> 
<dd>The daemon prioritizes the handling of state-change events coming from the core. With this clause, you can set the maximum number of state-change events (those coming from kernel-space) that the daemon will handle after which it will handle other events coming from the network or userspace. <p>A low value improves interactivity (in terms of real-time behaviour) at the cost of extra CPU consumption.</p> <p>Example: EventIterationLimit 100</p> <p>Default (if not set) is 100.</p>  </dd>
</dl> <h3>UNIX</h3>
<p>Unix socket configuration. This socket is used by <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> to listen to external commands like `<i>conntrackd -k</i>' or `<i>conntrackd -n</i>'.</p>
<p>Example:</p>
<pre>	UNIX {
		Path /var/run/conntrackd.ctl
	}</pre>

<dl> 
<dt><b>Path &lt;filename&gt;</b></dt> 
<dd>Absolute path to the Unix socket. <p>Example: Path /var/run/conntrackd.ctl</p>  </dd> 
<dt><b>Backlog &lt;value&gt;</b></dt> 
<dd>Deprecated option.  </dd>
</dl> <h3>FILTER</h3>
<p>Event filtering. This clause allows you to filter certain traffic.</p>
<p>There are currently three filter-sets: <b>Protocol</b>, <b>Address</b> and <b>State</b>. The filter is attached to an action that can be: <b>Accept</b> or <b>Ignore</b>. Thus, you can define the event filtering policy of the filter-sets in positive or negative logic depending on your needs.</p>
<p>You can select if <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> filters the event messages from user-space or kernel-space. The kernel-space event filtering saves some CPU cycles by avoiding the copy of the event message from kernel-space to user-space. The kernel-space event filtering is preferred, however, you require a <b>Linux kernel &gt;= 2.6.29</b> to filter from kernel-space.</p>
<p>The syntax for this section is: <b>Filter From &lt;from&gt; { }</b>.</p>
<p>If you want to select kernel-space event filtering, use the keyword <b>Kernelspace</b> instead of <b>Userspace</b>.</p>
<p>Example:</p>
<pre>	Filter From Userspace {
		Protocol Accept {
			TCP
			SCTP
			DCCP
		}
		Address Ignore {
			IPv4_address 127.0.0.1
			IPv6_address ::1
		}
		State Accept {
			ESTABLISHED CLOSED TIME_WAIT CLOSE_WAIT for TCP
		}
	}</pre>

<dl> 
<dt><b>Protocol &lt;policy&gt; { &lt;protocols list&gt; }</b></dt> 
<dd>Accept only certain protocols: You may want to replicate the state of flows depending on their layer 4 protocol. <p>Policy is one of <b>Accept</b> or <b>Ignore</b>.</p> <p>Protocols are: <b>TCP</b>, <b>SCTP</b>, <b>DCCP</b>, <b>UDP</b>, <b>ICMP</b> and <b>IPv6-ICMP</b>.</p> <p>The <b>ICMP</b> and <b>IPv6-ICMP</b> protocols require a <b>Linux kernel &gt;= 2.6.31</b>.</p> <p>Example:</p> <pre>	Protocol Accept {
		TCP
		SCTP
		DCCP
	}</pre>  </dd> 
<dt><b>Address &lt;policy&gt; { &lt;addresses list&gt; }</b></dt> 
<dd>Ignore traffic for a certain set of IP's: Usually all the IP assigned to the firewall since local traffic must be ignored, only forwarded connections are worth to replicate. <p>Note that these values depends on the local IPs that are assigned to the firewall.</p> <p>You may specify several <b>IPv4_address</b> and/or <b>IPv6_address</b> directives. You can also specify networks in CIDR format.</p> <p>Policy is one of <b>Accept</b> or <b>Ignore</b>.</p> <p>Example:</p> <pre>	Address Ignore {
		IPv4_address 127.0.0.1 # loopback
		IPv4_address 192.168.0.100 # virtual IP 1
		IPv4_address 192.168.1.100 # virtual IP 2
		IPv4_address 192.168.100.100 # dedicated link ip
		IPv4_address 192.168.0.0/24
		IPv6_address ::1
	}</pre>  </dd> 
<dt><b>State &lt;policy&gt; { &lt;states list&gt; for TCP }</b></dt> 
<dd>Filter by flow state. This option introduces a trade-off in the replication: it reduces CPU consumption at the cost of having lazy backup firewall replicas. <p>Note: only affects TCP flows.</p> <p>The existing TCP states are: <b>SYN_SENT</b>, <b>SYN_RECV</b>, <b>ESTABLISHED</b>, <b>FIN_WAIT</b>, <b>CLOSE_WAIT</b>, <b>LAST_ACK</b>, <b>TIME_WAIT</b>, <b>CLOSED</b> and <b>LISTEN</b>.</p> <p>Policy is one of <b>Accept</b> or <b>Ignore</b>.</p> <p>Example:</p> <pre>	State Accept {
		ESTABLISHED CLOSED TIME_WAIT CLOSE_WAIT for TCP
	}</pre>  </dd>
</dl> <h3>SCHEDULER</h3>
<p>Select a different scheduler for the daemon, you can select between <b>RR</b> and <b>FIFO</b> and the process priority.</p>
<p>Using a RT scheduler reduces the chances to overrun the Netlink buffer and <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> uses by default <b>RR</b> unless <b>FIFO</b> is selected. See <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a>(2)</b> for more information.</p>
<p>Example:</p>
<pre>	Scheduler {
		Type FIFO
		Priority 99
	}</pre>

<dl> 
<dt><b>Type &lt;type&gt;</b></dt> 
<dd>Supported values are <b>RR</b> or <b>FIFO</b>. <p>Default: RR</p>  </dd> 
<dt><b>Priority &lt;value&gt;</b></dt> 
<dd>Value of the scheduler priority. Minimum is 0, maximum is 99. <p>Default: 99 (as returned by <b><a href="/docs/linux/man/2-sched_get_priority_max/">sched_get_priority_max</a>(2)</b> for <b>SCHED_RR</b>)</p>  </dd>
</dl> <h2>STATS</h2>
<p>This top-level section indicates <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> to work as a statistic collector for the nf_conntrack linux kernel subsystem.</p>

<dl> 
<dt><b>LogFile &lt;yes|no|filename&gt;</b></dt> 
<dd>If you enable this option, the daemon writes the information about destroyed connections to a logfile. <p>Default is no. Default filename is <b>/var/log/conntrackd-stats.log</b>.</p>  </dd> 
<dt><b>NetlinkEventsReliable &lt;yes|no&gt;</b></dt> 
<dd>If you want reliable event reporting over Netlink, set on this option. If you set on this clause, it is a good idea to set off <b>NetlinkOverrunResync</b>. This requires <b>Linux kernel &gt;= 2.6.31</b>. <p>Default is no.</p>  </dd> 
<dt><b>Syslog &lt;yes|no|facility&gt;</b></dt> 
<dd>Enable connection logging via Syslog. If you set the facility, use the same as in the <b>General</b> section, otherwise you'll get a warning message. <p>Example: Syslog local0</p> <p>Default is no.</p>  </dd>
</dl> <h2>HELPER</h2>
<p>Note: this configuration is very advanced and has nothing to do with synchronization or stats collection.</p>
<p>This top-level section indicates <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> to inject user-space helpers into the nf_conntrack linux kernel subsystem. It will result in the nf_conntrack engine sending connections to userspace for further processing.</p>
<p>Before this, you have to make sure you have registered the given user-space helper stub.</p>
<p>Example:</p>
<pre>	% nfct add helper ftp inet tcp</pre>
<p>Each user-space helper should be registered using a Type section, which are named this way:</p>
<pre>	<b>Type &lt;name&gt; &lt;af&gt; &lt;transport&gt;</b></pre>
<p>Examples:</p>

<pre>Helper {
	Type ftp inet tcp {
		QueueNum 0
		QueueLen 10240
		Policy ftp {
			ExpectMax 1
			ExpectTimeout 300
		}
	}
	Type rpc inet tcp {
		QueueNum 1
		QueueLen 10240
		Policy rpc {
			ExpectMax 1
			ExpectTimeout 300
		}
	}
	Type rpc inet udp {
		QueueNum 2
		QueueLen 10240
		Policy rpc {
			ExpectMax 1
			ExpectTimeout 300
		}
	}
	Type tns inet tcp {
		QueueNum 3
		QueueLen 10240
		Policy tns {
			ExpectMax 1
			ExpectTimeout 300
		}
	}
	Type dhcpv6 inet6 udp {
		QueueNum 4
		QueueLen 10240
		Policy dhcpv6 {
			ExpectMax 1
			ExpectTimeout 300
		}
	}
	Type ssdp inet udp {
		QueueNum 5
		QueueLen 10240
		Policy ssdp {
			ExpectMax 1
			ExpectTimeout 300
		}
	}
}</pre>
<p>Parameters inside the <b>Type</b> section:</p>

<dl> 
<dt><b>QueueNum &lt;number&gt;</b></dt> 
<dd>Set NFQUEUE number you want to use to receive traffic from the kernel. <p>Example: QueueNum 0</p>  </dd> 
<dt><b>QueueLen &lt;number&gt;</b></dt> 
<dd>Maximum number of packets waiting in the queue to receive a verdict from user-space. <p>Rise value if you hit the following error message:</p> <pre>	&quot;nf_queue: full at X entries, dropping packet(s)&quot;</pre> <p>Default is 1024.</p> <p>Example: QueueLen 10240</p>  </dd> 
<dt><b>Policy &lt;name&gt; { }</b></dt> 
<dd>Set the expectation policy for the given helper. <p>This sub-section contains 2 directives: <b>ExpectMax &lt;number&gt;</b> (maximum number of simultaneous expectations) and <b>ExpecTimeout &lt;seconds&gt;</b> (maximum living time for one expectation).</p>  </dd>
</dl> <h2>COMPLETE EXAMPLES</h2>
<p>Find below some real-life working examples.</p>
 <h3>STATS EXAMPLE</h3>
<p>This configuration example tells <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> to work as a stats collector.</p>

<pre>Stats {
	LogFile yes
	NetlinkEventsReliable no
	Syslog yes
}
General {
	Systemd yes
	HashSize 8192
	HashLimit 65535
	Syslog yes
	LockFile /var/lock/conntrack.lock
	UNIX {
		Path /var/run/conntrackd.ctl
	}
	NetlinkBufferSize 262142
	NetlinkBufferSizeMaxGrowth 655355
	Filter {
		Protocol Accept {
			TCP
			UDP
		}
		Address Ignore {
			IPv4_address 127.0.0.1
			IPv6_address ::1
		}
	}
}</pre>
 <h3>SYNC EXAMPLE 1</h3>
<p>This example configures synchronization in <b>FTFW</b> mode with <b>Multicast</b> transport.</p>
<p>It includes common general configuration as well.</p>
<p>Note: this is one of the recommended setups for <b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8)</b> in a firewall cluster environment.</p>

<pre>Sync {
	Mode FTFW {
		ResendQueueSize 131072
		PurgeTimeout 60
		ACKWindowSize 300
		DisableExternalCache no
	}
	Multicast {
		IPv4_address 225.0.0.50
		Group 3780
		IPv4_interface 192.168.100.100
		Interface eth2
		SndSocketBuffer 1249280
		RcvSocketBuffer 1249280
		Checksum yes
	}
	Multicast Default {
		IPv4_address 225.0.0.51
		Group 3781
		IPv4_interface 192.168.100.101
		Interface eth3
		SndSocketBuffer 1249280
		RcvSocketBuffer 1249280
		Checksum yes
	}
	Options {
		TCPWindowTracking no
		ExpectationSync yes
	}
}
General {
	Systemd yes
	HashSize 32768
	HashLimit 131072
	LogFile yes
	Syslog no
	LockFile /var/lock/conntrack.lock
	UNIX {
		Path /var/run/conntrackd.ctl
	}
	NetlinkBufferSize 2097152
	NetlinkBufferSizeMaxGrowth 8388608
	NetlinkOverrunResync yes
	NetlinkEventsReliable no
	EventIterationLimit 100
	Filter From Userspace {
		Protocol Accept {
			TCP
			SCTP
			DCCP
		}
		Address Ignore {
			IPv4_address 127.0.0.1
			IPv4_address 192.168.100.0/24
			IPv6_address ::1
		}
	}
}</pre>
 <h3>SYNC EXAMPLE 2</h3>
<p>This example configures synchronization in <b>NOTRACK</b> mode with <b>TCP</b> transport.</p>
<p>It includes common general configuration as well.</p>

<pre>Sync {
	Mode NOTRACK {
		DisableInternalCache yes
		DisableExternalCache yes
	}
	TCP {
		IPv4_address 192.168.2.100
		IPv4_Destination_Address 192.168.2.101
		Port 3780
		Interface eth2
		SndSocketBuffer 1249280
		RcvSocketBuffer 1249280
		Checksum yes
	}
	Options {
		TCPWindowTracking no
		ExpectationSync yes
	}
}
General {
	Systemd yes
	HashSize 32768
	HashLimit 131072
	LogFile yes
	Syslog no
	LockFile /var/lock/conntrack.lock
	UNIX {
		Path /var/run/conntrackd.ctl
	}
	NetlinkBufferSize 2097152
	NetlinkBufferSizeMaxGrowth 8388608
	NetlinkOverrunResync yes
	NetlinkEventsReliable no
	EventIterationLimit 100
	Filter From Userspace {
		Protocol Accept {
			TCP
			SCTP
			DCCP
		}
		Address Ignore {
			IPv4_address 127.0.0.1
			IPv4_address 192.168.0.0/16
			IPv6_address ::1
		}
		State Accept {
			ESTABLISHED CLOSED TIME_WAIT CLOSE_WAIT for TCP
		}
	}
}</pre>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-conntrackd/">conntrackd</a>(8),</b> <b><a href="/docs/linux/man/8-conntrack/">conntrack</a>(8),</b> <b><a href="/docs/linux/man/8-nfct/">nfct</a>(8),</b> <b>http://conntrack-tools.netfilter.org/manual.html</b></p>
 <h2>AUTHOR</h2>
<p>Pablo Neira Ayuso wrote and maintains the conntrackd tool.</p>
<p>This manual page was written by Arturo Borrero Gonzalez &lt;arturo@debian.org&gt; based on the conntrackd tarball config examples.</p>
<p>Please send bug reports to &lt;netfilter-devel@lists.netfilter.org&gt;. Subscription is required.</p>
<p>This documentation is free/libre under the terms of the GPLv2+.</p>

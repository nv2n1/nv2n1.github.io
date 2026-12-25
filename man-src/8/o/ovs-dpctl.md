---
title: "ovs-dpctl(8)"
name: "ovs-dpctl"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovs-dpctl/"
description: "ovs-dpctl – administer Open vSwitch datapaths"
---

<p>ovs-dpctl – administer Open vSwitch datapaths</p> <h2>SYNOPSIS</h2>
<pre><code>ovs-dpctl [options] command [switch]
    [args...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ovs-dpctl</b> program can create, modify, and delete Open vSwitch datapaths. A single machine may host any number of datapaths.</p>
<p>This program works only with datapaths that are implemented outside of <b>ovs-vswitchd</b> itself, such as the Linux kernel datapath. To manage datapaths that are integrated into <b>ovs-vswitchd</b>, such as the userspace (<b>netdev</b>) datapath, use <b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8) to invoke the <b>dpctl/*</b> commands, which are documented in <b><a href="/docs/linux/man/8-ovs-vswitchd/">ovs-vswitchd</a></b>(8).</p>
<p>A newly created datapath is associated with only one network device, a virtual network device sometimes called the datapath's ``local port''. A newly created datapath is not, however, associated with any of the host's other network devices. To intercept and process traffic on a given network device, use the <b>add-if</b> command to explicitly add that network device to the datapath.</p>
<p>If <b><a href="/docs/linux/man/8-ovs-vswitchd/">ovs-vswitchd</a></b>(8) is in use, use <b><a href="/docs/linux/man/8-ovs-vsctl/">ovs-vsctl</a></b>(8) instead of <b>ovs-dpctl</b>.</p>
<p>Most <b>ovs-dpctl</b> commands that work with datapaths take an argument that specifies the name of the datapath. Datapath names take the form [<i>type</i><b>@</b>]<i>name</i>, where <i>name</i> is the network device associated with the datapath's local port. If <i>type</i> is given, it specifies the datapath provider of <i>name</i>, otherwise the default provider <b>system</b> is assumed.</p>
<p>The following commands manage datapaths. Do not use commands to add or remove or modify datapaths if <b>ovs-vswitchd</b> is running because this interferes with <b>ovs-vswitchd</b>'s own datapath management.</p>
<dl> 
<dt><b>add-dp </b><i>dp</i> [<i>netdev</i>[<b>,</b><i>option</i>]...]</dt> 
<dd>Creates datapath <i>dp</i>, with a local port also named <i>dp</i>. This will fail if a network device <i>dp</i> already exists.</dd>
<dd>If <i>netdev</i>s are specified, <b>ovs-dpctl</b> adds them to the new datapath, just as if <b>add-if</b> was specified.</dd></dl>
<dl> 
<dt><b>del-dp </b><i>dp</i></dt> 
<dd>Deletes datapath <i>dp</i>. If <i>dp</i> is associated with any network devices, they are automatically removed.</dd> 
<dt><b>add-if </b><i>dp netdev</i>[<b>,</b><i>option</i>]...</dt> 
<dd>Adds each <i>netdev</i> to the set of network devices datapath <i>dp</i> monitors, where <i>dp</i> is the name of an existing datapath, and <i>netdev</i> is the name of one of the host's network devices, e.g. <b>eth0</b>. Once a network device has been added to a datapath, the datapath has complete ownership of the network device's traffic and the network device appears silent to the rest of the system.</dd>
<dd>A <i>netdev</i> may be followed by a comma-separated list of options. The following options are currently supported:</dd></dl> <dl> 
<dt><b>type=</b><i>type</i></dt> 
<dd>Specifies the type of port to add. The default type is <b>system</b>.</dd> 
<dt><b>port_no=</b><i>port</i></dt> 
<dd>Requests a specific port number within the datapath. If this option is not specified then one will be automatically assigned.</dd> 
<dt><i>key</i><b>=</b><i>value</i></dt> 
<dd>Adds an arbitrary key-value option to the port's configuration.</dd>
</dl> <dl> 
 
<dd><b>ovs-vswitchd.conf.db</b>(5) documents the available port types and options.</dd> 
<dt><b>set-if </b><i>dp port</i>[<b>,</b><i>option</i>]...</dt> 
<dd>Reconfigures each <i>port</i> in <i>dp</i> as specified. An <i>option</i> of the form <i>key</i><b>=</b><i>value</i> adds the specified key-value option to the port or overrides an existing key's value. An <i>option</i> of the form <i>key</i><b>=</b>, that is, without a value, deletes the key-value named <i>key</i>. The type and port number of a port cannot be changed, so <b>type</b> and <b>port_no</b> are only allowed if they match the existing configuration.</dd>
</dl>
<dl> 
<dt><b>del-if </b><i>dp netdev</i>...</dt> 
<dd>Removes each <i>netdev</i> from the list of network devices datapath <i>dp</i> monitors.</dd> 
<dt><b>dump-dps</b></dt> 
<dd>Prints the name of each configured datapath on a separate line.</dd> 
<dt>[<b>-s</b> | <b>--statistics</b>] <b>show </b>[<i>dp</i>...]</dt> 
<dd>Prints a summary of configured datapaths, including their datapath numbers and a list of ports connected to each datapath. (The local port is identified as port 0.) If <b>-s</b> or <b>--statistics</b> is specified, then packet and byte counters are also printed for each port.</dd>
<dd>The datapath numbers consists of flow stats and mega flow mask stats.</dd> 
 
<dd>The &quot;lookups&quot; row displays three stats related to flow lookup triggered by processing incoming packets in the datapath. &quot;hit&quot; displays number of packets matches existing flows. &quot;missed&quot; displays the number of packets not matching any existing flow and require user space processing. &quot;lost&quot; displays number of packets destined for user space process but subsequently dropped before reaching userspace. The sum of &quot;hit&quot; and &quot;miss&quot; equals to the total number of packets datapath processed.</dd> 
 
<dd>The &quot;flows&quot; row displays the number of flows in datapath.</dd> 
 
<dd>The &quot;masks&quot; row displays the mega flow mask stats. This row is omitted for datapath not implementing mega flow. &quot;hit&quot; displays the total number of masks visited for matching incoming packets. &quot;total&quot; displays number of masks in the datapath. &quot;hit/pkt&quot; displays the average number of masks visited per packet; the ratio between &quot;hit&quot; and total number of packets processed by the datapath.</dd> 
 
<dd>If one or more datapaths are specified, information on only those datapaths are displayed. Otherwise, <b>ovs-dpctl</b> displays information about all configured datapaths.</dd></dl> <h3>DATAPATH FLOW TABLE DEBUGGING COMMANDS</h3>
<p>The following commands are primarily useful for debugging Open vSwitch. The flow table entries (both matches and actions) that they work with are not OpenFlow flow entries. Instead, they are different and considerably simpler flows maintained by the Open vSwitch kernel module. Do not use commands to add or remove or modify datapath flows if <b>ovs-vswitchd</b> is running because it interferes with <b>ovs-vswitchd</b>'s own datapath flow management. Use <b><a href="/docs/linux/man/8-ovs-ofctl/">ovs-ofctl</a></b>(8), instead, to work with OpenFlow flow entries.</p>
<p>The <i>dp</i> argument to each of these commands is optional when exactly one datapath exists, in which case that datapath is the default. When multiple datapaths exist, then a datapath name is required.</p>
<dl> 
<dt>[<b>-m </b>| <b>--more</b>] [<b>--names </b>| <b>--no-names</b>] <b>dump-flows</b> [<i>dp</i>] [<b>filter=</b><i>filter</i>] [<b>type=</b><i>type</i>] [<b>pmd=</b><i>pmd</i>]</dt> 
<dd>Prints to the console all flow entries in datapath <i>dp</i>'s flow table. Without <b>-m</b> or <b>--more</b>, output omits match fields that a flow wildcards entirely; with <b>-m</b> or <b>--more</b>, output includes all wildcarded fields.</dd>
</dl>
<dl> 
 
<dd>If <b>filter=</b><i>filter</i> is specified, only displays the flows that match the <i>filter</i>. <i>filter</i> is a flow in the form similar to that accepted by <b><a href="/docs/linux/man/8-ovs-ofctl/">ovs-ofctl</a></b>(8)'s <b>add-flow</b> command. (This is not an OpenFlow flow: besides other differences, it never contains wildcards.) The <i>filter</i> is also useful to match wildcarded fields in the datapath flow. As an example, <b>filter='tcp,tp_src=100'</b> will match the datapath flow containing '<b>tcp(src=80/0xff00,dst=8080/0xff)</b>'.</dd> 
 
<dd>If <b>pmd=</b><i>pmd</i> is specified, only displays flows of the specified pmd. Using <b>pmd=</b><i>-1</i> will restrict the dump to flows from the main thread. This option is only supported by the <b>userspace datapath</b>.</dd> 
 
<dd>If <b>type=</b><i>type</i> is specified, only displays flows of the specified types. This option supported only for <b>ovs-appctl dpctl/dump-flows</b>. <i>type</i> is a comma separated list, which can contain any of the following: <br/> <b>ovs</b> - displays flows handled in the ovs dp <br/> <b>tc</b> - displays flows handled in the tc dp <br/> <b>dpdk</b> - displays flows fully offloaded by dpdk <br/> <b>offloaded</b> - displays flows offloaded to the HW <br/> <b>non-offloaded</b> - displays flows not offloaded to the HW <br/> <b>partially-offloaded</b> - displays flows where only part of their proccessing is done in HW <br/> <b>all</b> - displays all the types of flows</dd> 
 
<dd>By default all the types of flows are displayed. <b>ovs-dpctl</b> always acts as if the <b>type</b> was <i>ovs</i>.</dd> 
<dt><b>add-flow</b> [<i>dp</i>] <i>flow actions</i></dt> 

</dl>
<dl> 
<dt>[<b>--clear</b>] [<b>--may-create</b>] [<b>-s</b> | <b>--statistics</b>] <b>mod-flow</b> [<i>dp</i>] <i>flow actions</i></dt> 
<dd>Adds or modifies a flow in <i>dp</i>'s flow table that, when a packet matching <i>flow</i> arrives, causes <i>actions</i> to be executed.</dd>
<dd>The <b>add-flow</b> command succeeds only if <i>flow</i> does not already exist in <i>dp</i>. Contrariwise, <b>mod-flow</b> without <b>--may-create</b> only modifies the actions for an existing flow. With <b>--may-create</b>, <b>mod-flow</b> will add a new flow or modify an existing one.</dd> 
 
<dd>If <b>-s</b> or <b>--statistics</b> is specified, then <b>mod-flow</b> prints the modified flow's statistics. A flow's statistics are the number of packets and bytes that have passed through the flow, the elapsed time since the flow last processed a packet (if ever), and (for TCP flows) the union of the TCP flags processed through the flow.</dd> 
 
<dd>With <b>--clear</b>, <b>mod-flow</b> zeros out the flow's statistics. The statistics printed if <b>-s</b> or <b>--statistics</b> is also specified are those from just before clearing the statistics.</dd> 
 
<dd>NOTE: <i>flow</i> and <i>actions</i> do not match the syntax used with <b><a href="/docs/linux/man/8-ovs-ofctl/">ovs-ofctl</a></b>(8)'s <b>add-flow</b> command.</dd> 
 
<dd><b>Usage Examples</b></dd></dl> <p>Forward ARP between ports 1 and 2 on datapath myDP:</p>
<dl> 
 
<dd>ovs-dpctl add-flow myDP \ <br/> &quot;in_port(1),eth(),eth_type(0x0806),arp()&quot; 2</dd> 
 
<dd>ovs-dpctl add-flow myDP \ <br/> &quot;in_port(2),eth(),eth_type(0x0806),arp()&quot; 1</dd>
</dl>
<p>Forward all IPv4 traffic between two addresses on ports 1 and 2:</p>
<dl> 
 
<dd>ovs-dpctl add-flow myDP \ <br/> &quot;in_port(1),eth(),eth_type(0x800),\ <br/> ipv4(src=172.31.110.4,dst=172.31.110.5)&quot; 2</dd> 
 
<dd>ovs-dpctl add-flow myDP \ <br/> &quot;in_port(2),eth(),eth_type(0x800),\ <br/> ipv4(src=172.31.110.5,dst=172.31.110.4)&quot; 1</dd>
</dl> <dl> 
<dt><b>add-flows</b> [<i>dp</i>] <i>file</i></dt> 
 
<dt><b>mod-flows</b> [<i>dp</i>] <i>file</i></dt> 
 
<dt><b>del-flows</b> [<i>dp</i>] <i>file</i></dt> 
<dd>Reads flow entries from <i>file</i> (or <b>stdin</b> if <i>file</i> is <b>-</b>) and adds, modifies, or deletes each entry to the datapath. Each flow specification (e.g., each line in <i>file</i>) may start with <b>add</b>, <b>modify</b>, or <b>delete</b> keyword to specify whether a flow is to be added, modified, or deleted. A flow specification without one of these keywords is treated based on the used command. All flow modifications are executed as individual transactions in the order specified.</dd> 
<dt>[<b>-s</b> | <b>--statistics</b>] <b>del-flow</b> [<i>dp</i>] <i>flow</i></dt> 
<dd>Deletes the flow from <i>dp</i>'s flow table that matches <i>flow</i>. If <b>-s</b> or <b>--statistics</b> is specified, then <b>del-flow</b> prints the deleted flow's statistics.</dd> 
<dt>[<b>-m </b>| <b>--more</b>] [<b>--names </b>| <b>--no-names</b>] <b>get-flow</b> [<i>dp</i>] ufid:<i>ufid</i></dt> 
<dd>Fetches the flow from <i>dp</i>'s flow table with unique identifier <i>ufid</i>. <i>ufid</i> must be specified as a string of 32 hexadecimal characters.</dd>
</dl>
<dl> 
<dt><b>del-flows</b> [<i>dp</i>]</dt> 
<dd>Deletes all flow entries from datapath <i>dp</i>'s flow table.</dd>
</dl> <h3>DATAPATH FLOW CACHE COMMANDS</h3>
<p>The following commands are useful for debugging and configuring the datapath flow cache settings.</p>
<dl> 
<dt><b>cache-get-size</b> [<i>dp</i>]</dt> 
<dd>Prints the current cache sizes to the console.</dd> 
<dt><b>cache-set-size</b> <i>dp</i> <i>cache</i> <i>size</i></dt> 
<dd>Set the <i>dp</i>'s specific <i>cache</i> to the given <i>size</i>. The cache name can be found by using the <b>cache-get-size</b> command.</dd>
</dl> <h3>CONNECTION TRACKING TABLE COMMANDS</h3>
<p>The following commands are useful for debugging and configuring the connection tracking table in the datapath.</p>
<p>The <i>dp</i> argument to each of these commands is optional when exactly one datapath exists, in which case that datapath is the default. When multiple datapaths exist, then a datapath name is required.</p>
<p><b>N.B.</b>(Linux specific): the <i>system</i> datapaths (i.e. the Linux kernel module Open vSwitch datapaths) share a single connection tracking table (which is also used by other kernel subsystems, such as iptables, nftables and the regular host stack). Therefore, the following commands do not apply specifically to one datapath.</p>
<dl> 
<dt><b>ipf-set-enabled</b> [<i>dp</i>] <b>v4</b>|<b>v6</b></dt> 
 
<dt><b>ipf-set-disabled</b> [<i>dp</i>] <b>v4</b>|<b>v6</b></dt> 
<dd>Enables or disables IP fragmentation handling for the userspace connection tracker. Either <b>v4</b> or <b>v6</b> must be specified. Both IPv4 and IPv6 fragment reassembly are enabled by default. Only supported for the userspace datapath.</dd> 
<dt><b>ipf-set-min-frag</b> [<i>dp</i>] <b>v4</b>|<b>v6</b> <i>minfrag</i></dt> 
<dd>Sets the minimum fragment size (L3 header and data) for non-final fragments to <i>minfrag</i>. Either <b>v4</b> or <b>v6</b> must be specified. For enhanced DOS security, higher minimum fragment sizes can usually be used. The default IPv4 value is 1200 and the clamped minimum is 400. The default IPv6 value is 1280, with a clamped minimum of 400, for testing flexibility. The maximum fragment size is not clamped, however, setting this value too high might result in valid fragments being dropped. Only supported for userspace datapath.</dd> 
<dt><b>ipf-set-max-nfrags</b> [<i>dp</i>] <i>maxfrags</i></dt> 
<dd>Sets the maximum number of fragments tracked by the userspace datapath connection tracker to <i>maxfrags</i>. The default value is 1000 and the clamped maximum is 5000. Note that packet buffers can be held by the fragmentation module while fragments are incomplete, but will timeout after 15 seconds. Memory pool sizing should be set accordingly when fragmentation is enabled. Only supported for userspace datapath.</dd> 
<dt>[<b>-m</b> | <b>--more</b>] <b>ipf-get-status</b> [<i>dp</i>]</dt> 
<dd>Gets the configuration settings and fragment counters associated with the fragmentation handling of the userspace datapath connection tracker. With <b>-m</b> or <b>--more</b>, also dumps the IP fragment lists. Only supported for userspace datapath.</dd> 
<dt>[<b>-m</b> | <b>--more</b>] [<b>-s</b> | <b>--statistics</b>] <b>dump-conntrack</b> [<i>dp</i>] [<b>zone=</b><i>zone</i>]</dt> 
<dd>Prints to the console all the connection entries in the tracker used by <i>dp</i>. If <b>zone=</b><i>zone</i> is specified, only shows the connections in <i>zone</i>. With <b>--more</b>, some implementation specific details are included. With <b>--statistics</b> timeouts and timestamps are added to the output.</dd> 
<dt><b>dump-conntrack-exp</b> [<i>dp</i>] [<b>zone=</b><i>zone</i>]</dt> 
<dd>Prints to the console all the expectation entries in the tracker used by <i>dp</i>. If <b>zone=</b><i>zone</i> is specified, only shows the expectations in <i>zone</i>. Only supported for userspace datapath.</dd> 
<dt><b>flush-conntrack</b> [<i>dp</i>] [<b>zone=</b><i>zone</i>] [<i>ct-origin-tuple</i> [<i>ct-reply-tuple</i>]]</dt> 
<dd>Flushes the connection entries in the tracker used by <i>dp</i> based on <i>zone</i> and connection tracking tuple <i>ct-origin-tuple</i>. If <i>ct-tuple</i> is not provided, flushes all the connection entries. If <b>zone</b>=<i>zone</i> is specified, only flushes the connections in <i>zone</i>.</dd>
<dd>If <i>ct-[orig|reply]-tuple</i> is provided, flushes the connection entry specified by <i>ct-[orig|reply]-tuple</i> in <i>zone</i>. The zone defaults to 0 if it is not provided. The userspace connection tracker requires flushing with the original pre-NATed tuple and a warning log will be otherwise generated. The tuple can be partial and will remove all connections that are matching on the specified fields. In order to specify only <i>ct-reply-tuple</i>, provide empty string as <i>ct-origin-tuple</i>.</dd> 
 
<dd>Note: Currently there is a limitation for matching on ICMP, in order to partially match on ICMP parameters the <i>ct-[orig|reply]-tuple</i> has to include either source or destination IP.</dd> 
 
<dd>An example of an IPv4 ICMP <i>ct-[orig|reply]-tuple</i>:</dd> 
 
<dd>&quot;ct_nw_src=10.1.1.1,ct_nw_dst=10.1.1.2,ct_nw_proto=1,icmp_type=8,icmp_code=0,icmp_id=10&quot;</dd> 
 
<dd>An example of an IPv6 TCP <i>ct-[orig|reply]-tuple</i>:</dd> 
 
<dd>&quot;ct_ipv6_src=fc00::1,ct_ipv6_dst=fc00::2,ct_nw_proto=6,ct_tp_src=1,ct_tp_dst=2&quot;</dd></dl>
<dl> 
<dt>[<b>-m</b> | <b>--more</b>] <b>ct-stats-show</b> [<i>dp</i>] [<b>zone=</b><i>zone</i>]</dt> 
<dd>Displays the number of connections grouped by protocol used by <i>dp</i>. If <b>zone=</b><i>zone</i> is specified, numbers refer to the connections in <i>zone</i>. With <b>--more</b>, groups by connection state for each protocol.</dd> 
<dt><b>ct-bkts</b> [<i>dp</i>] [<b>gt=</b><i>threshold</i>]</dt> 
<dd>For each conntrack bucket, displays the number of connections used by <i>dp</i>. If <b>gt=</b><i>threshold</i> is specified, bucket numbers are displayed when the number of connections in a bucket is greater than <i>threshold</i>.</dd> 
<dt><b>ct-set-maxconns</b> [<i>dp</i>] <i>maxconns</i></dt> 
<dd>Sets the maximum limit of connection tracker entries to <i>maxconns</i> on <i>dp</i>. This can be used to reduce the processing load on the system due to connection tracking or simply limiting connection tracking. If the number of connections is already over the new maximum limit request then the new maximum limit will be enforced when the number of connections decreases to that limit, which normally happens due to connection expiry. Only supported for userspace datapath.</dd> 
<dt><b>ct-get-maxconns</b> [<i>dp</i>]</dt> 
<dd>Prints the maximum limit of connection tracker entries on <i>dp</i>. Only supported for userspace datapath.</dd> 
<dt><b>ct-get-nconns</b> [<i>dp</i>]</dt> 
<dd>Prints the current number of connection tracker entries on <i>dp</i>. Only supported for userspace datapath.</dd> 
<dt><b>ct-enable-tcp-seq-chk</b> [<i>dp</i>]</dt> 
 
<dt><b>ct-disable-tcp-seq-chk</b> [<i>dp</i>]</dt> 
<dd>Enables or disables TCP sequence checking. When set to disabled, all sequence number verification is disabled, including for TCP resets. This is similar, but not the same as 'be_liberal' mode, as in Netfilter. Disabling sequence number verification is not an optimization in itself, but is needed for some hardware offload support which might offer some performance advantage. Sequence number checking is enabled by default to enforce better security and should only be disabled if required for hardware offload support. This command is only supported for the userspace datapath.</dd> 
<dt><b>ct-get-tcp-seq-chk</b> [<i>dp</i>]</dt> 
<dd>Prints whether TCP sequence checking is enabled or disabled on <i>dp</i>. Only supported for the userspace datapath.</dd> 
<dt><b>ct-set-sweep-interval</b> [<i>dp</i>] <i>ms</i></dt> 
<dd>Sets the sweep interval. Only supported for the userspace datapath.</dd> 
<dt><b>ct-get-sweep-interval</b> [<i>dp</i>]</dt> 
<dd>Prints the current sweep interval in ms. Only supported for the userspace datapath.</dd> 
<dt><b>ct-set-limits</b> [<i>dp</i>] [<b>default=</b><i>default_limit</i>] [<b>zone=</b><i>zone</i>,<b>limit=</b><i>limit</i>]...</dt> 
<dd>Sets the maximum allowed number of connections in a connection tracking zone. A specific <i>zone</i> may be set to <i>limit</i>, and multiple zones may be specified with a comma-separated list. If a per-zone limit for a particular zone is not specified in the datapath, it defaults to the default per-zone limit. A default zone may be specified with the <b>default=</b><i>default_limit</i> argument. Initially, the default per-zone limit is unlimited. An unlimited number of entries may be set with <b>0</b> limit.</dd> 
<dt><b>ct-del-limits</b> [<i>dp</i>] <b>zone=</b><i>zone[,zone]</i>...</dt> 
<dd>Deletes the connection tracking limit for <i>zone</i>. Multiple zones may be specified with a comma-separated list.</dd> 
<dt><b>ct-get-limits</b> [<i>dp</i>] [<b>zone=</b><i>zone</i>[<b>,</b><i>zone</i>]...]</dt> 
<dd>Retrieves the maximum allowed number of connections and current counts per-zone. If <i>zone</i> is given, only the specified zone(s) are printed. If no zones are specified, all the zone limits and counts are provided. The command always displays the default zone limit.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b></dt> 
<dd></dd> 
<dt><b>--timeout=</b><i>secs</i></dt> 
<dd>Limits <b>ovs-dpctl</b> runtime to approximately <i>secs</i> seconds. If the timeout expires, <b>ovs-dpctl</b> will exit with a <b>SIGALRM</b> signal.</dd> 
<dt><b>-v</b>[<i>spec</i>]</dt> 
<dd></dd> 
<dt><b>--verbose=</b>[<i>spec</i>]</dt> 
<dd>Sets logging levels. Without any <i>spec</i>, sets the log level for every module and destination to <b>dbg</b>. Otherwise, <i>spec</i> is a list of words separated by spaces or commas or colons, up to one from each category below:</dd>
</dl> <ul> <li>A valid module name, as displayed by the <b>vlog/list</b> command on <b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8), limits the log level change to the specified module.</li> <li><b>syslog</b>, <b>console</b>, or <b>file</b>, to limit the log level change to only to the system log, to the console, or to a file, respectively. (If <b>--detach</b> is specified, <b>ovs-dpctl</b> closes its standard file descriptors, so logging to the console will have no effect.)</li> <li><b>off</b>, <b>emer</b>, <b>err</b>, <b>warn</b>, <b>info</b>, or <b>dbg</b>, to control the log level. Messages of the given severity or higher will be logged, and messages of lower severity will be filtered out. <b>off</b> filters out all messages. See <b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8) for a definition of each log level.</li>
</ul> <dl> 
 
<dd>Case is not significant within <i>spec</i>.</dd> 
 
<dd>Regardless of the log levels set for <b>file</b>, logging to a file will not take place unless <b>--log-file</b> is also specified (see below).</dd> 
 
<dd>For compatibility with older versions of OVS, <b>any</b> is accepted as a word but has no effect.</dd> 
<dt><b>-v</b></dt> 
<dd></dd> 
<dt><b>--verbose</b></dt> 
<dd>Sets the maximum logging verbosity level, equivalent to <b>--verbose=dbg</b>.</dd> 
<dt><b>-vPATTERN:</b><i>destination</i><b>:</b><i>pattern</i></dt> 
<dd></dd> 
<dt><b>--verbose=PATTERN:</b><i>destination</i><b>:</b><i>pattern</i></dt> 
<dd>Sets the log pattern for <i>destination</i> to <i>pattern</i>. Refer to <b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8) for a description of the valid syntax for <i>pattern</i>.</dd> 
<dt><b>-vFACILITY:</b><i>facility</i></dt> 
<dd></dd> 
<dt><b>--verbose=FACILITY:</b><i>facility</i></dt> 
<dd>Sets the RFC5424 facility of the log message. <i>facility</i> can be one of <b>kern</b>, <b>user</b>, <b>mail</b>, <b>daemon</b>, <b>auth</b>, <b>syslog</b>, <b>lpr</b>, <b>news</b>, <b>uucp</b>, <b>clock</b>, <b>ftp</b>, <b>ntp</b>, <b>audit</b>, <b>alert</b>, <b>clock2</b>, <b>local0</b>, <b>local1</b>, <b>local2</b>, <b>local3</b>, <b>local4</b>, <b>local5</b>, <b>local6</b> or <b>local7</b>. If this option is not specified, <b>daemon</b> is used as the default for the local system syslog and <b>local0</b> is used while sending a message to the target provided via the <b>--syslog-target</b> option.</dd>
</dl>
<dl> 
<dt><b>--log-file</b>[<b>=</b><i>file</i>]</dt> 
<dd>Enables logging to a file. If <i>file</i> is specified, then it is used as the exact name for the log file. The default log file name used if <i>file</i> is omitted is <b>/var/log/openvswitch/ovs-dpctl.log</b>.</dd>
</dl>
<dl> 
<dt><b>--syslog-target=</b><i>host</i><b>:</b><i>port</i></dt> 
<dd>Send syslog messages to UDP <i>port</i> on <i>host</i>, in addition to the system syslog. The <i>host</i> must be a numerical IP address, not a hostname.</dd> 
<dt><b>--syslog-method=</b><i>method</i></dt> 
<dd>Specify <i>method</i> how syslog messages should be sent to syslog daemon. Following forms are supported:</dd>
</dl> <ul> <li><b>libc</b>, use libc <b>syslog()</b> function. Downside of using this options is that libc adds fixed prefix to every message before it is actually sent to the syslog daemon over <b>/dev/log</b> UNIX domain socket.</li> <li><b>unix:</b><i>file</i>, use UNIX domain socket directly. It is possible to specify arbitrary message format with this option. However, <b>rsyslogd 8.9</b> and older versions use hard coded parser function anyway that limits UNIX domain socket use. If you want to use arbitrary message format with older <b>rsyslogd</b> versions, then use UDP socket to localhost IP address instead.</li> <li><b>udp:</b><i>ip</i>:<i>port</i>, use UDP socket. With this method it is possible to use arbitrary message format also with older <b>rsyslogd</b>. When sending syslog messages over UDP socket extra precaution needs to be taken into account, for example, syslog daemon needs to be configured to listen on the specified UDP port, accidental iptables rules could be interfering with local syslog traffic and there are some security considerations that apply to UDP sockets, but do not apply to UNIX domain sockets.</li> <li><b>null</b>, discards all messages logged to syslog.</li>
</ul> <dl> 
 
<dd>The default is taken from the <b>OVS_SYSLOG_METHOD</b> environment variable; if it is unset, the default is <b>libc</b>.</dd> 
<dt><b>-h</b></dt> 
<dd></dd> 
<dt><b>--help</b></dt> 
<dd>Prints a brief help message to the console.</dd> 
<dt><b>-V</b></dt> 
<dd></dd> 
<dt><b>--version</b></dt> 
<dd>Prints version information to the console.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8), <b><a href="/docs/linux/man/8-ovs-vswitchd/">ovs-vswitchd</a></b>(8)</p>

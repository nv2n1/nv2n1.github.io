---
title: "ha.cf(5)"
name: "ha-cf"
section: "5"
letter: "h"
url: "/docs/linux/man/5-ha-cf/"
description: "ha.cf – Configuration file for the Heartbeat cluster messaging layer"
---

<p>ha.cf – Configuration file for the Heartbeat cluster messaging layer</p> <h2>DESCRIPTION</h2>
<p>/etc/ha.d/ha.cf is read by <b><a href="/docs/linux/man/8-heartbeat/">heartbeat</a></b>(8) upon node start-up. It lists the communication facilities enabled between nodes, enables or disables certain features, and optionally lists the cluster nodes by host name.</p>
<p>This file can safely be made world readable, but should be writable only by root.</p> <h2>GLOBAL DIRECTIVES</h2>
<p>Some directives in ha.cf are global in nature. The order of these global options is important in configuring the ha.cf file, since each directive is interpreted as it is encountered in ha.cf.</p>
<p>These directives are <b>use_logd</b> and <b>udpport</b>. It is recommended that these be placed first in the ha.cf file when they are entered.</p>
<p>Other directives in this category are <b>baud</b>, <b>logfacility</b>, <b>logfile</b>, and <b>debugfile</b>, but those directives are deprecated and should no longer be used.</p> <h2>SUPPORTED DIRECTIVES</h2>
<p>The following directives are supported in ha.cf (listed here in alphabetical order):</p>
<p><b>apiauth</b></p>
<p>This directive specifies what users and/or groups are allowed to connect to a specific API group name. The syntax is simple:</p> <pre>apiauth apigroupname [uid=uid1,uid2 ...] [gid=gid1,gid2 ...]</pre> <p>You can specify either a uid list, or a gid list, or both. However you must specify either a uid list or a gid list. If you include both a uid list and a gid list, then a process is authorized to connect to that API group if if it is either in the uid-list or it is in the gid-list.</p>
<p>The API group name default has special meaning. If it is specified, it will be used for authorizing clients without any API group name, and all client groups not identified by any other apiauth directive.</p>
<p>Unless you specify otherwise in the ha.cf file, certain services will be provided default authorizations as follows:</p>
<p><b>Table 1. Default service authorizations</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Service</b></td> <td><b>Default apiauth</b></td> </tr> <tr> <td>ipfail</td> <td>uid=hacluster</td> </tr> <tr> <td>ccm</td> <td>gid=haclient</td> </tr> <tr> <td>ping</td> <td>gid=haclient</td> </tr> <tr> <td>cl_status</td> <td>gid=haclient</td> </tr> <tr> <td>lha-snmpagent</td> <td>uid=root</td> </tr> <tr> <td>crmd</td> <td>uid=hacluster</td> </tr>
</table>
 <p><b>autojoin</b> <br/>
</p>
<p>The autojoin directive enables nodes to join automatically just by communicating with the cluster, hence not requiring node directives in the ha.cf file. Since our communication is normally strongly authenticated, only nodes which know the cluster key can join (automatically or otherwise).</p><p>The values you can give for the autojoin directive have the following meanings:</p>

<p>•none: disables automatic joining.</p>

<p>•other: allows nodes other than ourself who are not listed in ha.cf to join automatically. In other words, our node has to be listed in ha.cf, but other nodes do not.</p>

<p>•any: allows any node to join automatically without being listed in ha.cf, even the current node.</p>
<p>Note that the set of nodes currently considered part of the cluster is kept in the hostcache file. With autojoin enabled, the node directive is no longer authoritative - the hostcache file is.</p> <p><b>bcast</b></p>
<p>The bcast directive is used to configure which interfaces Heartbeat sends UDP broadcast traffic on. More than one interface can be specified on the line. The udpport directive is used to configure which port is used for these broadcast communications if the udpport directive is specified before the bcast directive, otherwise the default port will be used. A couple of sample bcast lines are shown below.</p> <pre>bcast eth0 eth1  # on Linux systems
bcast le0        # for Solaris systems</pre> 
<p><br/>
<b>Note</b>
<br/>
Broadcast links are not supported in Pacemaker clusters on BSD systems.</p> <p><b>compression</b></p>
<p>The compression directive sets which compression method will be used when a message is big and compression is needed.</p><p>It could be either zlib or bz2, depending on whether you have the corresponding library in the system. You can check /usr/lib/heartbeat/plugins/compress, to see what compression module is available. Requires cluster-glue &gt;= 1.0.10.</p>
<p>If this directive is not set, there will be no compression.</p> <p><b>compression_threshold</b></p>
<p>The compression_threshold directive sets the threshold to compress a message, e.g. if the threshold is 1, then any message with size greater than 1 KB will be compressed. The default is 2 (KB). This directive only makes sense if you have set the compression directive.</p>
<p><b>conn_logd_time</b></p>
<p>The conn_logd_time directive specifies the time Heartbeat will reconnect to the logging daemon if the connection between Heartbeat and the logging daemon is broken. The conn_logd_time is specified according to the Heartbeat time syntax, for example:</p> <pre>conn_logd_time 60 #60 seconds</pre> <p>The default is 60 seconds.</p>

<p><br/>
<b>Note</b>
<br/>
Heartbeat will not automatically reconnect to the logging daemon. It only tries to reconnect when it needs to log a message and conn_logd_time have passed since the last attempt to connect.</p> <p><b>coredumps</b></p>
<p>The coredumps directive tells Heartbeat to do things to enable making core dumps - should it need to dump core.</p><p>The allowed values are <b>true</b> and <b>false</b>.</p> <p><b>crm</b></p>
<p>historical, for Cluster Resource Manager, now an alias to <b>pacemaker</b></p>
<p><b>pacemaker</b></p>
<p>Enables the Pacemaker cluster manager. For historical reasons, the default for this option is <b>off</b>; however, it should always be set to <b>respawn</b>.</p><p>When set to <b>respawn</b>, the directive automatically implies, with proper search paths, something similar to:</p>
 <pre>apiauth cib             uid=hacluster
apiauth crmd            uid=hacluster
apiauth stonithd        uid=root
apiauth stonithd-ng     uid=root
apiauth attrd           uid=hacluster
apiauth pingd           uid=root
respawn hacluster       ccm
respawn hacluster       cib
respawn root		stonithd
respawn root		lrmd
respawn hacluster       attrd
respawn hacluster       pengine
respawn hacluster       crmd</pre> <p><b>crm_daemon_dir</b></p>
<p>The paths where heartbeat looks first for pacemaker daemons (cib, lrmd, stonithd, pengine, attd, crmd, see above). If not set, uses /usr/libexec/pacemaker. Always falls back to /usr/libexec/heartbeat. (both hardcoded at compile time). If any daemon is not found or inaccessible at startup time, this is treated as a configuration error and startup fails.</p>
<p><b>crmd_spawns_pengine</b></p>
<p>If pacemaker crmd spawns the pengine (policy engine daemon) itself, it sometimes &quot;forgets&quot; to kill the pengine on shutdown, which later may confuse the system after cluster restart. &quot;crmd_spawns_pengine off&quot; tells the system that Heartbeat is supposed to control the pengine directly.</p>
<p><b>deadtime</b></p>
<p>The deadtime directive is used to specify how quickly Heartbeat should decide that a node in a cluster is dead. Setting this value too low will cause the system to falsely declare itself dead. Setting it too high will delay takeover after the failure of a node in the cluster.</p>
<p><b>debug</b></p>
<p>The debug directive is used to set the level of debugging in effect in the system. Production systems should have their debug level set to zero (i.e., turned off). This is the default. Legal values of the debug option are between 0-255. The most useful values are between 0 (off) and 3. Setting the debug level greater than 1 can have an adverse effect on the size of your log files, and on the system's ability to send heartbeats at rapid rates, thus affecting the cluster reliability.</p><p>The debug level of the system can also be specified on the command line using the -d option. Additionally, the debug level of the system can be dynamically changed by sending the heartbeat process SIGUSR1 and SIGUSR2 signals. SIGUSR1 raises the debug level, and SIGUSR2 lowers it.</p> <p><b>hbgenmethod</b> time|file</p>
<p>The hbgenmethod directive specifies how Heartbeat should compute its current generation number for communications. This is a specialized and obscure directive, used mainly in firewalls which have no local disk, and other devices which do not have a method of storing data persistently across reboots. It defaults to storing the Heartbeat generations in a file. Generation numbers are used by Heartbeat for replay attack protection.</p>
<p><br/>
<b>Warning</b>
<br/>
If one specifies the time method, there are certain possible cases where troubles can arise. If a machine restarts Heartbeat and its local time of day clock is less than or equal to than the value of the time of day clock when Heartbeat last started, then that node will be unable to join the cluster.</p> <p><b>initdead</b></p>
<p>The initdead parameter is used to set the time that it takes to declare a cluster node dead when Heartbeat is first started. This parameter generally needs to be set to a higher value, because experience suggests that it sometimes takes operating systems many seconds for their communication systems before they operate correctly. initdead is specified according to the Heartbeat time syntax. A sample initdead value is shown below:</p> <pre>initdead 30</pre> <p>In some switched network environments, switches engage in a spanning tree algorithm whenever a NIC connects to a port. This can take a long time to complete, and it is only necessary if the NIC being connected is another switch. If this is the case, you may be able to configure certain NICs as not being switches and shrink the connection delay significantly. If not, you'll need to raise initdead to make this problem go away.</p>
<p>If this is set too low, you'll see one node declare the other as dead.</p> <p><b>keepalive</b></p>
<p>The keepalive directive sets the interval between heartbeat packets. It is specified according to the Heartbeat time syntax.</p>
<p><b>logfacility</b></p>
<p>The logfacility is used to tell Heartbeat which syslog logging facility it should use for logging its messages.</p><p>The possible values for logfacility vary by operating system, but some of the most common ones are {auth, authpriv, daemon, syslog, user, local0, local1, local2, local3, local4, local5, local6, local7}.</p>
<p>A sample logfacility directive is shown below:</p>
 <pre>logfacility local7</pre> <p>If you want to disable logging to syslog:</p>
 <pre>logfacility none</pre> <p><b>mcast</b></p>
<p>The mcast directive is used to configure a multicast communication path. The syntax of an mcast directive is:</p> <pre>mcast dev mcast-group udp-port ttl 0</pre> 
<p>•dev - IP device to send/rcv heartbeats on</p>

<p>•mcast-group - multicast group to join (class D multicast address 224.0.0.0 - 239.255.255.255). For most Heartbeat uses, you should chose from &quot;The IPv4 Organization Local Scope -- 239.192.0.0/14&quot;.</p>
<p><br/>
<b>Do not use reserved or well known multicast addresses.</b>
<br/>
You likely would seriously confuse a lot of network devices.</p> 
<p>•port - UDP port to sendto/rcvfrom (set this to the same value as udpport)</p>

<p>•ttl - the ttl value for outbound heartbeats. This affects how far the multicast packet will propagate. (0-255). Set to 1 for the current subnet. Must be greater than zero.</p>
<p>A sample mcast directive is shown below:</p>
 <pre>mcast eth0 239.0.0.1 694 1 0</pre> <p><b>mcast6</b></p>
<p>The mcast6 directive is to configure an IPv6 multicast communication path. The syntax of an mcast directive is:</p> <pre>mcast6 [device] [mcast6 group] [port] [mcast6 hops] [mcast6 loop]</pre> <p>For example, using link-local scope with some &quot;transient&quot; group:</p>
 <pre>mcast6 eth0 ff12::1:2:3:4 694 1 0</pre> 
<p>•device - IP device to send/rcv heartbeats on</p>

<p>•mcast6 group - multicast group to join. Refer to http://tools.ietf.org/html/rfc3513#section-2.7 for valid and reserved IPv6 multicast addresses.</p><p>For most heartbeat uses, addresses should be taken from:</p>
 <pre>ff12::/16</pre> <p>Plausibility checking code during config file parsing will reject some, but will probably not be able to catch all unsuitable addresses. Please understand the IPv6 multicast addressing scheme first.</p>

<p><br/>
<b>Do not use reserved or well known multicast addresses.</b>
<br/>
You likely would seriously confuse a lot of network devices.</p> 
<p>•port - UDP port to sendto/rcvfrom</p>

<p>•mcast6 hops - affects how far the multicast packet will propagate (sockopt: IPV6_MULTICAST_HOPS). (0-4). Set to 1 for link-local.</p>

<p>•loop - sockopt IPV6_MULTICAST_LOOP; always set to 0</p> <p><b>msgfmt</b> classic|netstring</p>
<p>The msgfmt directive specifies the format Heartbeat uses in wire.</p>
<p>•classic - Heartbeat will convert a message into a string and transmit in wire. Binary values are converted with a base64 library.</p>

<p>•netstring - Binary messages will be transmitted directly. This is more efficient since it avoids conversion between string and binary values.</p>
<p>When in doubt, leave the default (classic).</p> <p><b>node</b></p>
<p>The node directive tells what machines are in the cluster. The syntax of the node directive is simple:</p> <pre>node nodename1 nodename2 ...</pre> <p>Node names in the directive must match the &quot;uname -n&quot; of that machine.</p>
<p>You can declare multiple node names in one directive. You can also use the directive multiple times. Normally every node in the cluster must be listed in the ha.cf file, including the current node, unless the autojoin directive is enabled.</p>
<p>The node directive is not completely authoritative with regard to nodes heartbeat will communicate with. If a node has ever been added in the past, it will tend to remain in the hostcache file more until it's manually removed.</p> <p><b>realtime</b> on|off</p>
<p>The realtime directive specifies whether or not Heartbeat should try and take advantage of the operating system's realtime scheduling features. When enabled, Heartbeat will lock itself into memory, and raise its priority to a realtime priority (as set by the rtprio directive). This feature is mainly used for debugging various kinds of loops which might otherwise cripple the system and impair debugging them.</p><p>The default is on.</p> <p><b>rtprio</b></p>
<p>The rtprio directive is used to specify the priority at which Heartbeat runs. It does not need to be specified unless other realtime priority programs are also running on the system. The minimum and maximum values for this field can be determined from the sched_get_priority_min(SCHED_FIFO) and sched_get_priority_max(SCHED_FIFO) calls respectively. The default value for rtprio is halfway between the minimum and maximum values.</p><p>A sample rtprio directive is shown below:</p>
 <pre>rtprio 5</pre> <p><b>ucast</b></p>
<p>The ucast directive configures Heartbeat to communicate over a UDP unicast communications link. The udpport directive is used to configure which port is used for these unicast communications if the udpport directive is specified before the ucast directive, otherwise the default port will be used.</p><p>The general syntax of a ucast directive is:</p>
 <pre>ucast dev peer-ip-address</pre> <p>Where dev is the device to use when talking to the peer, and peer-ip-address is the IP address we will send packets to.</p>
<p>A sample ucast directive is shown below:</p>
 <pre>ucast eth0 10.10.10.133</pre> <p>This directive will cause us to send packets to 10.10.10.133 over interface eth0.</p>
<p>Note that ucast directives which go to the local machine are effectively ignored. This allows the ha.cf directives on all machines to be identical.</p> <p><b>ucast6</b></p>
<p>The ucast6 directive configures Heartbeat to communicate over a IPv6 UDP unicast communications link. The udpport directive is used to configure which port is used for these unicast communications if the udpport directive is specified before the ucast directive, otherwise the default port will be used.</p><p>The general syntax of a ucast6 directive is:</p>
 <pre>ucast dev peer-ipv6-address</pre> <p>Where dev is the device to use when talking to the peer, and peer-ip-address is the IP address we will send packets to.</p>
<p>A sample ucast directive is shown below:</p>
 <pre>ucast6  eth1 fe80::5054:ff:fe29:3949</pre> <p>This directive will cause us to send packets to the specified (in this example: link-local) address via the specified interface.</p>
<p>As the sockets will be bound to the specified interface, you have to ensure the specified address is in fact reachable via that interface.</p>
<p>For link-local addresses, you may explicitly specify the &quot;scope-id&quot; (in the example you would add %eth1 to the address). If you do, it has to match the device. If you leave it off, the specified device name is implied.</p>
<p>Note that ucast6 directives which go to the local machine are effectively ignored. This allows the ha.cf directives on all machines to be identical.</p> <p><b>udpport</b></p>
<p>The udpport directive specifies which port Heartbeat will use for its UDP intra-cluster communication. There are two common reasons for overriding this value: there are multiple bcast clusters on the same subnet, or this port is already in use in accordance with some locally-established policy.</p><p>The default value for this parameter is the the port ha-cluster in /etc/services (if present), or 694 if port ha-cluster is not in /etc/services. 694 is the IANA registered port number for Heartbeat (a.k.a. ha-cluster).</p>
<p>A sample udpport directive is shown below.</p>
 <pre>udpport 694</pre> <p>You have to configure udpport (in ha.cf) <i>before</i> you configure ucast or bcast, if not heartbeat will use the default port (694).</p>

<p><br/>
<b>Note</b>
<br/>
Due to a specification error in the syntax of the mcast directive, this directive does not apply to mcast communications.</p> <p><b>use_logd</b> on|off</p>
<p>The use_logd directive specifies whether Heartbeat logs its messages through logging daemon or not.</p><p>If the logging daemon is used, all log messages will be sent through IPC to the logging daemon, which then writes them into log files. In case the logging daemon dies (for whatever reason), a warning message will be logged and all messages will be written to log files directly.</p>
<p>If the logging daemon is used, logfile/debugfile/logfacility in this file are not meaningful any longer. You should check the config file for logging daemon (the default is /etc/logd.cf).</p>
<p>If use_logd is not used, all log messages will be written to log files directly.</p>
<p>The logging daemon is started/stopped in heartbeat script.</p>
<p>Setting use_logd to &quot;on&quot; is recommended.</p> <p><b>uuidfrom</b></p>
<p>In the normal case, heartbeat generates a UUID for each node in the system as a way of uniquely identifying a node - even if it should change nodenames. This UUID is typically stored in the file /var/lib/heartbeat/hb_uuid.</p><p>For certain kinds of installations (those booting from CDs or other read-only media), it is impossible for heartbeat to save a generated to disk as it normally does. In these cases, one can use the uuidfrom directive to instruct heartbeat to use the nodename as though it were a UUID, by specifying uuidfrom nodename.</p>
<p>All possible legal uuidfrom directives are shown below.</p>
 <pre>uuidfrom file
uuidfrom nodename</pre> <p><b>warntime</b></p>
<p>The warntime directive is used to specify how quickly Heartbeat should issue a &quot;late heartbeat&quot; warning.</p><p>The warntime value is specified according to the HeartbeatTimeSyntax. A sample warntime specification is shown below.</p>
 <pre>warntime 10    # 10 seconds</pre> <p>The warntime directive is important for tuning deadtime</p> <h2>DEPRECATED DIRECTIVES</h2>
<p>The following directives are interpreted by the configuration file parser for historical reasons, but should be considered deprecated and should no longer be used.</p>
<p><b>auto_failback</b></p>
<p>In legacy Heartbeat clusters, the auto_failback option would determine whether a resource would automatically fail back to its &quot;primary&quot; node, or remain on whatever node is serving it until that node fails, or an administrator intervenes. The possible values for auto_failback were:</p>
<p>•on - enable automatic failbacks</p>

<p>•off - disable automatic failback</p>

<p>•legacy - enable automatic failbacks in systems where all nodes in the cluster do not yet support the auto_failback option.</p>
<p>This option has been replaced the configurable failback policies in Pacemaker, and should no longer be used.</p> <p><b>baud</b></p>
<p>The baud directive is used to set the speed for serial communications. Any of the following speeds can be specified, provided they are supported by your operating system: 9600, 19200, 38400, 57600, 115200, 230400, 460800. The default speed is 19200.</p><p>This option is obsolete as serial links should not be used in Pacemaker clusters.</p> <p><b>deadping</b></p>
<p>The deadping directive is used to specify how quickly Heartbeat should decide that a ping node in a cluster is dead. Setting this value too low will cause the system to falsely declare the ping node dead. Setting it too high will delay detection of communication failure.</p><p>This feature has been replaced by the more flexible pingd resource agent in Pacemaker, and should no longer be used.</p> <p><b>debugfile</b></p>
<p>The debugfile directive specifies the file Heartbeat will write debug messages to.</p><p>This directive is ignored when <b>use_logd</b> is specified. Enabling <b>use_logd</b> is the recommended approach.</p> <p><b>hbaping</b></p>
<p>Hbaping directives are given to declare fiber channel devices as ping nodes.</p><p>This directive was never fully supported in Heartbeat (requiring manual modifications to the code base) and should not be used.</p> <p><b>hopfudge</b></p>
<p>The hopfudge directive controls how many nodes a packet can be forwarded through before it is thrown away in the worst case. However, the hopfudge value is added to the number of nodes in the system. It defaults to 1.</p><p>This option applies to serial links only, which are deprecated.</p> <p><b>logfile</b></p>
<p>The logfile directive configures a log file. All non-debug messages from Heartbeat will go into this file.</p><p>This directive is ignored when <b>use_logd</b> is specified. Enabling <b>use_logd</b> is the recommended approach.</p> <p><b>ping</b></p>
<p>Ping directives are given to declare ping nodes to Heartbeat. The syntax of the ping directive is simple:</p> <pre>ping ip-address ...</pre> <p>Each IP address listed in a ping directive is considered to be independent. That is, connectivity to each node is considered to be equally important.</p>
<p>In order to declare that a group of nodes are equally qualified for a particular function, and that the presence of any of them indicates successful communication, use the ping_group directive.</p>
<p>This feature has been replaced by the more flexible pingd resource agent in Pacemaker, and should no longer be used.</p> <p><b>ping_group</b></p>
<p>Ping group directives are given to declare a group ping node to Heartbeat. syntax of the ping_group directive is as follows:</p> <pre>ping_group group-name ip-address ...</pre> <p>Each IP address listed in a ping_group directive is considered to be related, and connectivity to any one node is considered to be connectivity to the group.</p>
<p>A ping group is considered by Heartbeat to be a single cluster node (group-name). The ability to communicate with any of the group members means that the group-name member is reachable. This is useful when (for example) two different routers may be used to contact the internet, depending on which is up, or when finding an appropriate reliable single ping node is difficult.</p>
<p>This feature has been replaced by the more flexible pingd resource agent in Pacemaker, and should no longer be used.</p> <p><b>respawn</b></p>
<p>The respawn directive is used to specify a program to run and monitor while it runs. If this program exits with anything other than exit code 100, it will be automatically restarted. The first parameter is the user id to run the program under, and the second parameter is the program to run. Subsequent parameters will be given to the program as arguments.</p><p>This functionality was primarily designed for the legacy ipfail program, which has been replaced by the more flexible pingd resource agent in Pacemaker. Thus, this directive should no longer be used, except when it is implicitly generated by <b>pacemaker yes</b>.</p> <p><b>serial</b></p>
<p>The serial directive tells Heartbeat to use the specified serial port(s) for its communication. The parameters to the serial directive are the names of tty devices suitable for opening without waiting for carrier first. On Linux, those ports are typically named /dev/ttySX.</p><p>A few sample serial directives are shown below:</p>
 <pre>serial /dev/ttyS0 /dev/ttyS1     # Linux
serial /dev/cuaa0                # FreeBSD
serial /dev/cua/a                # Solaris</pre> <p>The baud directive is used to configure the baud rate for the port(s) if the baud directive is specified before the serial directive, otherwise the default baud rate will be used.</p>
<p>Using this option is <i>strongly</i> discouraged in Pacemaker clusters, as its CIB updates can easily hit practical message size limits for serial links, with undefined results.</p> <p><b>stonith</b></p>
<p>The stonith directive is used to configure Heartbeat's legacy STONITH configuration. It assumes you're going to put in a STONITH configuration file on each machine in the cluster to configure the (single) STONITH device that this node will use to reset the other node in the cluster.</p><p>This functionality has been replaced by STONITH agents in Pacemaker.</p> <p><b>stonith_host</b></p>
<p>The stonith_host directive is used to configure Heartbeat's (release 1 only), STONITH configuration. With this directive, you put all the STONITH configuration information for the devices in your cluster in the ha.cf file, rather than in a separate file.</p><p>This functionality has been replaced by STONITH agents in Pacemaker.</p> <p><b>traditional_compression</b> on|off</p>
<p>This directive enables traditional compression (messages are compressed as a whole, including message header information). Defaults to off. Pacemaker clusters with significant number of node/resources may need to enable this, because Pacemaker not always chose to send compressible payload field types. If uncompressed packet sizes exceed maximum message size, this method may be tried implicitly as a fallback, even if switched off. You should combine this with a sufficiently high compression_threshold. May impact real time performance.</p>
<p><b>watchdog</b></p>
<p>The watchdog directive configures Heartbeat to use a watchdog device. In some circumstances, a watchdog device can be used in place of a STONITH device. In any case, it is a reasonable thing to configure if you don't have a STONITH device, or if you wish, in addition to your STONITH device.</p><p>It is the purpose of a watchdog device to shut the machine down if Heartbeat does not hear its own heartbeats as often as it thinks it should. This keeps things like scheduler bugs from becoming split-brain configurations.</p>
<p>The general syntax of a watchdog directive is:</p>
 <pre>watchdog watchdog-device-name</pre> <p>A sample watchdog directive is shown below:</p>
 <pre>watchdog /dev/watchdog</pre> <p>The most common watchdog device currently used with general Linux systems is the softdog device. The softdog device is a software-based watchdog device and is usually referred to as /dev/watchdog - although like most UNIX devices, this is a convention not a rule.</p>
<p>This functionality has been replaced by cluster self-monitoring and STONITH resource agents in Pacemaker. This directive should no longer be used.</p> <h2>REQUIRED DIRECTIVES</h2>
<p>The following directives must always be present in ha.cf:</p>

<p>•At least one communication topology directive (<b>bcast</b>, <b>mcast</b>, or <b>ucast</b>);</p>

<p>•Either one or more <b>node</b> directives, or <b>autojoin any</b>.</p> <h2>EXAMPLE</h2>
<p>Below is an example ha.cf for a 2-node Pacemaker cluster with redundant network communication paths:</p>
 <pre># understood time specifications:
#  2          | 2 seconds
#  1.7        | 1.7 seconds
#  2000ms     | 2 seconds
#  1700ms     | 1.7 seconds
keepalive  1
warntime   6
deadtime  10
initdead 120 # your choice.
# debug 1 # or more
# Or use kill -USR1 to increase at runtime, USR2 to decrease.
# LOGGING: your choice.
#
# Note: if you want pacemaker to NOT write any log file at all,
# you may need to explicitly use: logfile /dev/null
# (and use a recent cluster glue!)
#
# logfile /var/log/ha.log
# debugfile /var/log/ha-debug.log
# logfacility local7
# or use logd, which is configured in /etc/logd.cf
# use_logd on
mcast eth0 239.192.0.42 694 1 0
ucast eth1 10.0.0.7
ucast eth1 10.0.0.8
node alice
node bob
compression bz2
compression_threshold 20
traditional_compression on
# if you want to pass certain environments to child processes (pacemaker),
# you could do:
# env logpriority=debug
# Where to look for pacemaker daemons first.
# Use if you use a different pacemaker path:
# crm_daemon_dir /usr/libexec/pacemaker
# If pacemaker crmd spawns the pengine itself,
# it sometimes &quot;forgets&quot; to kill the pengine on shutdown,
# which later may confuse the system after cluster restart.
# Tell the system that Heartbeat is supposed to control the pengine directly.
crmd_spawns_pengine off
pacemaker respawn</pre> <h2>AUTHORS</h2>
<p><b>Alan Robertson</b> &lt;alanr@unix.sh&gt;</p>
<p>heartbeat, original Wiki page</p>
<p><b>Lars Ellenberg</b> &lt;lars.ellenberg@linbit.com&gt;</p>
<p>Heartbeat Maintainer; code fixes; documentation updates</p>
<p><b>Florian Haas</b> &lt;florian.haas@linbit.com&gt;</p>
<p>initial man page</p>

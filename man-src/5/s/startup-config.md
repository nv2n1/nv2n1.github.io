---
title: "startup-config(5)"
name: "startup-config"
section: "5"
letter: "s"
url: "/docs/linux/man/5-startup-config/"
description: "startup-config – configuration file for l2tpns"
---

<p>startup-config – configuration file for l2tpns</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/l2tpns/startup-config</code></pre><h2>DESCRIPTION</h2>
<p><b>startup-config</b> is the configuration file for <b>l2tpns</b></p>
<p>The format is plain text, in the same format as accepted by the configuration mode of l2tpns’s telnet administrative interface. Comments are indicated by either the character # or !.</p> <h3>SETTINGS</h3>
<p>Settings are specified with</p>
<p><b>set</b> variable value</p>
<p>A list of the possible configuration directives follows. Each of these should be set by a line like:</p>
<p><b>set</b> <i>configstring</i> <i>“value”</i></p>
<p><b>set</b> <i>ipaddress</i> <i>192.168.1.1</i></p>
<p><b>set</b> <i>boolean</i> <i>true</i></p>
<p>The following variables may be set:</p>
<p><b>accounting_dir</b> (string)</p>
<dl> 
 
<dd> <pre>If set to a directory, then every 5 minutes the current usage for every connected use will be dumped to a file in this directory. Each file dumped begins with a header, where each line is prefixed by #. Following the header is a single line for every connected user, fields separated by a space.
The fields are username, ip, qos, uptxoctets, downrxoctets, origin (optional). The qos field is 1 if a standard user, and 2 if the user is throttled. The origin field is dump if account_all_origin is set to true (origin value: L=LAC data, R=Remote LNS data, P=PPPOE data).
    </pre> </dd>
</dl>
<p><b>account_all_origin</b> (boolean)</p>
<dl> 
 
<dd> <pre>If set to true, all origin of the usage is dumped to the accounting file (LAC+Remote LNS+PPPOE)(default false).
    </pre> </dd>
</dl>
<p><b>allow_duplicate_users</b> (boolean)</p>
<dl> 
 
<dd> <pre>Allow multiple logins with the same username. If false (the default), any prior session with the same username will be dropped when a new session is established.
    </pre> </dd>
</dl>
<p><b>auth_tunnel_change_addr_src</b> (boolean)</p>
<dl> 
 
<dd> <pre>This parameter authorize to change the source IP of the tunnels l2tp. This parameter can be used when the remotes BAS/LAC are l2tpns server configured in cluster mode, but that the interface to remote LNS are not clustered (the tunnel can be coming from different source IP). This is currently incompatible with kernel acceleration. (default: no).
    </pre> </dd>
</dl>
<p><b>bind_address</b> (ip address)</p>
<dl> 
 
<dd> <pre>It's the listen address of the l2tp udp protocol sent and received to LAC. This address is also assigned to the tun interface if no iftun_address is specified. Packets containing user traffic should be routed via this address if given, otherwise the primary address of the machine.
    </pre> </dd>
</dl>
<p><b>bind_multi_address</b> (ip address)</p>
<dl> 
 
<dd> <pre>This parameter permit one to listen several address of the l2tp udp protocol (and set several address to the tun interface).
WHEN this parameter is set, It OVERWRITE the parameters &quot;bind_address&quot; and &quot;iftun_address&quot;.
these can be interesting when you want do load-balancing in cluster mode of the uploaded from the LAC. For example you can set a bgp.prepend(MY_AS) for Address1 on LNS1 and a bgp.prepend(MY_AS) for Address2 on LNS2 (see BGP AS-path prepending).
example of use with 2 address:
set bind_multi_address &quot;64.14.13.41, 64.14.13.42&quot;
    </pre> </dd>
</dl>
<p><b>cluster_address</b> (ip address)</p>
<dl> 
 
<dd> <pre>Multicast cluster address (default: 239.192.13.13). See the section on Clustering for more information.
    </pre> </dd>
</dl>
<p><b>cluster_port</b> (int)</p>
<dl> 
 
<dd> <pre>UDP cluster port (default: 32792). See the section on Clustering for more information.
    </pre> </dd>
</dl>
<p><b>cluster_interface</b> (string)</p>
<dl> 
 
<dd> <pre>Interface for cluster packets (default: none).
    </pre> </dd>
</dl>
<p><b>cluster_mcast_ttl</b> (int)</p>
<dl> 
 
<dd> <pre>TTL for multicast packets (default: 1).
    </pre> </dd>
</dl>
<p><b>cluster_hb_interval</b> (int)</p>
<dl> 
 
<dd> <pre>Interval in tenths of a second between cluster heartbeat/pings.
    </pre> </dd>
</dl>
<p><b>cluster_hb_timeout</b> (int)</p>
<dl> 
 
<dd> <pre>Cluster heartbeat timeout in tenths of a second. A new master will be elected when this interval has been passed without seeing a heartbeat from the master.
    </pre> </dd>
</dl>
<p><b>cluster_master_min_adv</b> (int)</p>
<dl> 
 
<dd> <pre>Determines the minimum number of up to date slaves required before the master will drop routes (default: 1).
    </pre> </dd>
</dl>
<p><b>debug</b> (int)</p>
<dl> 
 
<dd> <pre>Set the level of debugging messages written to the log file. The value should
be between 0 and 5, with 0 being no debugging, and 5 being the highest.
A rough description of the levels is:
- 0. Critical Errors - Things are probably broken
- 1. Errors - Things might have gone wrong, but probably will recover
- 2. Warnings - Just in case you care what is not quite perfect
- 3. Information - Parameters of control packets
- 4. Calls - For tracing the execution of the code
- 5. Packets - Everything, including a hex dump of all packets processed... probably twice
Note that the higher you set the debugging level, the slower the program will run. Also, at level 5 a LOT of information will be logged. This should only ever be used for working out why it doesn't work at all.
    </pre> </dd>
</dl>
<p><b>dump_speed</b> (boolean)</p>
<dl> 
 
<dd> <pre>If set to true, then the current bandwidth utilization will be logged every second. Even if this is disabled, you can see this information by running the uptime command on the CLI.
    </pre> </dd>
</dl>
<p><b>disable_sending_hello</b> (boolean)</p>
<dl> 
 
<dd> <pre>Disable l2tp sending HELLO message for Apple compatibility. Some OS X implementation of l2tp no manage the L2TP &quot;HELLO message&quot;. (default: no).
    </pre> </dd>
</dl>
<p><b>echo_timeout</b> (int)</p>
<dl> 
 
<dd> <pre>Time between last packet sent and LCP ECHO generation (default: 10 (seconds)).
    </pre> </dd>
</dl>
<p><b>guest_account</b></p>
<dl> 
 
<dd> <pre>Allow multiple logins matching this specific username.
    </pre> </dd>
</dl>
<p><b>icmp_rate</b> (int)</p>
<dl> 
 
<dd> <pre>Maximum number of host unreachable ICMP packets to send per second.
    </pre> </dd>
</dl>
<p><b>idle_echo_timeout</b> (int)</p>
<dl> 
 
<dd> <pre>Drop sessions who have not responded within idle_echo_timeout seconds (default: 240 (seconds))
    </pre> </dd>
</dl>
<p><b>iftun_address</b> (ip address)</p>
<dl> 
 
<dd> <pre>This parameter is used when you want a tun interface address different from the address of &quot;bind_address&quot; (For use in cases of specific configuration). If no address is given to iftun_address and bind_address, 1.1.1.1 is used.
    </pre> </dd>
</dl>
<p><b>l2tp_mtu</b> (int)</p>
<dl> 
 
<dd> <pre>MTU of interface for L2TP traffic (default: 1500). Used to set link MRU and adjust TCP MSS.
    </pre> </dd>
</dl>
<p><b>mp_mrru</b> (int)</p>
<dl> 
 
<dd> <pre>MRRU for MP traffic (default: 1614). Can be set to 0 to disable MP negociation.
    </pre> </dd>
</dl>
<p><b>l2tp_secret</b> (string)</p>
<p>The secret used by l2tpns for authenticating tunnel request. Must be the same as the LAC, or authentication will fail. Only actually be used if the LAC requests authentication.</p>
<p><b>lock_pages</b> (boolean)</p>
<p>Keep all pages mapped by the l2tpns process in memory.</p>
<p><b>log_file</b> (string)</p>
<p>This will be where all logging and debugging information is written to.This may be either a filename, such as /var/log/l2tpns, or the string syslog:facility, where facility is any one of the syslog logging facilities, such as local5.</p>
<p><b>multi_read_count</b> (int)</p>
<p>Number of packets to read off each of the UDP and TUN fds when returned as readable by select (default: 10). Avoids incurring the unnecessary system call overhead of select on busy servers.</p>
<p><b>packet_limit</b> (int&gt;</p>
<p>Maximum number of packets of downstream traffic to be handled each tenth of a second per session. If zero, no limit is applied (default: 0). Intended as a DoS prevention mechanism and not a general throttling control (packets are dropped, not queued).</p>
<p><b>peer_address</b> (ip address)</p>
<p>Address to send to clients as the default gateway.</p>
<p><b>pid_file</b> (string)</p>
<p>If set, the process id will be written to the specified file. The value must be an absolute path.</p>
<p><b>ppp_keepalive</b> (boolean)</p>
<p>Change this value to no to force generation of LCP ECHO every echo_timeout seconds, even there are activity on the link (default: yes)</p>
<p><b>ppp_restart_time</b> (int) <b>ppp_max_configure</b> (int) <b>ppp_max_failure</b> (int)</p>
<p>PPP counter and timer values, as described in Section 4.1 of RFC1661.</p>
<p><i>ppp_restart_time</i>, Restart timer for PPP protocol negotiation in seconds (default: 3).</p>
<p><i>ppp_max_configure</i>, Number of configure requests to send before giving up (default: 10).</p>
<p><i>ppp_max_failure</i>, Number of Configure-Nak requests to send before sending a Configure-Reject (default: 5).</p>
<p><b>primary_dns</b> (ip address), <b>secondary_dns</b> (ip address)</p>
<p>Whenever a PPP connection is established, DNS servers will be sent to the user, both a primary and a secondary. If either is set to 0.0.0.0, then that one will not be sent.</p>
<p><b>primary_radius</b> (ip address), <b>secondary_radius</b> (ip address)</p>
<p>Sets the RADIUS servers used for both authentication and accounting. If the primary server does not respond, then the secondary RADIUS server will be tried.</p>
<p>Note: in addition to the source IP address and identifier, the RADIUS server must include the source port when detecting duplicates to suppress (in order to cope with a large number of sessions coming on-line simultaneously l2tpns uses a set of udp sockets, each with a separate identifier).</p>
<p><b>primary_radius_port</b> (short), <b>secondary_radius_port</b> (short)</p>
<p>Sets the authentication ports for the primary and secondary RADIUS servers. The accounting port is one more than the authentication port. If no RADIUS ports are given, the authentication port defaults to 1812, and the accounting port to 1813.</p>
<p><b>radius_accounting</b> (boolean)</p>
<p>If set to true, then RADIUS accounting packets will be sent. This means that a <b>Start</b> record will be sent when the session is successfully authenticated, and a <b>Stop</b> record will be sent when the session is closed.</p>
<p><b>radius_interim</b> (int)</p>
<p>If radius_accounting is on, defines the interval between sending of RADIUS interim accounting records (in seconds).</p>
<p><b>radius_secret</b> (string)</p>
<p>This secret will be used in all RADIUS queries. If this is not set then RADIUS queries will fail.</p>
<p><b>radius_require_message_authenticator</b> (string)</p>
<p>If set to true, RADIUS answers to AccessRequests will have to contain a valid MessageAuthenticator. If set to auto (default), if the first RADIUS answer to AccessRequests contains a valid MessageAuthenticator, subsequent answers will have to contain one. If set to no (not recommended), RADIUS answers to AccessRequests do not have to contain a valid MessageAuthenticator. It is advised to set this to true after checking that your RADIUS server does send MessageAuthenticator.</p>
<p><b>radius_authtypes</b> (string)</p>
<p>A comma separated list of supported RADIUS authentication methods (“pap” or “chap”), in order of preference (default “pap”).</p>
<p><b>radius_dae_port</b> (short)</p>
<p>Port for DAE RADIUS (Packet of Death/Disconnect, Change of Authorization) requests (default: 3799).</p>
<p><b>radius_bind_min</b>, <b>radius_bind_max</b> (int)</p>
<p>Define a port range in which to bind sockets used to send and receive RADIUS packets. Must be at least RADIUS_FDS (64) wide. Simplifies firewalling of RADIUS ports (default: dynamically assigned).</p>
<p><b>random_device</b> (string)</p>
<p>Path to random data source (default /dev/urandom). Use “” to use the rand() library function.</p>
<p><b>scheduler_fifo</b> (boolean)</p>
<p>Sets the scheduling policy for the l2tpns process to SCHED_FIFO. This causes the kernel to immediately preempt any currently running SCHED_OTHER (normal) process in favour of l2tpns when it becomes runnable. Ignored on uniprocessor systems.</p>
<p><b>send_garp</b> (boolean)</p>
<p>Determines whether or not to send a gratuitous ARP for the bind_address when the server is ready to handle traffic (default: true). This value is ignored if BGP is configured.</p>
<p><b>tundevicename</b> (string)</p>
<p>Name of the tun interface (default: “tun0”).</p>
<p><b>throttle_speed</b> (int)</p>
<p>Sets the default speed (in kbits/s) which sessions will be limited to. If this is set to 0, then throttling will not be used at all. Note: You can set this by the CLI, but changes will not affect currently connected users.</p>
<p><b>throttle_buckets</b> (int)</p>
<p>Number of token buckets to allocate for throttling. Each throttled session requires two buckets (in and out).</p>
<p><b>kernel_accel</b> (boolean)</p>
<p>Determines whether or not to enable kernel acceleration. Note that only one l2tpns instance can use it per network namespace, otherwise they will step on each other. Also, if you have a lot of clients (e.g. at least a hundred), listening for DHCPv6 and RS requires a lot of igmp6 subscriptions, tuning sysctl may be needed, such as</p>
<p>sysctl net.core.optmem_max=1048576</p>
<p>otherwise the logs will mention failures to subscribe due to lack of memory.</p> <h3>DHCPv6 And IPv6 SETTINGS</h3>
<p><b>dhcp6_preferred_lifetime</b> (int)</p>
<p>The preferred lifetime for the IPv6 address and the IPv6 prefix address, expressed in units of seconds (see rfc3315).</p>
<p><b>dhcp6_valid_lifetime</b> (int)</p>
<p>The valid lifetime for the IPv6 address and the IPv6 prefix address, expressed in units of seconds (see rfc3315).</p>
<p><b>dhcp6_server_duid</b> (int)</p>
<p>DUID Based on Link-layer Address (DUID-LL) (see rfc3315).</p>
<p><b>primary_ipv6_dns</b>, <b>secondary_ipv6_dns</b> (Ipv6 address)</p>
<p>IPv6 DNS servers will be sent to the user (see rfc3646).</p>
<p><b>default_ipv6_domain_list</b> (string)</p>
<p>The Domain Search List (ex: “fdn.fr”) (see rfc3646).</p>
<p><b>ipv6_prefix</b> (Ipv6 address)</p>
<p>Enable negotiation of IPv6. This forms the the first 64 bits of the client allocated address. The remaining 64 come from the allocated IPv4 address and 4 bytes of 0.</p> <h3>LAC SETTINGS</h3>
<p><b>bind_address_remotelns</b> (ip address)</p>
<p>Address of the interface to listen the remote LNS tunnels. If no address is given, all interfaces are listened (Any Address).</p>
<p><b>bind_portremotelns</b> (short)</p>
<p>Port to bind for the Remote LNS (default: 65432).</p>
<p>A static REMOTES LNS configuration can be entered by the command:</p>
<p><b>setforward</b> <i>MASK</i> <i>IP</i> <i>PORT</i> <i>SECRET</i></p>
<p>where MASK specifies the mask of users who have forwarded to remote LNS (ex: “/friendISP@company.com”).</p>
<p>where IP specifies the IP of the remote LNS (ex: “66.66.66.55”).</p>
<p>where PORT specifies the L2TP Port of the remote LNS (Normally should be 1701) (ex: 1701).</p>
<p>where SECRET specifies the secret password the remote LNS (ex: mysecret).</p>
<p>The static REMOTE LNS configuration can be used when the friend ISP not have a proxied Radius.</p>
<p>If a proxied Radius is used, It will return the RADIUS attributes:</p>
<p>Tunnel-Type:1 = L2TP</p>
<p>Tunnel-Medium-Type:1 = IPv4</p>
<p>Tunnel-Password:1 = “LESECRETL2TP”</p>
<p>Tunnel-Server-Endpoint:1 = “88.xx.xx.x1”</p>
<p>Tunnel-Assignment-Id:1 = “friendisp_lns1”</p>
<p>Tunnel-Type:2 += L2TP</p>
<p>Tunnel-Medium-Type:2 += IPv4</p>
<p>Tunnel-Password:2 += “LESECRETL2TP”</p>
<p>Tunnel-Server-Endpoint:2 += “88.xx.xx.x2”</p>
<p>Tunnel-Assignment-Id:2 += “friendisp_lns2”</p> <h3>PPPOE SETTINGS</h3>
<p><b>pppoe_if_to_bind</b> (string)</p>
<p>PPPOE server interface to bind (ex: “eth0.12”), If not specified the server PPPOE is not enabled. For the pppoe clustering, all the interfaces PPPOE of the clusters must use the same HW address (MAC address).</p>
<p><b>pppoe_service_name</b> (string)</p>
<p>PPPOE service name (default: NULL).</p>
<p><b>pppoe_ac_name</b> (string)</p>
<p>PPPOE access concentrator name (default: “l2tpns-pppoe”).</p>
<p><b>pppoe_only_equal_svc_name</b> (boolean)</p>
<p>If set to yes, the PPPOE server only accepts clients with a “service-name” different from NULL and a “service-name” equal to server “service-name” (default: no).</p> <h3>BGP ROUTING</h3>
<p>The routing configuration section is entered by the command</p>
<p><b>router</b> <b>bgp</b> <i>as</i></p>
<p>where <i>as</i> specifies the local AS number.</p>
<p>Subsequent lines prefixed with <b>neighbour</b> <i>peer</i> define the attributes of BGP neighhbours. Valid commands are:</p>
<p><b>neighbour</b> <i>peer</i> <b>remote-as</b> <i>as</i></p>
<p><b>neighbour</b> <i>peer</i> <b>timers</b> <i>keepalive</i> <i>hold</i></p>
<p>Where <i>peer</i> specifies the BGP neighbour as either a hostname or IP address, <i>as</i> is the remote AS number and <i>keepalive</i>, <i>hold</i> are the timer values in seconds.</p> <h3>NAMED ACCESS LISTS</h3>
<p>Named access lists may be defined with either of</p>
<p><b>ip</b> <b>access-list</b> <b>standard</b> <i>name</i></p>
<p><b>ip</b> <b>access-list</b> <b>extended</b> <i>name</i></p>
<p>Subsequent lines starting with permit or deny define the body of the access-list.</p> <h3>Standard Access Lists</h3>
<p>Standard access lists are defined with:</p>
<p>{<b>permit</b>|<b>deny</b>} <i>source</i> [<i>dest</i>]</p>
<p>Where <i>source</i> and <i>dest</i> specify IP matches using one of:</p>
<p><i>address</i> <i>wildard</i></p>
<p><b>host</b> <i>address</i></p>
<p><b>any</b></p>
<p><i>address</i> and <i>wildard</i> are in dotted-quad notation, bits in the <i>wildard</i> indicate which address bits in <i>address</i> are relevant to the match (0 = exact match; 1 = don’t care).</p>
<p>The shorthand `host address' is equivalent to `<i>address</i> <b>0.0.0.0</b>'; `<b>any</b>' to `<b>0.0.0.0</b> <b>255.255.255.255</b>'.</p> <h3>Extended Access Lists</h3>
<p>Extended access lists are defined with:</p>
<p>{<b>permit</b>|<b>deny</b>} <i>proto</i> <i>source</i> [<i>ports</i>] <i>dest</i> [<i>ports</i>] [<i>flags</i>]</p>
<p>Where <i>proto</i> is one of <b>ip</b>, <b>tcp</b> or <b>udp</b>, and <i>source</i> and <i>dest</i> are as described above for standard lists.</p>
<p>For TCP and UDP matches, source and destination may be optionally followed by a ports specification:</p>
<p>{<b>eq|neq|gt|lt</b>} <i>port</i></p>
<p><b>range</b> <i>from</i> <i>to</i></p>
<p><i>flags</i> may be one of:</p>
<p>{<b>match-any|match-all</b>} {<b>+|-</b>}{<b>fin|syn|rst|psh|ack|urg</b>} ...</p>
<dl> 
 
<dd> <pre>Match packets with any or all of the tcp flags set (+) or clear (-).
    </pre> </dd>
</dl>
<p><b>established</b></p>
<dl> 
 
<dd> <pre>Match &quot;established&quot; TCP connections: packets with RST or ACK set, and SYN clear.
    </pre> </dd>
</dl>
<p><b>fragments</b></p>
<dl> 
 
<dd> <pre>Match IP fragments. May not be specified on rules with layer 4 matches.
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>l2tpns(8), nsctl(8)</p> <h2>AUTHORS</h2>
<p>l2tpns developers <a href="mailto:l2tpns@lists.ffdn.org">l2tpns@lists.ffdn.org</a>.</p>

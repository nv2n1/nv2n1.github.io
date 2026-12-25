---
title: "ipvsadm(8)"
name: "ipvsadm"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipvsadm/"
description: "ipvsadm – Linux Virtual Server administration"
---

<p>ipvsadm – Linux Virtual Server administration</p> <h2>SYNOPSIS</h2>
<pre><code>ipvsadm -A|E virtual-service [-s scheduler]
    [-p [timeout]] [-M netmask] [-b sched-flags]
  
  ipvsadm -D virtual-service
  
  ipvsadm -C
  
  ipvsadm -R
  
  ipvsadm -S [-n]
  
  ipvsadm -a|e virtual-service -r server-address
    [-g|i|m] [-w weight] [-x upper] [-y lower]
  
  ipvsadm -d virtual-service -r server-address
  
  ipvsadm -L|l [virtual-service] [options]
  
  ipvsadm -Z [virtual-service]
  
  ipvsadm --set tcp tcpfin udp
  
  ipvsadm --start-daemon state [daemon-options] [--syncid
    syncid]
  
  ipvsadm --stop-daemon state
  
  ipvsadm -h</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/8-ipvsadm/">Ipvsadm</a></b>(8) is used to set up, maintain or inspect the virtual server table in the Linux kernel. The Linux Virtual Server can be used to build scalable network services based on a cluster of two or more nodes. The active node of the cluster redirects service requests to a collection of server hosts that will actually perform the services. Supported features include three protocols (TCP, UDP and SCTP), three packet-forwarding methods (NAT, tunneling, and direct routing), and eight load balancing algorithms (round robin, weighted round robin, least-connection, weighted least-connection, locality-based least-connection, locality-based least-connection with replication, destination-hashing, and source-hashing).</p>
<p>The command has two basic formats for execution:</p>
<dl> 
<dt><b>ipvsadm <i>COMMAND</i> <i>virtual-service</i></b></dt> 
<dd><b>[<i>scheduling-method</i>] [<i>persistence options</i>]</b></dd> 
<dt><b>ipvsadm <i>command</i> <i>virtual-service</i></b></dt> 
<dd><b><i>server-address</i> [<i>packet-forwarding-method</i>]</b> <b>[<i>weight options</i>]</b></dd>
</dl>
<p>The first format manipulates a virtual service and the algorithm for assigning service requests to real servers. Optionally, a persistent timeout and network mask for the granularity of a persistent service and a persistence engine may be specified. The second format manipulates a real server that is associated with an existing virtual service. When specifying a real server, the packet-forwarding method and the weight of the real server, relative to other real servers for the virtual service, may be specified, otherwise defaults will be used.</p> <h3>COMMANDS</h3>
<p><b><a href="/docs/linux/man/8-ipvsadm/">ipvsadm</a></b>(8) recognises the commands described below. Upper-case commands maintain virtual services. Lower-case commands maintain real servers that are associated with a virtual service.</p>
<dl> 
<dt><b>-A, --add-service</b></dt> 
<dd>Add a virtual service. A service address is uniquely defined by a triplet: IP address, port number, and protocol. Alternatively, a virtual service may be defined by a firewall-mark.</dd> 
<dt><b>-E, --edit-service</b></dt> 
<dd>Edit a virtual service.</dd> 
<dt><b>-D, --delete-service</b></dt> 
<dd>Delete a virtual service, along with any associated real servers.</dd> 
<dt><b>-C, --clear</b></dt> 
<dd>Clear the virtual server table.</dd> 
<dt><b>-R, --restore</b></dt> 
<dd>Restore Linux Virtual Server rules from stdin. Each line read from stdin will be treated as the command line options to a separate invocation of <i>ipvsadm</i>. Lines read from stdin can optionally begin with &quot;ipvsadm&quot;. This option is useful to avoid executing a large number or <i>ipvsadm</i> commands when constructing an extensive routing table.</dd> 
<dt><b>-S, --save</b></dt> 
<dd>Dump the Linux Virtual Server rules to stdout in a format that can be read by -R|--restore.</dd> 
<dt><b>-a, --add-server</b></dt> 
<dd>Add a real server to a virtual service.</dd> 
<dt><b>-e, --edit-server</b></dt> 
<dd>Edit a real server in a virtual service.</dd> 
<dt><b>-d, --delete-server</b></dt> 
<dd>Remove a real server from a virtual service.</dd> 
<dt><b>-L, -l, --list</b></dt> 
<dd>List the virtual server table if no argument is specified. If a <i>service-address</i> is selected, list this service only. If the <i>-c</i> option is selected, then display the connection table. The exact output is affected by the other arguments given.</dd> 
<dt><b>-Z, --zero</b></dt> 
<dd>Zero the packet, byte and rate counters in a service or all services.</dd> 
<dt><b>--set <i>tcp</i> <i>tcpfin</i> <i>udp</i></b></dt> 
<dd>Change the timeout values used for IPVS connections. This command always takes 3 parameters, representing the timeout values (in seconds) for TCP sessions, TCP sessions after receiving a FIN packet, and UDP packets, respectively. A timeout value 0 means that the current timeout value of the corresponding entry is preserved.</dd> 
<dt><b>--start-daemon <i>state</i></b></dt> 
<dd>Start the connection synchronization daemon. The <i>state</i> is to indicate that the daemon is started as <i>master</i> or <i>backup</i>. The connection synchronization daemon is implemented inside the Linux kernel. The master daemon running at the primary load balancer multicasts changes of connections periodically, and the backup daemon running at the backup load balancers receives multicast message and creates corresponding connections. Then, in case the primary load balancer fails, a backup load balancer will takeover, and it has state of almost all connections, so that almost all established connections can continue to access the service.</dd>
</dl>
<p>The sync daemon supports IPv4 and IPv6 connections.</p>
<dl> 
<dt><b>--stop-daemon</b></dt> 
<dd>Stop the connection synchronization daemon.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a description of the command syntax.</dd>
</dl> <h3>virtual-service</h3>
<p>Specifies the virtual service based on protocol/addr/port or firewall mark.</p>
<dl> 
<dt><b>-t, --tcp-service <i>service-address</i></b></dt> 
<dd>Use TCP service. The <i>service-address</i> is of the form <i>host[:port]</i>. <i>Host</i> may be one of a plain IP address or a hostname. <i>Port</i> may be either a plain port number or the service name of port. The <i>Port</i> may be omitted, in which case zero will be used. A <i>Port</i> of zero is only valid if the service is persistent as the -p|--persistent option, in which case it is a wild-card port, that is connections will be accepted to any port.</dd> 
<dt><b>-u, --udp-service <i>service-address</i></b></dt> 
<dd>Use UDP service. See the -t|--tcp-service for the description of the <i>service-address</i>.</dd> 
<dt><b>--sctp-service <i>service-address</i></b></dt> 
<dd>Use SCTP service. See the -t|--tcp-service for the description of the <i>service-address</i>.</dd> 
<dt><b>-f, --fwmark-service <i>integer</i></b></dt> 
<dd>Use a firewall-mark, an integer value greater than zero, to denote a virtual service instead of an address, port and protocol (UDP, TCP or SCTP). The marking of packets with a firewall-mark is configured using the -m|--mark option to <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), the meta mark set <i>value</i> option to <b><a href="/docs/linux/man/8-nft/">nft</a></b>(8) or via an eBPF program. It can be used to build a virtual service associated with the same real servers, covering multiple IP address, port and protocol triplets. If IPv6 addresses are used, the -6 option must be used. <p>Using firewall-mark virtual services provides a convenient method of grouping together different IP addresses, ports and protocols into a single virtual service. This is useful for both simplifying configuration if a large number of virtual services are required and grouping persistence across what would otherwise be multiple virtual services.</p> </dd>
</dl> <h3>PARAMETERS</h3>
<p>The commands above accept or require zero or more of the following parameters.</p>
<dl> 
<dt><b>-s, --scheduler <i>scheduling-method</i></b></dt> 
<dd><i>scheduling-method</i> Algorithm for allocating TCP connections and UDP datagrams to real servers. Scheduling algorithms are implemented as kernel modules. Ten are shipped with the Linux Virtual Server: <p><b>rr</b> - Round Robin: distributes jobs equally amongst the available real servers.</p> <p><b>wrr</b> - Weighted Round Robin: assigns jobs to real servers proportionally to there real servers' weight. Servers with higher weights receive new jobs first and get more jobs than servers with lower weights. Servers with equal weights get an equal distribution of new jobs.</p> <p><b>lc</b> - Least-Connection: assigns more jobs to real servers with fewer active jobs.</p> <p><b>wlc</b> - Weighted Least-Connection: assigns more jobs to servers with fewer jobs and relative to the real servers' weight (Ci/Wi). This is the default.</p> <p><b>lblc</b> - Locality-Based Least-Connection: assigns jobs destined for the same IP address to the same server if the server is not overloaded and available; otherwise assign jobs to servers with fewer jobs, and keep it for future assignment.</p> <p><b>lblcr</b> - Locality-Based Least-Connection with Replication: assigns jobs destined for the same IP address to the least-connection node in the server set for the IP address. If all the node in the server set are over loaded, it picks up a node with fewer jobs in the cluster and adds it in the sever set for the target. If the server set has not been modified for the specified time, the most loaded node is removed from the server set, in order to avoid high degree of replication.</p> <p><b>dh</b> - Destination Hashing: assigns jobs to servers through looking up a statically assigned hash table by their destination IP addresses.</p> <p><b>sh</b> - Source Hashing: assigns jobs to servers through looking up a statically assigned hash table by their source IP addresses. This scheduler has two flags: sh-fallback, which enables fallback to a different server if the selected server was unavailable, and sh-port, which adds the source port number to the hash computation.</p> <p><b>sed</b> - Shortest Expected Delay: assigns an incoming job to the server with the shortest expected delay. The expected delay that the job will experience is (Ci + 1) / Ui if sent to the ith server, in which Ci is the number of jobs on the the ith server and Ui is the fixed service rate (weight) of the ith server.</p> <p><b>nq</b> - Never Queue: assigns an incoming job to an idle server if there is, instead of waiting for a fast one; if all the servers are busy, it adopts the Shortest Expected Delay policy to assign the job.</p> <p><b>fo</b> - Weighted Failover: assigns an incoming job to the server with the highest weight that is currently available.</p> <p><b>ovf</b> - Weighted Overflow: assigns an incoming job to the server with the highest weight that is currently available and overflows to the next when active connections exceed the node's weight. Note that this scheduler might not be suitable for UDP because it only uses active connections.</p> <p><b>mh</b> - Maglev Hashing: assigns incoming jobs based on Google's Maglev hashing algorithm, providing an almost equal share of jobs to each real server and provides minimal disruption. When the set of real servers changes, a connection will likely be sent to the same real server as it was before. This scheduler has two flags: mh-fallback, which enables fallback to a different server if the selected server was unavailable, and mh-port, which adds the source port number to the hash computation.</p> </dd> 
<dt><b>-p, --persistent [<i>timeout</i>]</b></dt> 
<dd>Specify that a virtual service is persistent. If this option is specified, multiple requests from a client are redirected to the same real server selected for the first request. Optionally, the <i>timeout</i> of persistent sessions may be specified given in seconds, otherwise the default of 300 seconds will be used. This option may be used in conjunction with protocols such as SSL or FTP where it is important that clients consistently connect with the same real server. <p><b>Note:</b> If a virtual service is to handle FTP connections then persistence must be set for the virtual service if Direct Routing or Tunnelling is used as the forwarding mechanism. If Masquerading is used in conjunction with an FTP service than persistence is not necessary, but the ip_vs_ftp kernel module must be used. This module may be manually inserted into the kernel using <a href="/docs/linux/man/8-insmod/">insmod</a>(8).</p> </dd> 
<dt><b>-M, --netmask <i>netmask</i></b></dt> 
<dd>Specify the granularity with which clients are grouped for persistent virtual services. The source address of the request is masked with this netmask to direct all clients from a network to the same real server. The default is <i>255.255.255.255</i>, that is, the persistence granularity is per client host. Less specific netmasks may be used to resolve problems with non-persistent cache clusters on the client side. IPv6 netmasks should be specified as a prefix length between 1 and 128. The default prefix length is 128.</dd> 
<dt><b>--pe <i>persistence-engine</i></b></dt> 
<dd>Specify an alternative persistence engine to be used. Currently the only alternative persistence engine available is sip.</dd> 
<dt><b>-b, --sched-flags <i>sched-flags</i></b></dt> 
<dd>Set scheduler flags for this virtual server. <i>sched-flags</i> is a comma-separated list of flags. See the scheduler descriptions for valid scheduler flags.</dd> 
<dt><b>-r, --real-server <i>server-address</i></b></dt> 
<dd>Real server that an associated request for service may be assigned to. The <i>server-address</i> is the <i>host</i> address of a real server, and may plus <i>port</i>. <i>Host</i> can be either a plain IP address or a hostname. <i>Port</i> can be either a plain port number or the service name of port. In the case of the masquerading method, the host address is usually an RFC 1918 private IP address, and the port can be different from that of the associated service. With the tunneling and direct routing methods, <i>port</i> must be equal to that of the service address. For normal services, the port specified in the service address will be used if <i>port</i> is not specified. For fwmark services, <i>port</i> may be omitted, in which case the destination port on the real server will be the destination port of the request sent to the virtual service.</dd> 
<dt><b>[packet-forwarding-method]</b></dt> 
<dd> <p><b>-g, --gatewaying</b> Use gatewaying (direct routing). This is the default.</p> <p><b>-i, --ipip</b> Use ipip encapsulation (tunneling).</p> <p><b>--tun-type <i>tun-type</i></b> <i>tun-type</i> is one of <i>ipip</i>|<i>gue</i>|<i>gre</i>. The default value of <i>tun-type</i> is <i>ipip</i>.</p> <p><b>--tun-port <i>tun-port</i></b> <i>tun-port</i> is an integer specifying the destination port. Only valid for <i>tun-type</i> <i>gue</i>.</p> <p><b>--tun-nocsum</b> Specify that tunnel checksums are disabled. This is the default. Only valid for <i>tun-type</i> <i>gue</i> and <i>gre</i>.</p> <p><b>--tun-csum</b> Specify that tunnel checksums are enabled. Only valid for <i>tun-type</i> <i>gue</i> and <i>gre</i>.</p> <p><b>--tun-remcsum</b> Specify that Remote Checksum Offload is enabled. Only valid for <i>tun-type</i> <i>gue</i>.</p> <p><b>-m, --masquerading</b> Use masquerading (network access translation, or NAT).</p> <p><b>Note:</b> Regardless of the packet-forwarding mechanism specified, real servers for addresses for which there are interfaces on the local node will be use the local forwarding method, then packets for the servers will be passed to upper layer on the local node. This cannot be specified by <i>ipvsadm</i>, rather it set by the kernel as real servers are added or modified.</p> </dd> 
<dt><b>-w, --weight <i>weight</i></b></dt> 
<dd><i>Weight</i> is an integer specifying the capacity of a server relative to the others in the pool. The valid values of <i>weight</i> are 0 through to 2147483647. The default is 1. Quiescent servers are specified with a weight of zero. A quiescent server will receive no new jobs but still serve the existing jobs, for all scheduling algorithms distributed with the Linux Virtual Server. Setting a quiescent server may be useful if the server is overloaded or needs to be taken out of service for maintenance.</dd> 
<dt><b>-x, --u-threshold <i>uthreshold</i></b></dt> 
<dd><i>uthreshold</i> is an integer specifying the upper connection threshold of a server. The valid values of <i>uthreshold</i> are 0 through to 65535. The default is 0, which means the upper connection threshold is not set. If <i>uthreshold</i> is set with other values, no new connections will be sent to the server when the number of its connections exceeds its upper connection threshold.</dd> 
<dt><b>-y, --l-threshold <i>lthreshold</i></b></dt> 
<dd><i>lthreshold</i> is an integer specifying the lower connection threshold of a server. The valid values of <i>lthreshold</i> are 0 through to 65535. The default is 0, which means the lower connection threshold is not set. If <i>lthreshold</i> is set with other values, the server will receive new connections when the number of its connections drops below its lower connection threshold. If <i>lthreshold</i> is not set but <i>uthreshold</i> is set, the server will receive new connections when the number of its connections drops below three forth of its upper connection threshold.</dd> 
<dt><b>-c, --connection</b></dt> 
<dd>Connection output. The <i>list</i> command with this option will list current IPVS connections.</dd> 
<dt><b>--timeout</b></dt> 
<dd>Timeout output. The <i>list</i> command with this option will display the timeout values (in seconds) for TCP sessions, TCP sessions after receiving a FIN packet, and UDP packets.</dd> 
<dt><b>--daemon</b></dt> 
<dd>Daemon information output. The <i>list</i> command with this option will display the daemon status and its multicast interface.</dd> 
<dt><b>--stats</b></dt> 
<dd>Output of statistics information. The <i>list</i> command with this option will display the statistics information of services and their servers.</dd> 
<dt><b>--rate</b></dt> 
<dd>Output of rate information. The <i>list</i> command with this option will display the rate information (such as connections/second, bytes/second and packets/second) of services and their servers.</dd> 
<dt><b>--thresholds</b></dt> 
<dd>Output of thresholds information. The <i>list</i> command with this option will display the upper/lower connection threshold information of each server in service listing.</dd> 
<dt><b>--persistent-conn</b></dt> 
<dd>Output of persistent connection information. The <i>list</i> command with this option will display the persistent connection counter information of each server in service listing. The persistent connection is used to forward the actual connections from the same client/network to the same server. <p>The <i>list</i> command with the -c, --connection option and this option will include persistence engine data, if any is present, when listing connections.</p> </dd> 
<dt><b>--tun-info</b></dt> 
<dd>Output of tunneling information. The <i>list</i> command with this option will display the tunneling information of services and their servers.</dd> 
<dt><b>--sort</b></dt> 
<dd>Sort the list of virtual services and real servers. The virtual service entries are sorted in ascending order by &lt;protocol, address, port&gt;. The real server entries are sorted in ascending order by &lt;address, port&gt;. (default)</dd> 
<dt><b>--nosort</b></dt> 
<dd>Do not sort the list of virtual services and real servers.</dd> 
<dt><b>-n, --numeric</b></dt> 
<dd>Numeric output. IP addresses and port numbers will be printed in numeric format rather than as as host names and services respectively, which is the default.</dd> 
<dt><b>--exact</b></dt> 
<dd>Expand numbers. Display the exact value of the packet and byte counters, instead of only the rounded number in K's (multiples of 1000) M's (multiples of 1000K) or G's (multiples of 1000M). This option is only relevant for the -L command.</dd> 
<dt><b>-6, --ipv6</b></dt> 
<dd>Use with -f to signify fwmark rule uses IPv6 addresses.</dd> 
<dt><b>-o, --ops</b></dt> 
<dd>One-packet scheduling. Used in conjunction with a UDP virtual service or a fwmark virtual service that handles only UDP packets. All connections are created such that they only schedule one packet.</dd>
</dl> <h3>PARAMETERS FOR SYNCHRONIZATION DAEMON</h3>
<p>The --start-daemon requires zero or more of the following parameters.</p>
<dl> 
<dt><b>--syncid <i>syncid</i></b></dt> 
<dd>Specify the <i>syncid</i> that the sync master daemon fills in the SyncID header while sending multicast messages, or the sync backup daemon uses to filter out multicast messages not matched with the SyncID value. The valid values of <i>syncid</i> are 0 through to 255. The default is 0, which means no filtering at all.</dd> 
<dt><b>--sync-maxlen <i>length</i></b></dt> 
<dd>Specify the desired length of sync messages (UDP payload size). It is expected that backup server will use value not less than the used value in master server. The valid values of <i>length</i> are in the 1 .. (65535 - 20 - 8) range but the kernel ensures a space for at least one sync message. If value is lower than MTU the sync messages will be fragmented by IP layer. The default value is derived from the MTU value when daemon is started but master daemon will not default to value above 1500 for compatibility reasons.</dd> 
<dt><b>--mcast-interface <i>interface</i></b></dt> 
<dd>Specify the multicast interface that the sync master daemon sends outgoing multicasts through, or the sync backup daemon listens to for multicasts.</dd> 
<dt><b>--mcast-group <i>address</i></b></dt> 
<dd>Specify IPv4 or IPv6 multicast address for the sync messages. The default value is 224.0.0.81.</dd> 
<dt><b>--mcast-port <i>port</i></b></dt> 
<dd>Specify the UDP port for sync messages. The default value is 8848.</dd> 
<dt><b>--mcast-ttl <i>ttl</i></b></dt> 
<dd>Specify the TTL value for sync messages (1 .. 255). The default value is 1.</dd>
</dl> <h2>EXAMPLE 1 - Simple Virtual Service</h2>
<p>The following commands configure a Linux Director to distribute incoming requests addressed to port 80 on 207.175.44.110 equally to port 80 on five real servers. The forwarding method used in this example is NAT, with each of the real servers being masqueraded by the Linux Director.</p>

<pre>ipvsadm -A -t 207.175.44.110:80 -s rr
ipvsadm -a -t 207.175.44.110:80 -r 192.168.10.1:80 -m
ipvsadm -a -t 207.175.44.110:80 -r 192.168.10.2:80 -m
ipvsadm -a -t 207.175.44.110:80 -r 192.168.10.3:80 -m
ipvsadm -a -t 207.175.44.110:80 -r 192.168.10.4:80 -m
ipvsadm -a -t 207.175.44.110:80 -r 192.168.10.5:80 -m</pre>
<p>Alternatively, this could be achieved in a single ipvsadm command.</p>

<pre>echo &quot;
-A -t 207.175.44.110:80 -s rr
-a -t 207.175.44.110:80 -r 192.168.10.1:80 -m
-a -t 207.175.44.110:80 -r 192.168.10.2:80 -m
-a -t 207.175.44.110:80 -r 192.168.10.3:80 -m
-a -t 207.175.44.110:80 -r 192.168.10.4:80 -m
-a -t 207.175.44.110:80 -r 192.168.10.5:80 -m
&quot; | ipvsadm -R</pre>
<p>As masquerading is used as the forwarding mechanism in this example, the default route of the real servers must be set to the linux director, which will need to be configured to forward and masquerade packets. This can be achieved using the following commands:</p>

<pre>echo &quot;1&quot; &gt; /proc/sys/net/ipv4/ip_forward</pre> <h2>EXAMPLE 2 - Firewall-Mark Virtual Service</h2>
<p>The following commands configure a Linux Director to distribute incoming requests addressed to any port on 207.175.44.110 or 207.175.44.111 equally to the corresponding port on five real servers. As per the previous example, the forwarding method used in this example is NAT, with each of the real servers being masqueraded by the Linux Director.</p>

<pre>ipvsadm -A -f 1  -s rr
ipvsadm -a -f 1 -r 192.168.10.1:0 -m
ipvsadm -a -f 1 -r 192.168.10.2:0 -m
ipvsadm -a -f 1 -r 192.168.10.3:0 -m
ipvsadm -a -f 1 -r 192.168.10.4:0 -m
ipvsadm -a -f 1 -r 192.168.10.5:0 -m</pre>
<p>As masquerading is used as the forwarding mechanism in this example, the default route of the real servers must be set to the linux director, which will need to be configured to forward and masquerade packets. The real server should also be configured to mark incoming packets addressed to any port on 207.175.44.110 and 207.175.44.111 with firewall-mark 1. If FTP traffic is to be handled by this virtual service, then the ip_vs_ftp kernel module needs to be inserted into the kernel. These operations can be achieved using the following commands:</p>

<pre>echo &quot;1&quot; &gt; /proc/sys/net/ipv4/ip_forward
modprobe ip_tables
iptables  -A PREROUTING -t mangle -d 207.175.44.110/31 -j MARK --set-mark 1
modprobe ip_vs_ftp</pre> <h2>EXAMPLE 3 - Virtual Service with GUE Tunneling</h2>
<p>The following commands configure a Linux Director to distribute incoming requests addressed to port 80 on 207.175.44.110 equally to port 80 on five real servers. The forwarding method used in this example is tunneling with gue encapsulation.</p>

<pre>ipvsadm -A -t 207.175.44.110:80 -s rr
ipvsadm -a -t 207.175.44.110:80 -r 192.168.10.1:80 -i --tun-type gue --tun-port 6080 --tun-nocsum
ipvsadm -a -t 207.175.44.110:80 -r 192.168.10.2:80 -i --tun-type gue --tun-port 6080 --tun-csum
ipvsadm -a -t 207.175.44.110:80 -r 192.168.10.3:80 -i --tun-type gue --tun-port 6080 --tun-remcsum
ipvsadm -a -t 207.175.44.110:80 -r 192.168.10.4:80 -i --tun-type gue --tun-port 6078
ipvsadm -a -t 207.175.44.110:80 -r 192.168.10.5:80 -i --tun-type gue --tun-port 6079</pre>
<p>Alternatively, this could be achieved in a single ipvsadm command.</p>

<pre>echo &quot;
-A -t 207.175.44.110:80 -s rr
-a -t 207.175.44.110:80 -r 192.168.10.1:80 -i --tun-type gue --tun-port 6080 --tun-nocsum
-a -t 207.175.44.110:80 -r 192.168.10.2:80 -i --tun-type gue --tun-port 6080 --tun-csum
-a -t 207.175.44.110:80 -r 192.168.10.3:80 -i --tun-type gue --tun-port 6080 --tun-remcsum
-a -t 207.175.44.110:80 -r 192.168.10.4:80 -i --tun-type gue --tun-port 6078
-a -t 207.175.44.110:80 -r 192.168.10.5:80 -i --tun-type gue --tun-port 6079
&quot; | ipvsadm -R</pre> <h2>EXAMPLE 4 - Virtual Service with GRE Tunneling</h2>
<p>The following commands configure a Linux Director to use GRE encapsulation.</p>

<pre>ipvsadm -A -t 10.0.0.1:80 -s rr
ipvsadm -a -t 10.0.0.1:80 -r 192.168.11.1:80 -i --tun-type gre --tun-csum</pre> <h2>IPv6</h2>
<p>IPv6 addresses should be surrounded by square brackets ([ and ]).</p>

<pre>ipvsadm -A -t [2001:db8::80]:80 -s rr
ipvsadm -a -t [2001:db8::80]:80 -r [2001:db8::a0a0]:80 -m</pre>
<p>fwmark IPv6 services require the -6 option.</p> <h2>NOTES</h2>
<p>The Linux Virtual Server implements three defense strategies against some types of denial of service (DoS) attacks. The Linux Director creates an entry for each connection in order to keep its state, and each entry occupies 128 bytes effective memory. LVS's vulnerability to a DoS attack lies in the potential to increase the number entries as much as possible until the linux director runs out of memory. The three defense strategies against the attack are: Randomly drop some entries in the table. Drop 1/rate packets before forwarding them. And use secure tcp state transition table and short timeouts. The strategies are controlled by sysctl variables and corresponding entries in the /proc filesystem:</p>
<p>/proc/sys/net/ipv4/vs/drop_entry /proc/sys/net/ipv4/vs/drop_packet /proc/sys/net/ipv4/vs/secure_tcp</p>
<p>Valid values for each variable are 0 through to 3. The default value is 0, which disables the respective defense strategy. 1 and 2 are automatic modes - when there is no enough available memory, the respective strategy will be enabled and the variable is automatically set to 2, otherwise the strategy is disabled and the variable is set to 1. A value of 3 denotes that the respective strategy is always enabled. The available memory threshold and secure TCP timeouts can be tuned using the sysctl variables and corresponding entries in the /proc filesystem:</p>
<p>/proc/sys/net/ipv4/vs/amemthresh /proc/sys/net/ipv4/vs/timeout_*</p> <h2>FILES</h2>
<p><i>/proc/net/ip_vs</i> <br/> <i>/proc/net/ip_vs_app</i> <br/> <i>/proc/net/ip_vs_conn</i> <br/> <i>/proc/net/ip_vs_stats</i> <br/> <i>/proc/sys/net/ipv4/vs/am_droprate</i> <br/> <i>/proc/sys/net/ipv4/vs/amemthresh</i> <br/> <i>/proc/sys/net/ipv4/vs/drop_entry</i> <br/> <i>/proc/sys/net/ipv4/vs/drop_packet</i> <br/> <i>/proc/sys/net/ipv4/vs/secure_tcp</i> <br/> <i>/proc/sys/net/ipv4/vs/timeout_close</i> <br/> <i>/proc/sys/net/ipv4/vs/timeout_closewait</i> <br/> <i>/proc/sys/net/ipv4/vs/timeout_established</i> <br/> <i>/proc/sys/net/ipv4/vs/timeout_finwait</i> <br/> <i>/proc/sys/net/ipv4/vs/timeout_icmp</i> <br/> <i>/proc/sys/net/ipv4/vs/timeout_lastack</i> <br/> <i>/proc/sys/net/ipv4/vs/timeout_listen</i> <br/> <i>/proc/sys/net/ipv4/vs/timeout_synack</i> <br/> <i>/proc/sys/net/ipv4/vs/timeout_synrecv</i> <br/> <i>/proc/sys/net/ipv4/vs/timeout_synsent</i> <br/> <i>/proc/sys/net/ipv4/vs/timeout_timewait</i> <br/> <i>/proc/sys/net/ipv4/vs/timeout_udp</i></p> <h2>SEE ALSO</h2>
<p>The LVS web site (http://www.linuxvirtualserver.org/) for more documentation about LVS.</p>
<p><b><a href="/docs/linux/man/8-ipvsadm-save/">ipvsadm-save</a></b>(8), <b><a href="/docs/linux/man/8-ipvsadm-restore/">ipvsadm-restore</a></b>(8), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), <br/> <b><a href="/docs/linux/man/8-insmod/">insmod</a></b>(8), <b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8)</p> <h2>AUTHORS</h2>
<pre>ipvsadm - Wensong Zhang &lt;wensong@linuxvirtualserver.org&gt;
	  Peter Kese &lt;peter.kese@ijs.si&gt;
man page - Mike Wangsmo &lt;wanger@redhat.com&gt;
	   Wensong Zhang &lt;wensong@linuxvirtualserver.org&gt;
	   Horms &lt;horms@verge.net.au&gt;</pre>

---
title: "proc_pid_net(5)"
name: "proc_pid_net"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_net/"
description: "/proc/pid/net/, /proc/net/ – network layer information"
---

<p>/proc/pid/net/, /proc/net/ – network layer information</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/net/</i> (since Linux 2.6.25)</dt> 
<dd>See the description of <i>/proc/net</i>.</dd> 
<dt><i>/proc/net/</i></dt> 
<dd>This directory contains various files and subdirectories containing information about the networking layer. The files contain ASCII structures and are, therefore, readable with <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1). However, the standard <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8) suite provides much cleaner access to these files.</dd>
<dd>With the advent of network namespaces, various information relating to the network stack is virtualized (see <b><a href="/docs/linux/man/7-network_namespaces/">network_namespaces</a></b>(7)). Thus, since Linux 2.6.25, <i>/proc/net</i> is a symbolic link to the directory <i>/proc/self/net</i>, which contains the same files and directories as listed below. However, these files and directories now expose information for the network namespace of which the process is a member.</dd></dl>
<dl> 
<dt><i>/proc/net/arp</i></dt> 
<dd>This holds an ASCII readable dump of the kernel ARP table used for address resolutions. It will show both dynamically learned and preprogrammed ARP entries. The format is:</dd>
<dd><pre>IP address     HW type   Flags     HW address          Mask   Device
192.168.0.50   0x1       0x2       00:50:BF:25:68:F3   *      eth0
192.168.0.250  0x1       0xc       00:00:00:00:00:00   *      eth0
    </pre> </dd> 
 
<dd>Here &quot;IP address&quot; is the IPv4 address of the machine and the &quot;HW type&quot; is the hardware type of the address from RFC 826. The flags are the internal flags of the ARP structure (as defined in <i>/usr/include/linux/if_arp.h</i>) and the &quot;HW address&quot; is the data link layer mapping for that IP address if it is known.</dd></dl>
<dl> 
<dt><i>/proc/net/dev</i></dt> 
<dd>The dev pseudo-file contains network device status information. This gives the number of received and sent packets, the number of errors and collisions and other basic statistics. These are used by the <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8) program to report device status. The format is:</dd>
<dd> <pre>Inter-|   Receive                                                |  Transmit
 face |bytes    packets errs drop fifo frame compressed multicast|bytes    packets errs drop fifo colls carrier compressed
    lo: 2776770   11307    0    0    0     0          0         0  2776770   11307    0    0    0     0       0          0
  eth0: 1215645    2751    0    0    0     0          0         0  1782404    4324    0    0    0   427       0          0
  ppp0: 1622270    5552    1    0    0     0          0         0   354130    5669    0    0    0     0       0          0
  tap0:    7714      81    0    0    0     0          0         0     7714      81    0    0    0     0       0          0
    </pre> </dd></dl>
<dl> 
<dt><i>/proc/net/dev_mcast</i></dt> 
<dd>Defined in <i>/usr/src/linux/net/core/dev_mcast.c</i>:</dd>
<dd><pre>indx interface_name  dmi_u dmi_g dmi_address
2    eth0            1     0     01005e000001
3    eth1            1     0     01005e000001
4    eth2            1     0     01005e000001
    </pre> </dd></dl>
<dl> 
<dt><i>/proc/net/igmp</i></dt> 
<dd>Internet Group Management Protocol. Defined in <i>/usr/src/linux/net/core/igmp.c</i>.</dd> 
<dt><i>/proc/net/rarp</i></dt> 
<dd>This file uses the same format as the <i>arp</i> file and contains the current reverse mapping database used to provide <b><a href="/docs/linux/man/8-rarp/">rarp</a></b>(8) reverse address lookup services. If RARP is not configured into the kernel, this file will not be present.</dd> 
<dt><i>/proc/net/raw</i></dt> 
<dd>Holds a dump of the RAW socket table. Much of the information is not of use apart from debugging. The &quot;sl&quot; value is the kernel hash slot for the socket, the &quot;local_address&quot; is the local address and protocol number pair. &quot;St&quot; is the internal status of the socket. The &quot;tx_queue&quot; and &quot;rx_queue&quot; are the outgoing and incoming data queue in terms of kernel memory usage. The &quot;tr&quot;, &quot;tm-&gt;when&quot;, and &quot;rexmits&quot; fields are not used by RAW. The &quot;uid&quot; field holds the effective UID of the creator of the socket.</dd> 
<dt><i>/proc/net/snmp</i></dt> 
<dd>This file holds the ASCII data needed for the IP, ICMP, TCP, and UDP management information bases for an SNMP agent.</dd> 
<dt><i>/proc/net/tcp</i></dt> 
<dd>Holds a dump of the TCP socket table. Much of the information is not of use apart from debugging. The &quot;sl&quot; value is the kernel hash slot for the socket, the &quot;local_address&quot; is the local address and port number pair. The &quot;rem_address&quot; is the remote address and port number pair (if connected). &quot;St&quot; is the internal status of the socket. The &quot;tx_queue&quot; and &quot;rx_queue&quot; are the outgoing and incoming data queue in terms of kernel memory usage. The &quot;tr&quot;, &quot;tm-&gt;when&quot;, and &quot;rexmits&quot; fields hold internal information of the kernel socket state and are useful only for debugging. The &quot;uid&quot; field holds the effective UID of the creator of the socket.</dd> 
<dt><i>/proc/net/udp</i></dt> 
<dd>Holds a dump of the UDP socket table. Much of the information is not of use apart from debugging. The &quot;sl&quot; value is the kernel hash slot for the socket, the &quot;local_address&quot; is the local address and port number pair. The &quot;rem_address&quot; is the remote address and port number pair (if connected). &quot;St&quot; is the internal status of the socket. The &quot;tx_queue&quot; and &quot;rx_queue&quot; are the outgoing and incoming data queue in terms of kernel memory usage. The &quot;tr&quot;, &quot;tm-&gt;when&quot;, and &quot;rexmits&quot; fields are not used by UDP. The &quot;uid&quot; field holds the effective UID of the creator of the socket. The format is:</dd>
<dd> <pre>sl  local_address rem_address   st tx_queue rx_queue tr rexmits  tm-&gt;when uid
 1: 01642C89:0201 0C642C89:03FF 01 00000000:00000001 01:000071BA 00000000 0
 1: 00000000:0801 00000000:0000 0A 00000000:00000000 00:00000000 6F000100 0
 1: 00000000:0201 00000000:0000 0A 00000000:00000000 00:00000000 00000000 0
    </pre> </dd></dl>
<dl> 
<dt><i>/proc/net/unix</i></dt> 
<dd>Lists the UNIX domain sockets present within the system and their status. The format is:</dd>
<dd> <pre>Num RefCount Protocol Flags    Type St Inode Path
 0: 00000002 00000000 00000000 0001 03    42
 1: 00000001 00000000 00010000 0001 01  1948 /dev/printer
    </pre> </dd> 
 
<dd>The fields are as follows:</dd></dl> <dl> 
<dt><i>Num</i>:</dt> 
<dd>the kernel table slot number.</dd> 
<dt><i>RefCount</i>:</dt> 
<dd>the number of users of the socket.</dd> 
<dt><i>Protocol</i>:</dt> 
<dd>currently always 0.</dd> 
<dt><i>Flags</i>:</dt> 
<dd>the internal kernel flags holding the status of the socket.</dd> 
<dt><i>Type</i>:</dt> 
<dd>the socket type. For <b>SOCK_STREAM</b> sockets, this is 0001; for <b>SOCK_DGRAM</b> sockets, it is 0002; and for <b>SOCK_SEQPACKET</b> sockets, it is 0005.</dd> 
<dt><i>St</i>:</dt> 
<dd>the internal state of the socket.</dd> 
<dt><i>Inode</i>:</dt> 
<dd>the inode number of the socket.</dd> 
<dt><i>Path</i>:</dt> 
<dd>the bound pathname (if any) of the socket. Sockets in the abstract namespace are included in the list, and are shown with a <i>Path</i> that commences with the character '@'.</dd>
</dl> <dl> 
<dt><i>/proc/net/netfilter/nfnetlink_queue</i></dt> 
<dd>This file contains information about netfilter user-space queueing, if used. Each line represents a queue. Queues that have not been subscribed to by user space are not shown.</dd>
<dd><pre>   1   4207     0  2 65535     0     0        0  1
  (1)   (2)    (3)(4)  (5)    (6)   (7)      (8)
    </pre> </dd> 
 
<dd>The fields in each line are:</dd></dl> <dl> 
<dt>(1)</dt> 
<dd>The ID of the queue. This matches what is specified in the <b>--queue-num</b> or <b>--queue-balance</b> options to the <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) NFQUEUE target. See <b><a href="/docs/linux/man/8-iptables-extensions/">iptables-extensions</a></b>(8) for more information.</dd> 
<dt>(2)</dt> 
<dd>The netlink port ID subscribed to the queue.</dd> 
<dt>(3)</dt> 
<dd>The number of packets currently queued and waiting to be processed by the application.</dd> 
<dt>(4)</dt> 
<dd>The copy mode of the queue. It is either 1 (metadata only) or 2 (also copy payload data to user space).</dd> 
<dt>(5)</dt> 
<dd>Copy range; that is, how many bytes of packet payload should be copied to user space at most.</dd> 
<dt>(6)</dt> 
<dd>queue dropped. Number of packets that had to be dropped by the kernel because too many packets are already waiting for user space to send back the mandatory accept/drop verdicts.</dd> 
<dt>(7)</dt> 
<dd>queue user dropped. Number of packets that were dropped within the netlink subsystem. Such drops usually happen when the corresponding socket buffer is full; that is, user space is not able to read messages fast enough.</dd> 
<dt>(8)</dt> 
<dd>sequence number. Every queued packet is associated with a (32-bit) monotonically increasing sequence number. This shows the ID of the most recent packet queued.</dd>
<dd>The last number exists only for compatibility reasons and is always 1.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>

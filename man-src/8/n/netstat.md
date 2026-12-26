---
title: "netstat(8)"
name: "netstat"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netstat/"
description: "netstat – Print network connections, routing tables, interface statistics, masquerade connections, and multicast memberships"
---

<p>netstat – Print network connections, routing tables, interface statistics, masquerade connections, and multicast memberships</p>
 <h2>SYNOPSIS</h2>
<p>netstat [address_family_options] [--tcp|-t] [--udp|-u] [--udplite|-U] [--sctp|-S] [--raw|-w] [--l2cap|-2] [--rfcomm|-f] [--listening|-l] [--all|-a] [--numeric|-n] [--numeric-hosts] [--numeric-ports] [--numeric-users] [--symbolic|-N] [--extend|-e[--extend|-e]] [--timers|-o] [--program|-p] [--verbose|-v] [--continuous|-c] [--wide|-W]</p><p>netstat {--route|-r} [address_family_options] [--extend|-e[--extend|-e]] [--verbose|-v] [--numeric|-n] [--numeric-hosts] [--numeric-ports] [--numeric-users] [--continuous|-c]</p><p>netstat {--interfaces|-i} [--all|-a] [--extend|-e[--extend|-e]] [--verbose|-v] [--program|-p] [--numeric|-n] [--numeric-hosts] [--numeric-ports] [--numeric-users] [--continuous|-c]</p><p>netstat {--groups|-g} [--numeric|-n] [--numeric-hosts] [--numeric-ports] [--numeric-users] [--continuous|-c]</p><p>netstat {--masquerade|-M} [--extend|-e] [--numeric|-n] [--numeric-hosts] [--numeric-ports] [--numeric-users] [--continuous|-c]</p><p>netstat {--statistics|-s} [--tcp|-t] [--udp|-u] [--udplite|-U] [--sctp|-S] [--raw|-w]</p><p>netstat {--version|-V}</p><p>netstat {--help|-h}</p><p>address_family_options:</p><p>[-4|--inet] [-6|--inet6] [--protocol={inet,inet6,unix,ipx,ax25,netrom,ddp,bluetooth, ... } ] [--unix|-x] [--inet|--ip|--tcpip] [--ax25] [--x25] [--rose] [--ash] [--bluetooth] [--ipx] [--netrom] [--ddp|--appletalk] [--econet|--ec]</p><h2>NOTES</h2>
<p>This program is mostly obsolete. Replacement for <b>netstat</b> is <b>ss</b>. Replacement for <b>netstat -r</b> is <b>ip route</b>. Replacement for <b>netstat -i</b> is <b>ip -s link</b>. Replacement for <b>netstat -g</b> is <b>ip maddr</b>.</p>
 <h2>DESCRIPTION</h2>
<p><b>Netstat</b> prints information about the Linux networking subsystem. The type of information printed is controlled by the first argument, as follows:</p> <h3>(none)</h3>
<p>By default, <b>netstat</b> displays a list of open sockets. If you don't specify any address families, then the active sockets of all configured address families will be printed.</p> <h3>--route, -r</h3>
<p>Display the kernel routing tables. See the description in <b><a href="/docs/linux/man/8-route/">route</a></b>(8) for details. <b>netstat -r</b> and <b>route -e</b> produce the same output.</p> <h3>--groups, -g</h3>
<p>Display multicast group membership information for IPv4 and IPv6.</p> <h3>--interfaces, -i</h3>
<p>Display a table of all network interfaces.</p> <h3>--masquerade, -M</h3>
<p>Display a list of masqueraded connections.</p> <h3>--statistics, -s</h3>
<p>Display summary statistics for each protocol.</p> <h2>OPTIONS</h2> <h3>--verbose, -v</h3>
<p>Tell the user what is going on by being verbose. Especially print some useful information about unconfigured address families.</p> <h3>--wide, -W</h3>
<p>Do not truncate IP addresses by using output as wide as needed. This is optional for now to not break existing scripts.</p> <h3>--numeric, -n</h3>
<p>Show numerical addresses instead of trying to determine symbolic host, port or user names.</p> <h3>--numeric-hosts</h3>
<p>shows numerical host addresses but does not affect the resolution of port or user names.</p> <h3>--numeric-ports</h3>
<p>shows numerical port numbers but does not affect the resolution of host or user names.</p> <h3>--numeric-users</h3>
<p>shows numerical user IDs but does not affect the resolution of host or port names.</p>
 <h3>--protocol=<i>family</i>, <b>-A</b></h3>
<p>Specifies the address families (perhaps better described as low level protocols) for which connections are to be shown. <i>family</i> is a comma (',') separated list of address family keywords like <b>inet</b>, <b>inet6</b>, <b>unix</b>, <b>ipx</b>, <b>ax25</b>, <b>netrom</b>, <b>econet</b>, <b>ddp</b>, and <b>bluetooth</b>. This has the same effect as using the <b>--inet</b>|<b>-4</b>, <b>--inet6</b>|<b>-6</b>, <b>--unix</b>|<b>-x</b>, <b>--ipx</b>, <b>--ax25</b>, <b>--netrom</b>, <b>--ddp</b>, and <b>--bluetooth</b> options.</p>
<p>The address family <b>inet</b> (Iv4) includes raw, udp, udplite and tcp protocol sockets.</p>
<p>The address family <b>bluetooth</b> (Iv4) includes l2cap and rfcomm protocol sockets.</p> <h3>-c, --continuous</h3>
<p>This will cause <b>netstat</b> to print the selected information every second continuously.</p> <h3>-e, --extend</h3>
<p>Display additional information. Use this option twice for maximum detail.</p> <h3>-o, --timers</h3>
<p>Include information related to networking timers.</p> <h3>-p, --program</h3>
<p>Show the PID and name of the program to which each socket belongs. A hyphen is shown if the socket belongs to the kernel (e.g. a kernel service, or the process has exited but the socket hasn't finished closing yet).</p> <h3>-l, --listening</h3>
<p>Show only listening sockets. (These are omitted by default.)</p> <h3>-a, --all</h3>
<p>Show both listening and non-listening sockets. With the <b>--interfaces</b> option, show interfaces that are not up</p> <h3>-F</h3>
<p>Print routing information from the FIB. (This is the default.)</p> <h3>-C</h3>
<p>Print routing information from the route cache.</p> <h2>OUTPUT</h2> <h3>Active Internet connections (TCP, UDP, UDPLite, raw)</h3> <h3>Proto</h3>
<p>The protocol (tcp, udp, udpl, raw) used by the socket.</p> <h3>Recv-Q</h3>
<p>Established: The count of bytes not copied by the user program connected to this socket. Listening: Since Kernel 2.6.18 this column contains the current syn backlog.</p> <h3>Send-Q</h3>
<p>Established: The count of bytes not acknowledged by the remote host. Listening: Since Kernel 2.6.18 this column contains the maximum size of the syn backlog.</p> <h3>Local Address</h3>
<p>Address and port number of the local end of the socket. Unless the <b>--numeric</b> (<b>-n</b>) option is specified, the socket address is resolved to its canonical host name (FQDN), and the port number is translated into the corresponding service name.</p> <h3>Foreign Address</h3>
<p>Address and port number of the remote end of the socket. Analogous to &quot;Local Address&quot;.</p> <h3>State</h3>
<p>The state of the socket. Since there are no states in raw mode and usually no states used in UDP and UDPLite, this column may be left blank. Normally this can be one of several values:</p>
<dl> 
<dt><i>ESTABLISHED</i></dt> 
<dd>The socket has an established connection.</dd> 
<dt><i>SYN_SENT</i></dt> 
<dd>The socket is actively attempting to establish a connection.</dd> 
<dt><i>SYN_RECV</i></dt> 
<dd>A connection request has been received from the network.</dd> 
<dt><i>FIN_WAIT1</i></dt> 
<dd>The socket is closed, and the connection is shutting down.</dd> 
<dt><i>FIN_WAIT2</i></dt> 
<dd>Connection is closed, and the socket is waiting for a shutdown from the remote end.</dd> 
<dt><i>TIME_WAIT</i></dt> 
<dd>The socket is waiting after close to handle packets still in the network.</dd> 
<dt><i>CLOSE</i></dt> 
<dd>The socket is not being used.</dd> 
<dt><i>CLOSE_WAIT</i></dt> 
<dd>The remote end has shut down, waiting for the socket to close.</dd> 
<dt><i>LAST_ACK</i></dt> 
<dd>The remote end has shut down, and the socket is closed. Waiting for acknowledgement.</dd> 
<dt><i>LISTEN</i></dt> 
<dd>The socket is listening for incoming connections. Such sockets are not included in the output unless you specify the <b>--listening</b> (<b>-l</b>) or <b>--all</b> (<b>-a</b>) option.</dd> 
<dt><i>CLOSING</i></dt> 
<dd>Both sockets are shut down but we still don't have all our data sent.</dd> 
<dt><i>UNKNOWN</i></dt> 
<dd>The state of the socket is unknown.</dd>
</dl> <h3>User</h3>
<p>The username or the user id (UID) of the owner of the socket.</p> <h3>PID/Program name</h3>
<p>Slash-separated pair of the process id (PID) and process name of the process that owns the socket. <b>--program</b> causes this column to be included. You will also need <i>superuser</i> privileges to see this information on sockets you don't own. This identification information is not yet available for IPX sockets.</p> <h3>Timer</h3>
<p>TCP timer associated with this socket. The format is timer(a/b/c). The timer is one of the following values:</p>
<dl> 
<dt><i>off</i></dt> 
<dd>There is no timer set for this socket.</dd> 
<dt><i>on</i></dt> 
<dd>The retransmission timer is active for the socket.</dd> 
<dt><i>keepalive</i></dt> 
<dd>The keepalive timer is active for the socket.</dd> 
<dt><i>timewait</i></dt> 
<dd>The connection is closing and the timewait timer is active for the socket.</dd>
</dl>
<p>The values in the brackets:</p>
<dl> 
<dt><i>a</i></dt> 
<dd>Timer value.</dd> 
<dt><i>b</i></dt> 
<dd>Number of retransmissions sent.</dd> 
<dt><i>c</i></dt> 
<dd>Number of keepalives sent.</dd>
</dl> <h3>Active UNIX domain Sockets</h3> <h3>Proto</h3>
<p>The protocol (usually unix) used by the socket.</p> <h3>RefCnt</h3>
<p>The reference count (i.e. attached processes via this socket).</p> <h3>Flags</h3>
<p>The flags displayed is SO_ACCEPTON (displayed as <b>ACC</b>), SO_WAITDATA (<b>W</b>) or SO_NOSPACE (<b>N</b>). SO_ACCECPTON is used on unconnected sockets if their corresponding processes are waiting for a connect request. The other flags are not of normal interest.</p> <h3>Type</h3>
<p>There are several types of socket access:</p>
<dl> 
<dt><i>SOCK_DGRAM</i></dt> 
<dd>The socket is used in Datagram (connectionless) mode.</dd> 
<dt><i>SOCK_STREAM</i></dt> 
<dd>This is a stream (connection) socket.</dd> 
<dt><i>SOCK_RAW</i></dt> 
<dd>The socket is used as a raw socket.</dd> 
<dt><i>SOCK_RDM</i></dt> 
<dd>This one serves reliably-delivered messages.</dd> 
<dt><i>SOCK_SEQPACKET</i></dt> 
<dd>This is a sequential packet socket.</dd> 
<dt><i>SOCK_PACKET</i></dt> 
<dd>Raw interface access socket.</dd> 
<dt><i>UNKNOWN</i></dt> 
<dd>Who ever knows what the future will bring us - just fill in here :-)</dd>
</dl> <h3>State</h3>
<p>This field will contain one of the following Keywords:</p>
<dl> 
<dt><i>FREE</i></dt> 
<dd>The socket is not allocated</dd> 
<dt><i>LISTENING</i></dt> 
<dd>The socket is listening for a connection request. Such sockets are only included in the output if you specify the <b>--listening</b> (<b>-l</b>) or <b>--all</b> (<b>-a</b>) option.</dd> 
<dt><i>CONNECTING</i></dt> 
<dd>The socket is about to establish a connection.</dd> 
<dt><i>CONNECTED</i></dt> 
<dd>The socket is connected.</dd> 
<dt><i>DISCONNECTING</i></dt> 
<dd>The socket is disconnecting.</dd> 
<dt><i>(empty)</i></dt> 
<dd>The socket is not connected to another one.</dd> 
<dt><i>UNKNOWN</i></dt> 
<dd>This state should never happen.</dd>
</dl> <h3>PID/Program name</h3>
<p>Process ID (PID) and process name of the process that has the socket open. More info available in <b>Active Internet connections</b> section written above.</p> <h3>Path</h3>
<p>This is the path name as which the corresponding processes attached to the socket.</p> <h3>Active IPX sockets</h3>
<p>(this needs to be done by somebody who knows it)</p> <h3>Active NET/ROM sockets</h3>
<p>(this needs to be done by somebody who knows it)</p> <h3>Active AX.25 sockets</h3>
<p>(this needs to be done by somebody who knows it)</p> <h2>FILES</h2>
<p><i>/etc/services</i> -- The services translation file</p>
<p><i>/proc</i> -- Mount point for the proc filesystem, which gives access to kernel status information via the following files.</p>
<p><i>/proc/net/dev</i> -- device information</p>
<p><i>/proc/net/raw</i> -- raw socket information</p>
<p><i>/proc/net/tcp</i> -- TCP socket information</p>
<p><i>/proc/net/udp</i> -- UDP socket information</p>
<p><i>/proc/net/udplite</i> -- UDPLite socket information</p>
<p><i>/proc/net/igmp</i> -- IGMP multicast information</p>
<p><i>/proc/net/unix</i> -- Unix domain socket information</p>
<p><i>/proc/net/ipx</i> -- IPX socket information</p>
<p><i>/proc/net/ax25</i> -- AX25 socket information</p>
<p><i>/proc/net/appletalk</i> -- DDP (appletalk) socket information</p>
<p><i>/proc/net/nr</i> -- NET/ROM socket information</p>
<p><i>/proc/net/route</i> -- IP routing information</p>
<p><i>/proc/net/ax25_route</i> -- AX25 routing information</p>
<p><i>/proc/net/ipx_route</i> -- IPX routing information</p>
<p><i>/proc/net/nr_nodes</i> -- NET/ROM nodelist</p>
<p><i>/proc/net/nr_neigh</i> -- NET/ROM neighbours</p>
<p><i>/proc/net/ip_masquerade</i> -- masqueraded connections</p>
<p><i>/sys/kernel/debug/bluetooth/l2cap</i> -- Bluetooth L2CAP information</p>
<p><i>/sys/kernel/debug/bluetooth/rfcomm</i> -- Bluetooth serial connections</p>
<p><i>/proc/net/snmp</i> -- statistics <br/>
</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-route/">route</a></b>(8), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8), <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p> <h2>BUGS</h2>
<p>Occasionally strange information may appear if a socket changes as it is viewed. This is unlikely to occur.</p> <h2>AUTHORS</h2>
<p>The netstat user interface was written by Fred Baumgarten &lt;dc6iq@insu1.etec.uni-karlsruhe.de&gt;, the man page basically by Matt Welsh &lt;mdw@tc.cornell.edu&gt;. It was updated by Alan Cox &lt;Alan.Cox@linux.org&gt;, updated again by Tuan Hoang &lt;tqhoang@bigfoot.com&gt;. The man page and the command included in the net-tools package is totally rewritten by Bernd Eckenfels &lt;ecki@linux.de&gt;. UDPLite options were added by Brian Micek &lt;bmicek@gmail.com&gt;</p>

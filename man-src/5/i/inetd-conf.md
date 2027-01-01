---
title: "inetd.conf(5)"
name: "inetd-conf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-inetd-conf/"
description: "inetd, inetd.conf – internet super-server"
---

<p><code>inetd</code>, <code>inetd.conf</code> – internet super-server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>inetd</code></td> <td>[<code>-d</code>] [<code>-E</code>] [<code>-i</code>] [<code>-l</code>] [<code>-q</code> <var>length</var>] [<code>-R</code> <var>rate</var>] [<var>configuration_file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>inetd</code> listens for connections on certain internet sockets. When a connection is found on one of its sockets, it decides what service the socket corresponds to, and invokes a program to service the request. After the program is finished, it continues to listen on the socket (except in some cases which will be described below). Essentially, <code>inetd</code> allows running one daemon to invoke several others, reducing load on the system.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-d</code></dt> 
<dd>Turns on debugging.</dd> 
<dt><code>-E</code></dt> 
<dd>Prevents <code>inetd</code> from laundering the environment. Without this option a selection of potentially harmful environment variables, including PATH, will be removed and not inherited by services.</dd> 
<dt><code>-i</code></dt> 
<dd>Makes the program not daemonize itself.</dd> 
<dt><code>-l</code></dt> 
<dd>Turns on libwrap connection logging and access control. Internal services cannot be wrapped. When enabled, /usr/sbin/tcpd is silently not executed even if present in /etc/inetd.conf and instead libwrap is called directly by inetd.</dd> 
<dt><code>-q</code> <var>length</var></dt> 
<dd>Specify the length of the <a href="/docs/linux/man/2-listen/">listen</a>(2) connections queue; the default is 128.</dd> 
<dt><code>-R</code> <var>rate</var></dt> 
<dd>Specify the maximum number of times a service can be invoked in one minute; the default is 256. If a service exceeds this limit, <code>inetd</code> will log the problem and stop servicing requests for the specific service for ten minutes. See also the wait/nowait configuration fields below.</dd>
</dl>
<p>Upon execution, <code>inetd</code> reads its configuration information from a configuration file which, by default, is /etc/inetd.conf. There must be an entry for each field of the configuration file, with entries for each field separated by a tab or a space. Comments are denoted by a “#” at the beginning of a line. The fields of the configuration file are as follows:</p> <pre>service name
socket type
protocol[,sndbuf=size][,rcvbuf=size]
wait/nowait[.max]
user[.group] or user[:group]
server program
server program arguments</pre> <p>To specify a Sun-RPC based service, the entry would contain these fields.</p> <pre>service name/version
socket type
rpc/protocol[,sndbuf=size][,rcvbuf=size]
wait/nowait[.max]
user[.group] or user[:group]
server program
server program arguments</pre> <p>For internet services, the first field of the line may also have a host address specifier prefixed to it, separated from the service name by a colon. If this is done, the string before the colon in the first field indicates what local address <code>inetd</code> should use when listening for that service. Multiple local addresses can be specified on the same line, separated by commas. Numeric IP addresses in dotted-quad notation can be used as well as symbolic hostnames. Symbolic hostnames are looked up using <code>getaddrinfo</code>(). If a hostname has multiple address mappings, inetd creates a socket to listen on each address.</p>
<p>The single character “*” indicates <code>INADDR_ANY</code>, meaning “all local addresses”. To avoid repeating an address that occurs frequently, a line with a host address specifier and colon, but no further fields, causes the host address specifier to be remembered and used for all further lines with no explicit host specifier (until another such line or the end of the file). A line</p>
<p><code>*:</code></p><p>is implicitly provided at the top of the file; thus, traditional configuration files (which have no host address specifiers) will be interpreted in the traditional manner, with all services listened for on all local addresses. If the protocol is “unix”, this value is ignored.</p><p>The <i>service name</i> entry is the name of a valid service in the file /etc/services or a port number. For “internal” services (discussed below), the service name <i>must</i> be the official name of the service (that is, the first entry in /etc/services). When used to specify a Sun-RPC based service, this field is a valid RPC service name in the file /etc/rpc. The part on the right of the “/” is the RPC version number. This can simply be a single numeric argument or a range of versions. A range is bounded by the low version to the high version - “rusers/1-3”. For UNIX-domain sockets this field specifies the path name of the socket.</p>
<p>The <i>socket type</i> should be one of “stream” or “dgram”, depending on whether the socket is a stream or datagram socket.</p>
<p>The <i>protocol</i> must be a valid protocol as given in /etc/protocols or “unix”. Examples might be “tcp” or “udp”. RPC based services are specified with the “rpc/tcp” or “rpc/udp” service type. “tcp” and “udp” will be recognized as “TCP or UDP over both IPv4 and IPv6.” If you need to specify IPv4 or IPv6 explicitly, use something like “tcp4” or “udp6”. A <i>protocol</i> of “unix” is used to specify a socket in the UNIX-domain.</p>
<p>In addition to the protocol, the configuration file may specify the send and receive socket buffer sizes for the listening socket. This is especially useful for TCP as the window scale factor, which is based on the receive socket buffer size, is advertised when the connection handshake occurs, thus the socket buffer size for the server must be set on the listen socket. By increasing the socket buffer sizes, better TCP performance may be realized in some situations. The socket buffer sizes are specified by appending their values to the protocol specification as follows:</p> <pre>tcp,rcvbuf=16384
tcp,sndbuf=64k
tcp,rcvbuf=64k,sndbuf=1m</pre> <p>A literal value may be specified, or modified using ‘k’ to indicate kilobytes or ‘m’ to indicate megabytes.</p>
<p>The <i>wait/nowait</i> entry is used to tell <code>inetd</code> if it should wait for the server program to return, or continue processing connections on the socket. If a datagram server connects to its peer, freeing the socket so <code>inetd</code> can receive further messages on the socket, it is said to be a “multi-threaded” server, and should use the “nowait” entry. For datagram servers which process all incoming datagrams on a socket and eventually time out, the server is said to be “single-threaded” and should use a “wait” entry. comsat(8) (biff(1)) and talkd(8) are both examples of the latter type of datagram server. The optional “max” suffix (separated from “wait” or “nowait” by a dot) specifies the maximum number of times a service can be invoked in one minute; the default is 256. If a service exceeds this limit, <code>inetd</code> will log the problem and stop servicing requests for the specific service for ten minutes. See also the <code>-R</code> option above.</p>
<p>Stream servers are usually marked as “nowait” but if a single server process is to handle multiple connections, it may be marked as “wait”. The master socket will then be passed as fd 0 to the server, which will then need to accept the incoming connection. The server should eventually time out and exit when no more connections are active. <code>inetd</code> will continue to listen on the master socket for connections, so the server should not close it when it exits.</p>
<p>The <i>user</i> entry should contain the user name of the user as whom the server should run. This allows for servers to be given less permission than root. An optional group name can be specified by appending a dot to the user name followed by the group name. This allows for servers to run with a different (primary) group ID than specified in the password file. If a group is specified and user is not root, the supplementary groups associated with that user will still be set.</p>
<p>The <i>server program</i> entry should contain the pathname of the program which is to be executed by <code>inetd</code> when a request is found on its socket. If <code>inetd</code> provides this service internally, this entry should be “internal”.</p>
<p>The <i>server program arguments</i> should be just as arguments normally are, starting with argv[0], which is the name of the program. If the service is provided internally, the word “internal” should take the place of this entry.</p>
<p><code>inetd</code> provides several “trivial” services internally by use of routines within itself. These services are “echo”, “discard”, “chargen” (character generator), “daytime” (human readable time), and “time” (machine readable time, in the form of the number of seconds since midnight, January 1, 1900). All of these services are TCP based. For details of these services, consult the appropriate RFC from the Network Information Center.</p>
<p><code>inetd</code> rereads its configuration file when it receives a hangup signal, <code>SIGHUP</code>. Services may be added, deleted or modified when the configuration file is reread.</p> <h3>libwrap</h3>
<p>Support for TCP wrappers is included with <code>inetd</code> to provide built-in tcpd-like access control functionality. An external tcpd program is not needed. You do not need to change the /etc/inetd.conf server-program entry to enable this capability. <code>inetd</code> uses /etc/hosts.allow and /etc/hosts.deny for access control facility configurations, as described in <a href="/docs/linux/man/5-hosts_access/">hosts_access</a>(5).</p> <h3>IPv6 TCP/UDP behavior</h3>
<p>The default is to run two servers: one for IPv4 and one for IPv6 traffic. If you have different requirements then you may specify one or two separate lines in inetd.conf, for “tcp4” and “tcp6”.</p>
<p>Under various combinations of IPv4/v6 daemon settings, <code>inetd</code> will behave as follows:</p>
<ul> <li>If you have only one server on “tcp4”, IPv4 traffic will be routed to the server. IPv6 traffic will not be accepted.</li> <li>If you have two servers on “tcp4” and “tcp6”, IPv4 traffic will be routed to the server on “tcp4”, and IPv6 traffic will go to the server on “tcp6”, which is identical to the default behaviour when only “tcp” is specified.</li> <li>If you have only one server on “tcp6”, only IPv6 traffic will be routed to the server. <p>The special “tcp46” parameter can be used for obsolete servers which require to receive IPv4 connections mapped in an IPv6 socket. Its usage is discouraged.</p> </li>
</ul> <h2>FILES</h2>
<dl> 
<dt>/etc/inetd.conf</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>fingerd(8), ftpd(8), identd(8), talkd(8)</p> <h2>HISTORY</h2>
<p>The <code>inetd</code> command appeared in 4.3BSD. Support for Sun-RPC based services is modelled after that provided by SunOS 4.1. IPv6 support was added by the KAME project in 1999.</p>
<p>Marco d'Itri ported this code from OpenBSD in summer 2002 and added socket buffers tuning and libwrap support from the NetBSD source tree.</p> <h2>BUGS</h2>
<p>On Linux systems, the daemon cannot reload its configuration and needs to be restarted when the host address for a service is changed between “*” and a specific address.</p>
<p>Server programs used with “dgram” “udp” “nowait” must read from the network socket, or <code>inetd</code> will spawn processes until the maximum is reached.</p>
<p>Host address specifiers, while they make conceptual sense for RPC services, do not work entirely correctly. This is largely because the portmapper interface does not provide a way to register different ports for the same service on different local addresses. Provided you never have more than one entry for a given RPC service, everything should work correctly. (Note that default host address specifiers do apply to RPC lines with no explicit specifier.)</p>

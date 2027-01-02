---
title: "uftpproxyd(1)"
name: "uftpproxyd"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uftpproxyd/"
description: "uftpproxyd – Encrypted UDP based ftp with multicast - proxy daemon"
---

<p>uftpproxyd – Encrypted UDP based ftp with multicast - proxy daemon</p> <h2>SYNOPSIS</h2>
<pre><code>uftpproxyd { -s { dest | fp=fingerprint } | -c | -r }
[ -d ] [ -p port ] [ -t ttl ] [ -Q dscp ]
[ -N priority ] [ -O out_multi_interface ]
[ -U UID ] [ -q dest_port ] [ -m ] [ -x log_level ]
[ -H hb_server[:port][,hb_server[:port]...] ]
[ -g max_log_size ] [ -n max_log_count ]
[ -h hb_interval ] [ -B udp_buf_size ] [ -L logfile ]
[ -P pidfile ] [ -C clientlist_file ] [ -o ]
[ -S serverlist_file ] [ -k keyfile[,keyfile...] ]
[ -K rsa:key_len | ec:curve[,rsa:key_len | ec:curve...]]
[ -e ecdh_curve ] [ -I interface[,interface...] ]
[ -M pub_mcast_addr[,pub_mcast_addr...] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>uftpproxyd</b> is the proxy daemon of the UFTP suite. It performs multicast tunneling, NAT traversal, and client response aggregation. It is used in one of two scenarios. The first is when the server and one or more clients are on separate networks and cannot be reached directly via multicast, and/or one or both sides are behind a firewall or NAT'ed. This allows applications to function when there is little to no access to routers. The second is when the server can contact clients directly but there are too many of them to directly handle the responses. This allows greater scalability.</p>
<p>The proxy can run in one of three modes: a server proxy, a client proxy, or response proxy.</p>
<p>A server proxy is typically local to a server and acts as the upstream end of a multicast tunnel. It listens on the public multicast address (and private multicast address when specified) and forwards downstream packets to a specific address downstream. Upstream packets are forwarded back where the announcement originated from.</p>
<p>A client proxy is typically local to one or more clients and forms the downstream end of a multicast tunnel. It receives unicast data from one or more server proxies and forwards downstream traffic to the multicast address specified in the packet header. Upstream traffic from clients is gathered and forwarded back where the announcement came from as an aggregated response.</p>
<p>If a client proxy is behind a firewall, the proxy can send a heartbeat message to the upstream proxy to make a pinhole in the firewall that the upstream server proxy can connect to. If the client proxy is also NATed, the upstream server proxy may not know the IP/port of the client proxy, so the server proxy can be configured to wait for a heartbeat message, and use the IP/port the heartbeat came from as its downstream address. If the server proxy is also behind a firewall or NAT, a second server proxy on a machine with a publicly accessible IP can be inserted between the first server proxy and the client proxy. In this case, the first server proxy is set up to use the second as its downstream address, and the second server proxy is set up to use the first heartbeat it receives from a client proxy as its downstream address.</p>
<p>A response proxy functions as a response aggregator in situations where the server has direct multicast accessibility to clients but the number of clients are too high for the server to handle itself. It listens on the public multicast address (and private multicast address when specified), but does not forward packets from the server since those packets reach clients directly. It does however send some messages directly to clients in the process of establishing encryption keys. Upstream traffic from clients is gathered and forwarded back where the announcement came from as an aggregated response. Messages sent directly from response proxies to clients use multicast (either the primary public address, or the private address, depending on the message).</p>
 <h2>EXAMPLES</h2> <h3>Server / Client Proxies</h3>
<pre>Figure 1
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
x                                              Network A   x
x   ----------                                             x
x   | Server |                                             x
x   ----------                                             x
x        |                                                 x
x        |  multicast                                      x
x        |                                                 x
x        |-----------------------------------------        x
x        |                   |                    |        x
x        v                   v                    v        x
x   ----------------    ----------------      ----------   x
x   | Server Proxy |    | Server Proxy |      | Client |   x
x   ----------------    ----------------      ----------   x
x        |                   |                             x
x        |  unicast          |  unicast                    x
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
         |                   |
         |                   ------------
         |                              |
xxxxxxxxxxxxxxxxxxxxxxxxxxxxx   xxxxxxxxxxxxxxxxxxxxxxxxxxxx
x        |       Network B  x   x       |       Network C  x
x        v                  x   x       v                  x
x  ----------------         x   x  ----------------        x
x  | Client Proxy |         x   x  | Client Proxy |        x
x  ----------------         x   x  ----------------        x
x       |                   x   x       |                  x
x       |  multicast        x   x       |  multicast       x
x       |                   x   x       |                  x
x       |-------------      x   x       |------------      x
x       |            |      x   x       |           |      x
x       v            v      x   x       v           v      x
x  ----------   ----------  x   x  ----------  ----------  x
x  | Client |   | Client |  x   x  | Client |  | Client |  x
x  ----------   ----------  x   x  ----------  ----------  x
x                           x   x                          x
xxxxxxxxxxxxxxxxxxxxxxxxxxxxx   xxxxxxxxxxxxxxxxxxxxxxxxxxxx</pre>

<p>In Figure 1 above there are a server and five clients. The server and one client are on network A, two clients are on network B, and two clients are on network C. There is one client proxy on network B and one on network C. On network A are two server proxies, one configured to send to the client proxy on network B and the other configured to send to the client proxy on network C.</p>
<p>Client proxies normally should NOT run on the same machine as a client. Doing so can result in the server getting confused when it sees messages coming from a proxy and a client with the same IP and therefore cannot tell the difference. This can only work if the machine has multiple IPs and the client proxy and client listen on different IPs.</p>
<p>NOTE: When using proxies in environments where private IP addresses are in use (10.x.x.x, 172.16-31.x.x, 192.168.x.x), it is strongly recommended to assign a unique ID to each client and client proxy, and for servers to call out clients by unique ID instead of name/IP. This prevents IP address collisions at the server between two clients with the same local IP.</p>
 <h3>Response Proxies</h3>
<pre>Figure 2
     ----------
 |--&gt;| Server |
 |   ----------
 |      |
 |      |  multicast
 |      |
 |      |--------------------------------------
 |      |          |               |          |
 |      |          v               |          v
 |      |   ------------------     |   ------------------
 |      |   | Response Proxy |     |   | Response Proxy |
 |      v   ------------------     v   ------------------
 |  ----------    ^      |     ----------    ^       |
 |  | Client |    |      |     | Client |    |       |
 |  ----------    |      |     ----------    |       |
 |      |         |      |         |         |       |
 |      |         |      |         |         |       |
 |      -----------      |         ------------      |
 |    client response    |       client response     |
 |                       |                           |
 |     proxy response    |                           | 
 -----------------------------------------------------</pre>

<p>Figure 2 shows a simplified setup involving a server, two clients, and two response proxies, all on the same network segment. In this environment, multicast messages from each proxy reach both clients, not just the client it serves.</p>

<pre>Figure 3
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
x                                               Network A  x
x   ----------                                             x
x -&gt;| Server |&lt;----------------------------------          x
x | ----------                                  |          x
x |      |                                      |          x
x |      |  multicast                           |          x
x |      |                                      |          x
x |      |                                      |          x
x | ------------------------------------------  |          x
x | |        |                     |         |  |          x
x | |        v                     |         v  |          x
x | |  ------------------          |   ------------------  x
x | |  | Response Proxy |          |   | Response Proxy |  x
x | |  ------------------          |   ------------------  x
x | |    |       ^                 |           ^           x
x |/|\----       |                 |           |           x
x   |            |            ----/|\-----------           x
x   |            |            |    |                       x
x   |            |            |    |                       x
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx|xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   |             |            |    |     
   |             ------------||    |     
xxxxxxxxxxxxxxxxxxxxxxxxxxxx || xxxxxxxxxxxxxxxxxxxxxxxxxxxx
x  |           Network B   x || x  |           Network C   x
x  |                       x || x  |                       x
x  |                       x || x  |                       x
x  ------------------      x || x  ------------------      x
x       |           |      x || x       |           |      x
x       v           v      x || x       v           v      x
x  ----------  ----------  x || x  ----------  ----------  x
x  | Client |  | Client |  x || x  | Client |  | Client |  x
x  ----------  ----------  x || x  ----------  ----------  x
x       |           |      x || x       |           |      x
x       -------------------x-||-x--------------------      x
x                          x    x                          x
xxxxxxxxxxxxxxxxxxxxxxxxxxxx    xxxxxxxxxxxxxxxxxxxxxxxxxxxx</pre>

<p>In Figure 3, there are two response proxies local to the server and four clients in two remote networks, with each response proxy handling the clients from one network. Multicast messages from each proxy would reach all clients, not just the clients it serves. Even though the proxies are offloading work from the server in handling client responses, the server's network still has to handle responses from all clients since the proxies are on the server's network. As a result, this setup has limited scalability.</p>

<pre>Figure 4
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
x                Network A   x
x   ----------               x
x -&gt;| Server |&lt;--------------x----------------
x | ----------               x               |
x |      |                   x               |
x |      |  multicast        x               |
x |      |                   x               |
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx               |
  |      |                                   |
  |      |--------------------------         |
  |      |                         |         |
xxxxxxxxxxxxxxxxxxxxxxxxxxxx    xxxxxxxxxxxxxxxxxxxxxxxxxxxx
x |      |     Network B1  x    x  |         | Network C1  x
x | -------                x    x  |-------  |             x
x | |     |                x    x  |      |  |             x
x | |     v                x    x  |      v  |             x
x | |  ------------------  x    x  |   ------------------  x
x | |  | Response Proxy |  x    x  |   | Response Proxy |  x
x | |  ------------------  x    x  |   ------------------  x
x | |    |       ^         x    x  |           ^           x
x |/|\----       |         x    x  |           |           x
x   |            |         x  --x-/|\-----------           x
x   |            |         x  | x  |                       x
x   |            |         x  | x  |                       x
xxxxxxxxxxxxxxxxxxxxxxxxxxxx  | xxxxxxxxxxxxxxxxxxxxxxxxxxxx
   |             |            |    |     
   |             ------------||    |     
xxxxxxxxxxxxxxxxxxxxxxxxxxxx || xxxxxxxxxxxxxxxxxxxxxxxxxxxx
x  |           Network B2  x || x  |           Network C2  x
x  |                       x || x  |                       x
x  |                       x || x  |                       x
x  ------------------      x || x  ------------------      x
x       |           |      x || x       |           |      x
x       v           v      x || x       v           v      x
x  ----------  ----------  x || x  ----------  ----------  x
x  | Client |  | Client |  x || x  | Client |  | Client |  x
x  ----------  ----------  x || x  ----------  ----------  x
x       |           |      x || x       |           |      x
x       -------------------x-||-x--------------------      x
x                          x    x                          x
xxxxxxxxxxxxxxxxxxxxxxxxxxxx    xxxxxxxxxxxxxxxxxxxxxxxxxxxx</pre>

<p>In Figure 4, each proxy is at least one hop away from the clients it serves, and at least one hop away from the server. In this case, multicast messages from each proxy only go to the clients it serves. Also, since the proxies are not on the same network as the server, messages coming from the client don't have any effect on the server's local network. A setup like this is the most scalable, and is the most flexible since another server on a different network can utilize the response proxies in the same way.</p>
 <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-s</b> { <i>dest</i> | <b>fp=</b><i>fingerprint</i> }</dt> 
<dd>Sets up the proxy as a server proxy. If dest is specified, this is the name/IP of the downstream client proxy. If fingerprint is specified, this designates the public key signature of the downstream proxy. When this proxy gets a heartbeat message signed with the matching key, it will use the source IP:port of the heartbeat for its downstream address. Exactly one of <b>-s</b>, <b>-c</b>, or<b> </b>-r must be specified.</dd> 
<dt><b>-c</b></dt> 
<dd>Sets up the proxy as a client proxy. Exactly one of <b>-s</b>, <b>-c</b>, or<b> </b>-r must be specified.</dd> 
<dt><b>-r</b></dt> 
<dd>Sets up the proxy as a response proxy. Exactly one of <b>-s</b>, <b>-c</b>, or <b>-r</b> must be specified.</dd> 
<dt><b>-d</b></dt> 
<dd>Enable debug mode. The process will run in the foreground and all output will go to stderr. If specified, the <b>-L</b> option is ignored.</dd> 
<dt><b>-p</b><i> port</i></dt> 
<dd>The UDP port number to listen on. Default is <b>1044</b>.</dd> 
<dt><b>-t</b><i> ttl</i></dt> 
<dd>Specifies the time-to-live for multicast packets. Default is <b>1</b>.</dd> 
<dt><b>-N</b><i> priority</i></dt> 
<dd>Sets the process priority. On Windows systems, valid values are from <b>-2</b> to <b>2</b>, with a default of <b>0</b>. These correspond to the following priorities:  <pre>-2 High
-1 Above Normal
 0 Normal
 1 Below Normal
 2 Low</pre> <p>On all other systems, this is the &quot;nice&quot; value. Valid values are from <b>-20</b> to <b>19</b>p where <b>-20</b> is the highest priority and 19 is the lowest priority. Default is <b>0</b>.</p> </dd> 
<dt><b>-O</b><i> out_multi_interface</i></dt> 
<dd>The interface to send the data from. Can be specified either by interface name, by hostname, or by IP. If not specified, the default system interface is used. Applies only to client proxies.</dd> 
<dt><b>-U</b><i> UID</i></dt> 
<dd>The unique ID for this proxy, specified as an 8 digit hexadecimal number (0xnnnnnnnn). The default value is based on the IP address of the first listed multicast capable interface on the system. If this address is IPv4, the UID is the address. If it is IPv6, the UID is the last 4 bytes of the address.</dd> 
<dt><b>-q</b><i> dest_port</i></dt> 
<dd>The port number of the downstream proxy (for server proxies) or clients (for client proxies).</dd> 
<dt><b>-m</b></dt> 
<dd>For Windows systems using CNG, private keys are normally stored in the key container of the running user. Specifying this option stores keys in the system key container. Useful when running as a service. On non-Windows systems, this option has no effect.</dd> 
<dt><b>-x</b><i> log_level</i></dt> 
<dd>Specifies current logging level. Valid values are 0-5, with <b>0</b> being the least verbose and <b>5</b> being the most verbose. Default is <b>2</b>, which is consistent with logging prior to version 3.5.</dd> 
<dt><b>-H</b> <i>hb_server</i>[<b>:</b><i>port</i>][<b>,</b><i>hb_server</i>[<b>:</b><i>port</i>]...]</dt> 
<dd>Lists one or more proxies to send heartbeat messages to. When sending a signed heartbeat message, the first key listed under <b>-k</b> is used to sign the message. If port is not specified for a given proxy, the default port of <b>1044</b> is assumed.</dd> 
<dt><b>-h</b><i> hb_interval</i></dt> 
<dd>The time in seconds between sending heartbeat messages. Ignored if <b>-H</b> is not specified.</dd> 
<dt><b>-g</b><i> max_log_size</i></dt> 
<dd>Specifies the maximum log file size in MB. Once the log file reaches this size, the file is renamed with a .1 extension and a new log file is opened. For example, if the log file is <i>/tmp/uftpproxyd.log</i>, it will be renamed <i>/tmp/uftpproxyd.log.1</i> and a new <i>/tmp/uftpproxyd.log</i> will be created. Ignored if <b>-d</b> is specified. Valid values are 1-1024. Default is no log rolling.</dd> 
<dt><b>-n</b><i> max_log_count</i></dt> 
<dd>Specifies the maximum number of archive log files to keep when log rolling is active. When the log file rolls, archive logs are renamed with an incrementing numerical extension until the max is reached. Archive log files beyond the maximum are deleted. Ignored if <b>-g</b> is not specified. Valid values are 1-1000. Default is <b>5</b>.</dd> 
<dt><b>-B</b><i> buf_size</i></dt> 
<dd>The size in bytes of the UDP send buffer and receive buffer to use. Valid values are 65536-104857600 (64KB-100MB). Defaults to <b>262144</b>.</dd> 
<dt><b>-L</b><i> logfile</i></dt> 
<dd>Specifies the log file. Default is <i>/tmp/uftpproxyd.log</i> for UNIX-like systems systems, <i>C:\uftpproxyd_log.txt</i> for Windows.</dd> 
<dt><b>-Q</b><i> dscp</i></dt> 
<dd>Specifies the Differentiated Services Code Point (DSCP), formerly Type of Service (TOS), in the IP header for all outgoing packets. Valid values are 0-63 and may be specified in either decimal or hexadecimal. Default is <b>0</b>. <p>On Windows XP systems, the OS doesn't allow this parameter to be changed by default. To change this, add/modify the following DWORD registry value, set to 0, and reboot:</p> <p>HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\DisableUserTOSSetting</p> <p>Not currently supported on Windows Vista or later.</p> </dd> 
<dt><b>-P</b><i> pidfile</i></dt> 
<dd>The pidfile to write the daemon's pid to on startup. Default is no pidfile.</dd> 
<dt><b>-C</b><i> clientlist_file</i></dt> 
<dd>A file containing a list of clients the proxy will allow to receive files from. The file should contain the name/IP of a client followed by the client's public key fingerprint, with one on each line. The key specified by the client must match the fingerprint. Applies only to client proxies.  <pre>Example contents:
0x00001111|66:1E:C9:1D:FC:99:DB:60:B0:1A:F0:8F:CA:F4:28:27:A6:BE:94:BC
0x00002222</pre>  </dd> 
<dt><b>-o</b></dt> 
<dd>When applied to a server proxy or client proxy, use source specific multicast (SSM) to join all multicast groups. Setting this option requires that the public multicast address specified by <b>-M</b> is a valid SSM address, and requires the <b>-S</b> option to specify the IP addresses of server in order to join the relevant SSM group. This also requires servers talking to this proxy to use a SSM address for the private multicast address, otherwise the message will be rejected. <p>Valid SSM addresses are in the <i>232.0.0.0/8</i> range for IPv4 and the <i>ff30::/96</i> range for IPv6.</p>  </dd> 
<dt><b>-S</b><i> serverlist_file</i></dt> 
<dd>A file containing a list of servers. The file should contain the ID of the server, the IP address the proxy expects the server's request to come from, and optionally the server's public key fingerprint, with one entry for a server on each line. For client proxies, this is the list of servers the proxy will allow to connect, and the key specified by the server must match the fingerprint. For server proxies, the list of server IPs is used to join source specific multicast (SSM) groups if the <b>-o</b> option is specified. Response proxies perform both of the above functions. <p>This option is required if the <b>-o</b> option is also specified.</p>  <pre>Example contents:
0x11112222|192.168.1.101|66:1E:C9:1D:FC:99:DB:60:B0:1A:F0:8F:CA:F4:28:27:A6:BE:94:BC
0x11113333|fe80::213:72ff:fed6:69ca</pre>  </dd> 
<dt><b>-k</b> <i>keyfile</i>[<b>,</b><i>keyfile</i>...]</dt> 
 
<dt><b>-K</b> &quot;{ <b>rsa:</b><i>key_len</i> | <b>ec:</b><i>curve</i> }[<b>,</b>...]&quot;</dt> 
<dd>These two options are used to read and/or write the proxy's RSA/ECDSA private keys. <p>The -K option creates one or more RSA or ECDSA private keys. New keys are specified as either <b>rsa:</b><i>key_length</i>, which creates an RSA private key <i>key_length</i> bits wide, or as <b>ec:</b><i>curve</i>, which creates an EC key using the curve &quot;<i>curve</i>&quot;.</p> <p>The supported EC curves are secp256r1 (prime256v1), secp384r1, and secp521r1.</p> <p>If only <b>-K</b> is specified, the keys created are not persisted.</p> <p>If only <b>-k</b> is specified, this option reads RSA or ECDSA private keys from each keyfile.</p> <p>If <b>-k</b> and <b>-K</b> are specified, the keys created by <b>-K</b> are written to the keyfiles listed by <b>-k</b>. In this case, <b>-k</b> and <b>-K</b> must give the same number of items.</p> <p>If neither <b>-k</b> nor <b>-K</b> are specified, an ECDSA private key using curve secp256r1 is generated and not persisted.</p> <p>The definition of keyfile is dependent on the crypto library UFTP is compiled to use.</p> <p>On Windows systems, UFTP uses CNG (Cryptography API: Next Generation). Under CNG, all RSA and EC private keys must be stored in a key container (technically only keys used to sign data, but for UFTP's purposes this is the case). Key containers are internal to Windows, and each user (and the system) has its own set of key containers. In this case, key_file is actually the name of the key container.</p> <p>All other systems use OpenSSL for the crypto library (although under Windows UFTP can be also be built to use it). In this case, key_file specifies a file name where the RSA private key is stored unencrypted in PEM format (the OS is expected to protect this file). When both <b>-k</b> and <b>-K</b> are specified, the file is only written to if it does not currently exist. If the file does exist, an error message will be returned and the server will exit. When <b>-k</b> is not specified, the generated key is not persisted. These PEM files may also be manipulated via the openssl(1) command line tool.</p> <p>Keys can also be generated and viewed via the <b>uftp_keymgt</b>(1) utility.</p> </dd> 
<dt><b>-e</b><i> ecdh_curve</i></dt> 
<dd>Specifies the EC curve type to use for a response proxy's ECDH private key when operating in version 4 compatibility mode. If unspecified, the default curve is secp256r1. Ignored if <b>-r</b> is not specified.</dd> 
<dt><b>-I</b> <i>interface</i>[<b>,</b><i>interface</i>...]</dt> 
<dd>For server proxies, lists one or more interfaces to listen to multicast traffic on. For client proxies, the interface it reports itself as to servers and clients. Interfaces can be specified either by interface name, by hostname, or by IP. When receiving a closed group membership request, the client proxy will participate if any of these interfaces matches an IP in the announcement. The default is to listen on all active non-loopback interfaces. NOTE: Since Windows doesn't have named interfaces (not in the sense that UNIX-like systems do), only hostnames or IP addresses are accepted on Windows.</dd> 
<dt><b>-M</b> <i>pub_mcast_addr</i>[<b>,</b><i>pub_mcast_addr</i>...]</dt> 
<dd>The list of public multicast addresses to listen on. Used only by server proxies and response proxies. Default is <b>230.4.4.1</b>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt>0</dt> 
<dd>The proxy started successfully and is running in the background.</dd> 
<dt>1</dt> 
<dd>An invalid command line parameter was specified.</dd> 
<dt>2</dt> 
<dd>An error occurred while attempting to initialize network connections.</dd> 
<dt>3</dt> 
<dd>An error occurred while reading or generating cryptographic key data.</dd> 
<dt>4</dt> 
<dd>An error occurred while opening or rolling the log file.</dd> 
<dt>5</dt> 
<dd>A memory allocation error occurred.</dd> 
<dt>6</dt> 
<dd>The proxy was interrupted by the user.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>uftp</b>(1), <b>uftpd</b>(1), <b>uftp_keymgt</b>(1).</p> <h2>NOTES</h2>
<p>The latest version of UFTP can be found at http://uftp-multicast.sourceforge.net. UFTP is covered by the GNU General Public License. Commercial licenses and support are available from Dennis Bush (bush@tcnj.edu).</p>

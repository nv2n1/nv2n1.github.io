---
title: "edge(8)"
name: "edge"
section: "8"
letter: "e"
url: "/docs/linux/man/8-edge/"
description: "edge – n2n edge node daemon"
---

<p>edge – n2n edge node daemon</p> <h2>SYNOPSIS</h2>
<pre><code>edge &lt;config file&gt;
edge -c &lt;community&gt; -l &lt;supernode host:port&gt; [further options]...</code></pre><h2>DESCRIPTION</h2>
<p>N2N is a peer-to-peer VPN system. Edge is the edge node daemon for n2n which creates a TAP interface to expose the n2n virtual LAN. On startup n2n creates the TAP interface and configures it then registers with the supernode so it can begin to find other nodes in the community.</p>
<p>The config file is similar to the command line, with one option per line. Lines starting with a &quot;#&quot; are ignored. An equal sign ('=') should be used between key and value. Example: -p=7777</p> <h2>OPTIONS FOR THE UNDERLYING NETWORK CONNECTION</h2>
<dl> 
<dt><b>-c </b>&lt;<i>community</i>&gt;, <b>--community</b>=&lt;<i>community</i>&gt;</dt> 
<dd>sets the n2n community name (see also N2N_COMMUNITY in ENVIRONMENT). All edges within the same community appear on the same LAN (layer 2 network segment). Community name is 16 bytes in length. A name smaller than this is padded with 0x00 bytes and a name longer than this is truncated to take the first 16 bytes.</dd> 
<dt><b>-l </b>&lt;<i>host:port</i>&gt;, <b>--supernode-list</b>=&lt;<i>host:port</i>&gt;</dt> 
<dd>sets the n2n supernode IP address and port to register to. Multiple supernodes can be specified.</dd> 
<dt><b>-p </b>[&lt;<i>local_ip_address</i>&gt;:]&lt;<i>local_port</i>&gt;</dt> 
<dd>binds edge to the given UDP port. Useful for keeping the same external socket across restarts of edge. This allows peer edges which know the edge socket to continue p2p operation without going back to the supernode. Also, home router's port forwarding feature can refer to that fixed port. Optionally, the edge can bind to the provided local ip address only. This is useful in case restriction to a certain LAN or WiFi interface is desired. By default, the edge binds to any interface.</dd> 
<dt><b>-T </b>&lt;<i>tos</i>&gt;</dt> 
<dd>TOS for packets, e.g. 0x48 for SSH like priority</dd> 
<dt><b>-D</b></dt> 
<dd>enable PMTU discovery, it can reduce fragmentation but causes connections to stall if not properly supported</dd> 
<dt><b>-e </b>&lt;<i>local_ip_address</i>&gt;</dt> 
<dd>advertises the provided local IP address as preferred, useful if multicast peer detection is not available, e.g. disabled on routers. <b>-e auto</b> tries auto-detection of local IP address.</dd> 
<dt><b>-S1</b> ... <b>-S2</b></dt> 
<dd>do not connect p2p, always use the supernode, -S1 = via UDP, -S2 = via TCP</dd> 
<dt><b>-i </b>&lt;<i>reg_interval</i>&gt;</dt> 
<dd>Supernode registration interval. It specifies the interval in seconds between consecutive REGISTER_SUPER packets and it's used to keep NAT hole open via the UDP NAT hole punching technique. This only works for asymmetric NATs and allows for P2P communication.</dd> 
<dt><b>-L </b>&lt;<i>reg_ttl</i>&gt;</dt> 
<dd>set the TTL for the hole punching packet. This is an advanced flag to make sure that the registration packet is dropped immediately when it goes out of local nat so that it will not trigger some firewall behavior on target peer. Actually, the registration packet is only expected to make local nat UDP hole and is not expected to reach the target peer, see https://tools.ietf.org/html/rfc5389. To achieve this, the flag should be set as nat level + 1. For example, if we have 2 layer nat in local, we should set -L 3. Usually we know exactly how much nat layers in local. If we are not sure how much nat layers in local, we can use traceroute on Linux to check. The following example shows a local single layer nat because on second jump it shows a public ip address. In this case it should set -L 2. <p>$ /usr/sbin/traceroute -w1 8.8.8.8 <br/> traceroute to 8.8.8.8 (8.8.8.8), 30 hops max, 60 byte packets <br/> 1 192.168.3.1 (192.168.3.1) 0.464 ms 0.587 ms 0.719 ms <br/> 2 112.65.17.217 (112.65.17.217) 5.269 ms 7.031 ms 8.666 ms</p> <p>But this method does not always work due to various local network device policy.</p> </dd> 
<dt><b>-k </b>&lt;<i>key</i>&gt;</dt> 
<dd>encryption key (ASCII) - also N2N_KEY=&lt;key&gt; -k &lt;keystring&gt; sets the encryption key from ASCII text (see also N2N_KEY in ENVIRONMENT). All edges communicating must use the same key and community name. If -k not specified then edge uses cleartext mode (no encryption).</dd> 
<dt><b>-A1</b></dt> 
<dd>disable payload encryption, do not use with key, defaults to AES then</dd> 
<dt><b>-A2</b> ... <b>-A5</b></dt> 
<dd>choose a cipher for payload encryption, requires a key, -A2 = Twofish, -A3 = AES (default if key provided), -A4 = ChaCha20, -A5 = Speck-CTR</dd> 
<dt><b>-H</b></dt> 
<dd>use header encryption, supernode needs fixed community</dd> 
<dt><b>-z1</b> ... <b>-z2</b></dt> 
<dd>compress outgoing data packets, -z1 = lzo1x, disabled by default</dd> 
<dt><b>--select-rtt</b></dt> 
<dd>select supernode by round trip time if several to choose from (federation), defaults to load-based selection strategy if not provided.</dd> 
<dt><b>--select-mac</b></dt> 
<dd>select supernode by MAC address if several to choose from (federation), lowest MAC address first.</dd> 
<dt><b>--no-port-forwarding</b></dt> 
<dd>disables the default behavior of trying to have the edge's port forwarded through a router eventually supporting it (only if compiled with miniupnp and/or natpmp library support).</dd>
</dl> <h2>TAP DEVICE AND OVERLAY NETWORK CONFIGURATION</h2>
<dl> 
<dt><b>-a </b>[<i>mode</i>]&lt;<i>ip</i>&gt;[<i>/n</i>]</dt> 
<dd>interface address and optional CIDR subnet, default '/24', mode = [static|dhcp]:, for DHCP use '-r -a dhcp:0.0.0.0', edge draws IP address from supernode if no '-a ...' given</dd> 
<dt><b>-m </b>&lt;<i>mac</i>&gt;</dt> 
<dd>start the TAP interface with the given MAC address. This is highly recommended as it means the same address will be used if edge stops and restarts. If this is not done, the ARP caches of all peers will be wrong and packets will not flow to this edge until the next ARP refresh. e.g. '-m 10:20:30:40:50:60', by default a random MAC address is used.</dd> 
<dt><b>-d </b>&lt;<i>device</i>&gt;, <b>--device</b>=&lt;<i>device</i>&gt;</dt> 
<dd>TAP device name</dd> 
<dt><b>-M </b>&lt;<i>mtu</i>&gt;</dt> 
<dd>specify n2n MTU of TAP interface, default 1290</dd> 
<dt><b>-r</b></dt> 
<dd>enable IP packet forwarding/routing through the n2n virtual LAN. Without this option, IP packets arriving over n2n are dropped if not for the -a &lt;addr&gt; (or DHCP assigned) IP address of the edge interface.</dd> 
<dt><b>-E</b></dt> 
<dd>accept packets destined for multicast ethernet MAC addresses. These addresses are used in multicast ethernet and IPv6 neighbour discovery. If this option is not present these multicast packets are discarded as most users do not need or understand them.</dd> 
<dt><b>-I </b>&lt;<i>description</i>&gt;</dt> 
<dd>annotate the edge's description used for easier identification in management port output or username</dd> 
<dt><b>-J </b>&lt;<i>password</i>&gt;</dt> 
<dd>password for user-password edge authentication (see also N2N_PASSWORD in ENVIRONMENT)</dd> 
<dt><b>-P </b>&lt;<i>public key</i>&gt;</dt> 
<dd>federation public key for user-password authentication</dd> 
<dt><b>-R </b>&lt;<i>rule_str</i>&gt;</dt> 
<dd>Add rule to drop or accept specific packet transmit over edge network interface. -R rule_str can be used multiple times to add multiple rules. Each -R rule_str add one rule. <p>rule_str format:&quot;src_ip/len:[b_port,e_port],dst_ip/len:[s_port,e_port],TCP+/-,UDP+/-,ICMP+/-&quot;.</p> <p>ip/len indicate a cidr block, len can be ignore, means single ip(not cidr block) will be use in filter rule.</p> <p>+,- after TCP,UDP,ICMP proto type indicate allow or drop packet of that proto. if any of above three proto missed, the rule will not take effect for that proto.</p> <p>Ports range [s_port,e_port] can be instead by single port number. If not specify, [0,65535] will be used. Ports range include start_port and end_port. If multiple rules matching packet's ips and ports, the rule with smaller cidr block(smaller address space) will be selected. That means rules with larger len value has higher priority.</p> <p>Packets that cannot match any rule will be accepted by default. Users can add rules to block traffics. This behavior can be change by add the rule : `0.0.0.0/0:[0,65535],0.0.0.0/0: [0,65535],TCP-,UDP-,ICMP-`. Then all traffic will be dropped, users need add rules to allow traffics.</p> <p>for example : `-R 0.0.0.0/0,0.0.0.0/0,TCP-,UDP-,ICMP- -R 192.168.100.0/24,192.168.100.0/24,ICMP+`,</p> </dd> 
<dt><b>-x </b>&lt;<i>metric</i>&gt;</dt> 
<dd>set TAP interface metric, defaults to 0 (auto), e.g. set to 1 for better multiplayer game detection. <br/> (Windows only)</dd>
</dl> <h2>LOCAL OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>do not fork and run as a daemon, rather run in foreground</dd> 
<dt><b>-t </b>&lt;<i>port</i>&gt;</dt> 
<dd>binds the edge management system to the given UDP port. Default 5644. Use this if you need to run multiple instance of edge; or something is bound to that port.</dd> 
<dt><b>--management-password </b>&lt;<i>password</i>&gt;</dt> 
<dd>sets the password for access to JSON API at the management port, defaults to 'n2n'. The password has to be provided when using 'scripts/n2n-ctl', 'scripts/n2n-httpd' or for any other relevant access to JSON API at the management port.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>make more verbose, repeat as required</dd> 
<dt><b>-n </b>&lt;<i>cidr:gateway</i>&gt;</dt> 
<dd>route an IPv4 network via the gateway, use 0.0.0.0/0 for the default gateway, can be set multiple times</dd> 
<dt><b>-u </b>&lt;<i>UID</i>&gt;, <b>--euid</b>=&lt;<i>UID</i>&gt;</dt> 
<dd>numeric user ID to use when privileges are dropped</dd> 
<dt><b>-g </b>&lt;<i>GID</i>&gt;, <b>--egid</b>=&lt;<i>GID</i>&gt;</dt> 
<dd>numeric group ID to use when privileges are dropped</dd> 
<dt>-h</dt> 
<dd>write usage then exit.</dd> 
<dt>--help</dt> 
<dd>shows detailed parameter description</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>N2N_KEY</b></dt> 
<dd>set the encryption key so it is not visible at the command line</dd> 
<dt><b>N2N_COMMUNITY</b></dt> 
<dd>set the community name so it is not visible at the command line</dd> 
<dt><b>N2N_PASSWORD</b></dt> 
<dd>set the password for user-password authentication so it is not visible at the command line</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>edge -d n2n0 -c mynetwork -k encryptme -u 99 -g 99 -m DE:AD:BE:EF:01:23 -a 192.168.254.7 -p 50001 -l 123.121.120.119:7654</b></dt> 
<dd> <p>Start edge with TAP device n2n0 on community &quot;mynetwork&quot; with community supernode at 123.121.120.119 UDP port 7654 and bind the locally used UDP port to 50001. Use &quot;encryptme&quot; as the single permanent shared encryption key. Assign MAC address DE:AD:BE:EF:01:23 to the n2n interface and drop to user=99 and group=99 after the TAP device is successfully configured.</p> </dd>
</dl>
<p>Add the -f option to stop edge running as a daemon.</p>
<p>Somewhere else setup another edge with similar parameters, eg.</p>
<p><b>edge -d n2n0 -c mynetwork -k encryptme -u 99 -g 99 -m DE:AD:BE:EF:01:21 -a 192.168.254.5 -p 50001 -l 123.121.120.119:7654</b></p>
<p>Now you can ping from 192.168.254.5 to 192.168.254.7.</p>
<p>The MAC address (-m &lt;MAC&gt;) and virtual IP address (-a &lt;addr&gt;) must be different on all edges in the same community.</p>
 <h2>CLEARTEXT MODE</h2>
<p>If <b>-k</b> is not specified then edge uses cleartext mode. In cleartext mode there is no transform of the packet data it is simply encrypted. This is useful for debugging n2n as packet contents can be seen clearly.</p>
<p>To prevent accidental exposure of data, edge only enters cleartext mode when no keying parameters are specified. In the case where keying parameters are specified but no valid keys can be determined, edge exits with an error at startup. If all keys become invalid while running, edge continues to encode using the last key that was valid.</p>
 <h2>MANAGEMENT INTERFACE</h2>
<p>Edge provides a very simple management system on UDP port 5644. Send a newline to receive a status output. Send 'stop' to cause edge to exit cleanly.</p>

<dl> 
<dt><b>echo | nc -w1 -u 127.0.0.1 5644</b></dt> 
<dd>Shows the current statistics of a running edge.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>edge is a daemon and any exit is an error.</p> <h2>AUTHORS</h2>
<dl> 
<dt>Richard Andrews</dt> 
<dd>andrews (at) ntop.org - n2n-1 maintainer and main author of n2n-2</dd> 
<dt>Luca Deri</dt> 
<dd>deri (at) ntop.org - original author of n2n</dd> 
<dt>Don Bindner</dt> 
<dd>(--) - significant contributions to n2n-1</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) supernode(8) tunctl(8) n2n(8) <br/> the documentation contained in the source code <br/> the extensive documentation found in n2n's <b>doc/</b> folder</p>

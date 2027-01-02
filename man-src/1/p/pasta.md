---
title: "pasta(1)"
name: "pasta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pasta/"
description: "passt – Unprivileged user-mode network connectivity for virtual machines pasta - Unprivileged user-mode network connectivity for network namespaces"
---

<p><b>passt</b> - Unprivileged user-mode network connectivity for virtual machines <br/> <b>pasta</b> - Unprivileged user-mode network connectivity for network namespaces</p>
 <h2>SYNOPSIS</h2>
<pre><code>passt [OPTION]...
pasta [OPTION]... [COMMAND [ARG]...]
pasta [OPTION]... PID
pasta [OPTION]... --netns [PATH|NAME]</code></pre><h2>DESCRIPTION</h2> <h3>passt</h3>
<p><b>passt</b> (<i>P</i>lug <i>A</i> <i>S</i>imple <i>S</i>ocket <i>T</i>ransport) provides full, quasi-native network connectivity to virtual machines in user-mode without requiring any capabilities or privileges.</p>
<p>The data plane implements a translation layer between a Layer-2 virtual network interface and native Layer-4 (TCP, UDP, ping) sockets on the host, giving the illusion that application processes residing on the guest are running on the local host, from a networking perspective.</p>
<p>Built-in ARP, DHCP, NDP, and DHCPv6 implementations are designed to provide the guest with a network configuration that tightly resembles the host native configuration. With the default options, guest and host share IP addresses, routes, and port bindings.</p>
<p>Port forwarding and translation allow networking services running in the guest to be reachable from both local and remote hosts.</p>
<p>Unlike <b>slirp4netns</b>(1), <b>passt</b> doesn't implement a full TCP stack: the TCP translation layer has no stateful data buffering and operates by reflecting one peer's observed parameters (congestion window size, acknowledged data, etc.) to the corresponding peer.</p>
<p>Currently, the only supported hypervisor is <b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1), connecting to <b>passt</b> by means of a UNIX domain socket. This is supported starting from qemu 7.2. For older qemu versions, see the <b>qrap</b>(1) wrapper.</p>
 <h3>pasta</h3>
<p><b>pasta</b> (<i>P</i>ack <i>A</i> <i>S</i>ubtle <i>T</i>ap <i>A</i>bstraction) provides equivalent functionality to network namespaces, as the one offered by <b>passt</b> for virtual machines.</p>
<p>If PID or --netns are given, <b>pasta</b> associates to an existing user and network namespace. Otherwise, <b>pasta</b> creates a new user and network namespace, and spawns the given command or a default shell within this context. A <i>tap</i> device within the network namespace is created to provide network connectivity.</p>
<p>For local TCP and UDP traffic only, <b>pasta</b> also implements a bypass path directly mapping Layer-4 sockets between <i>init</i> and target namespaces, for performance reasons.</p>
 <h2>OPTIONS</h2>
<p>Unless otherwise noted below, <b>if conflicting or multiple options are given,</b> <b>the last one takes effect.</b></p>

<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Be verbose, don't log to the system logger.  </dd> 
<dt><b>--trace</b></dt> 
<dd>Be extra verbose, show single packets. Implies <b>--debug</b>.  </dd> 
<dt><b>--stats</b> <b><i>DELAY</i></b></dt> 
<dd>Display events statistics with a minimum <i>DELAY</i> seconds between updates. If there is no event, statistics are not displayed.  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print informational messages.  </dd> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>Don't run in background. This implies that the process is not moved to a detached PID namespace after starting, because the PID itself cannot change. Default is to fork into background.  </dd> 
<dt><b>-e</b>, <b>--stderr</b> <b>(DEPRECATED)</b></dt> 
<dd>This option has no effect, and is maintained for compatibility purposes only. <p>Note that this configuration option is <b>deprecated</b> and will be removed in a future version.</p>  </dd> 
<dt><b>-l</b>, <b>--log-file</b> <b><i>PATH</i></b></dt> 
<dd>Log to file <i>PATH</i>, and not to the system logger. <p>Specifying this option multiple times does <i>not</i> lead to multiple log files: the last given option takes effect.</p>  </dd> 
<dt><b>--log-size</b> <b><i>SIZE</i></b></dt> 
<dd>Limit log file size to <i>SIZE</i> bytes. When the log file is full, make room for new entries by removing old ones at the beginning. This limit is mandatory. Default is 1048576 (1 MiB).  </dd> 
<dt><b>--runas</b> <b><i>UID</i>|<i>UID:GID</i>|<i>LOGIN</i>|<i>LOGIN:GROUP</i></b></dt> 
<dd>Attempt to change to given UID and corresponding group if UID is given, or to given UID and given GID if both are given. Alternatively, login name, or login name and group name can be passed. This requires privileges (either initial effective UID 0 or CAP_SETUID capability) to work. Default is to change to user <i>nobody</i> if started as root.  </dd> 
<dt><b>-c</b>, <b>--conf-path</b> <b><i>path</i></b><i> </i><b><i>(EXPERIMENTAL)</i></b></dt> 
<dd>Path for configuration and control socket used by <b>pesto</b>(1) to dynamically update passt or pasta's configuration.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.  </dd> 
<dt><b>--version</b></dt> 
<dd>Show version and exit.  </dd> 
<dt><b>-p</b>, <b>--pcap</b> <b><i>file</i></b></dt> 
<dd>Capture tap-facing (that is, guest-side or namespace-side) network packets to <i>file</i> in <b>pcap</b> format. <p>Specifying this option multiple times does <i>not</i> lead to multiple capture files: the last given option takes effect.</p>  </dd> 
<dt><b>-P</b>, <b>--pid</b> <b><i>file</i></b></dt> 
<dd>Write own PID to <i>file</i> once initialisation is done, before forking to background (if configured to do so).  </dd> 
<dt><b>-m</b>, <b>--mtu</b> <b><i>mtu</i></b></dt> 
<dd>Assign <i>mtu</i> via DHCP (option 26) and NDP (option type 5). A zero value disables assignment. By default, the advertised MTU is 65520 bytes, that is, the maximum 802.3 MTU minus the length of a 802.3 header, rounded to 32 bits (IPv4 words).  </dd> 
<dt><b>-a</b>, <b>--address</b> <b><i>addr</i>[/<i>prefix_len</i>]</b></dt> 
<dd>Assign IPv4 <i>addr</i> via DHCP (<b>yiaddr</b>), or <i>addr</i> via DHCPv6 (option 5) and an <i>addr</i>-based prefix via NDP Router Advertisement (option type 3) for an IPv6 <i>addr</i>. An optional /<i>prefix_len</i> (0-32 for IPv4, 0-128 for IPv6) can be appended in CIDR notation (e.g. 192.0.2.1/24). This is an alternative to using the <b>-n</b>, <b>--netmask</b> option. Mixing CIDR notation with <b>-n</b> results in an error. If a prefix length is assigned to an IPv6 address using this method, it will in the current code version be overridden by the default value of 64. This option can be specified zero (for defaults) to two times (once for IPv4, once for IPv6). By default, assigned IPv4 and IPv6 addresses are taken from the host interfaces with the first default route, if any, for the corresponding IP version. If no default routes are available and there is any interface with any route for a given IP version, the first of these interfaces will be chosen instead. If no such interface exists for a given IP version, the link-local address 169.254.2.1 is assigned for IPv4, and no additional address will be assigned for IPv6.  </dd> 
<dt><b>-n</b>, <b>--netmask</b> <b><i>mask</i></b></dt> 
<dd>Assign IPv4 netmask <i>mask</i>, expressed as dot-decimal or number of bits, via DHCP (option 1). Alternatively, the prefix length can be specified using CIDR notation with the <b>-a</b>, <b>--address</b> option (e.g. <b>-a</b> 192.0.2.1/24). Mixing <b>-n</b> with CIDR notation results in an error. If no address is indicated, the netmask associated with the adopted host address, if any, is used. If an address is indicated, but without a prefix length, the netmask is determined based on the corresponding network class. In all other cases, the netmask is determined by using the indicated prefix length.  </dd> 
<dt><b>-M</b>, <b>--mac-addr</b> <b><i>addr</i></b></dt> 
<dd>Use source MAC address <i>addr</i> when communicating to the guest or to the target namespace. Default is the locally administered MAC addresses 9a:55:9a:55:9a:55.  </dd> 
<dt><b>-g</b>, <b>--gateway</b> <b><i>addr</i></b></dt> 
<dd>Assign IPv4 <i>addr</i> as default gateway via DHCP (option 3), or IPv6 <i>addr</i> as source for NDP Router Advertisement and DHCPv6 messages. This option can be specified zero (for defaults) to two times (once for IPv4, once for IPv6). By default, IPv4 and IPv6 gateways are taken from the host interface with the first default route, if any, for the corresponding IP version. If the default route is a multipath one, the gateway is the first nexthop router returned by the kernel which has the highest weight in the set of paths. If no default routes are available and there is just one interface with any route, that interface will be chosen instead. If no such interface exists for a given IP version, the link-local address 169.254.2.2 is used for IPv4, and the link-local address fe80::1 is used for IPv6. <p>Note: these addresses are also used as source address for packets directed to the guest or to the target namespace having a loopback or local source address, to allow mapping of local traffic to guest and target namespace. See the <b>NOTES</b> below for more details about this mechanism.</p>  </dd> 
<dt><b>-i</b>, <b>--interface</b> <b><i>name</i></b></dt> 
<dd>Use host interface <i>name</i> to derive addresses and routes. Default is to use the interfaces specified by <b>--outbound-if4</b> and <b>--outbound-if6</b>, for IPv4 and IPv6 addresses and routes, respectively. <p>If no interfaces are given, the interface with the first default routes for each IP version is selected. If no default routes are available and there is just one interface with any route, that interface will be chosen instead. If no such interface exists, host interfaces will be ignored for the purposes of assigning addresses and routes, and link-local addresses will be used instead.</p>  </dd> 
<dt><b>-o</b>, <b>--outbound</b> <b><i>addr</i></b></dt> 
<dd>Use an IPv4 <i>addr</i> as source address for IPv4 outbound TCP connections, UDP flows, ICMP requests, or an IPv6 <i>addr</i> for IPv6 ones, by binding outbound sockets to it. This option can be specified zero (for defaults) to two times (once for IPv4, once for IPv6). By default, the source address is selected by the routing tables.  </dd> 
<dt><b>--outbound-if4</b> <b><i>name</i></b></dt> 
<dd>Bind IPv4 outbound sockets to host interface <i>name</i>, and, unless another interface is specified via <b>-i</b>, <b>--interface</b>, use this interface to derive IPv4 addresses and routes. <p>By default, the interface given by the default route is selected. If no default routes are available and there is just one interface with any route, that interface will be chosen instead. If no such interface exists, outbound sockets will not be bound to any specific interface.</p>  </dd> 
<dt><b>--outbound-if6</b> <b><i>name</i></b></dt> 
<dd>Bind IPv6 outbound sockets to host interface <i>name</i>, and, unless another interface is specified via <b>-i</b>, <b>--interface</b>, use this interface to derive IPv6 addresses and routes. <p>By default, the interface given by the default route is selected. If no default routes are available and there is just one interface with any route, that interface will be chosen instead. If no such interface exists, outbound sockets will not be bound to any specific interface.</p>  </dd> 
<dt><b>-D</b>, <b>--dns</b> <b><i>addr</i></b></dt> 
<dd>Instruct the guest (via DHCP, DHVPv6 or NDP) to use <i>addr</i> (IPv4 or IPv6) as a nameserver, as configured (see options <b>--no-dhcp-dns</b>, <b>--dhcp-dns</b>) instead of reading addresses from <i>/etc/resolv.conf</i>. This option can be specified multiple times. Specifying <b>-D none</b> disables usage of DNS addresses altogether. Unlike addresses from <i>/etc/resolv.conf</i>, <i>addr</i> is given to the guest without remapping. For example <b>--dns</b> <b>127.0.0.1</b> will instruct the guest to use itself as nameserver, not the host.  </dd> 
<dt><b>--dns-forward</b> <b><i>addr</i></b></dt> 
<dd>Map <i>addr</i> (IPv4 or IPv6) as seen from guest or namespace to the nameserver (with corresponding IP version) specified by the <b>--dns-host</b> option. Maps only UDP and TCP traffic to port 53 or port 853. Replies are translated back with a reverse mapping. This option can be specified zero to two times (once for IPv4, once for IPv6).  </dd> 
<dt><b>--dns-host</b> <b><i>addr</i></b></dt> 
<dd>Configure the host nameserver which guest or namespace queries to the <b>--dns-forward</b> address will be redirected to. This option can be specified zero to two times (once for IPv4, once for IPv6). By default, the first nameserver from the host's <i>/etc/resolv.conf</i>.  </dd> 
<dt><b>-S</b>, <b>--search</b> <b><i>list</i></b></dt> 
<dd>Use space-separated <i>list</i> for DHCP, DHCPv6, and NDP purposes, instead of reading entries from <i>/etc/resolv.conf</i>. See options <b>--no-dhcp-search</b> and <b>--dhcp-search</b>. <b>--search none</b> disables the DNS domain search list altogether (if you need to search a domain called &quot;none&quot; you can use <b>--search none.</b>).  </dd> 
<dt><b>--no-dhcp-dns</b></dt> 
<dd>In <i>passt</i> mode, do not assign IPv4 addresses via DHCP (option 23) or IPv6 addresses via NDP Router Advertisement (option type 25) and DHCPv6 (option 23) as DNS resolvers. By default, all the configured addresses are passed.  </dd> 
<dt><b>--dhcp-dns</b></dt> 
<dd>In <i>pasta</i> mode, assign IPv4 addresses via DHCP (option 23) or IPv6 addresses via NDP Router Advertisement (option type 25) and DHCPv6 (option 23) as DNS resolvers. By default, configured addresses, if any, are not passed.  </dd> 
<dt><b>--no-dhcp-search</b></dt> 
<dd>In <i>passt</i> mode, do not send the DNS domain search list addresses via DHCP (option 119), via NDP Router Advertisement (option type 31) and DHCPv6 (option 24). By default, the DNS domain search list resulting from configuration is passed.  </dd> 
<dt><b>--dhcp-search</b></dt> 
<dd>In <i>pasta</i> mode, send the DNS domain search list addresses via DHCP (option 119), via NDP Router Advertisement (option type 31) and DHCPv6 (option 24). By default, the DNS domain search list resulting from configuration is not passed.  </dd> 
<dt><b>--no-tcp</b></dt> 
<dd>Disable the TCP protocol handler. No TCP connections will be accepted host-side, and TCP packets coming from guest or target namespace will be silently dropped.  </dd> 
<dt><b>--no-udp</b></dt> 
<dd>Disable the UDP protocol handler. No UDP traffic coming from the host side will be forwarded, and UDP packets coming from guest or target namespace will be silently dropped.  </dd> 
<dt><b>--no-icmp</b></dt> 
<dd>Disable the ICMP/ICMPv6 protocol handler. ICMP and ICMPv6 requests coming from guest or target namespace will be silently dropped. Implies <b>--no-ndp</b>.  </dd> 
<dt><b>--no-dhcp</b></dt> 
<dd>Disable the DHCP server. DHCP client requests coming from guest or target namespace will be silently dropped. Implied if there is no gateway on the selected IPv4 default route.  </dd> 
<dt><b>--no-ndp</b></dt> 
<dd>Disable Neighbor Discovery. NDP messages coming from guest or target namespace will be ignored. No initial NDP message will be sent.  </dd> 
<dt><b>--no-dhcpv6</b></dt> 
<dd>Disable the DHCPv6 server. DHCPv6 client requests coming from guest or target namespace will be silently dropped.  </dd> 
<dt><b>--no-ra</b></dt> 
<dd>Disable Router Advertisements. Router Solicitations coming from guest or target namespace will be ignored.  </dd> 
<dt><b>--freebind</b></dt> 
<dd>Allow any binding address to be specified for <b>-t</b> and <b>-u</b> options. Usually binding addresses must be addresses currently configured on the host. With <b>--freebind</b>, the <b>IP_FREEBIND</b> or <b>IPV6_FREEBIND</b> socket option is enabled allowing any address to be used. This is typically used to bind addresses which might be configured on the host in future, at which point the forwarding will immediately start operating.  </dd> 
<dt><b>--map-host-loopback</b> <b><i>addr</i></b></dt> 
<dd>Translate <i>addr</i> to refer to the host. Packets from the guest to <i>addr</i> will be redirected to the host. On the host such packets will appear to have both source and destination of 127.0.0.1 or ::1. <p>If <i>addr</i> is 'none', no address is mapped (this implies <b>--no-map-gw</b>). Only one IPv4 and one IPv6 address can be translated, if the option is specified multiple times, the last one takes effect.</p> <p>Default is to translate the guest's default gateway address, unless <b>--no-map-gw</b> is given, in which case no address is mapped.</p>  </dd> 
<dt><b>--no-map-gw</b></dt> 
<dd>Don't remap TCP connections and untracked UDP traffic, with the gateway address as destination, to the host. Implied if there is no gateway on the selected default route, or if there is no default route, for any of the enabled address families.  </dd> 
<dt><b>--chroot-fallback</b></dt> 
<dd>Enable fallback to chroot() in case pivot_root(), used to switch to an empty filesystem for stricter isolation, returns an error. Useful for integrations which use tmpfs or initramfs as root filesystem, where pivot_root() can't be used, as it results in an invalid argument error (EINVAL). <p>By default, the fallback is disabled. If pivot_root() fails, then the entire sandboxing process fails.</p>  </dd> 
<dt><b>--map-guest-addr</b> <b><i>addr</i></b></dt> 
<dd>Translate <i>addr</i> in the guest to be equal to the guest's assigned address on the host. That is, packets from the guest to <i>addr</i> will be redirected to the address assigned to the guest with <b>-a</b>, or by default the host's global address. This allows the guest to access services available on the host's global address, even though its own address shadows that of the host. <p>If <i>addr</i> is 'none', no address is mapped. Only one IPv4 and one IPv6 address can be translated, and if the option is specified multiple times, the last one for each address type takes effect.</p> <p>By default, mapping happens as described for the --map-host-loopback option.</p>  </dd> 
<dt><b>-4</b>, <b>--ipv4-only</b></dt> 
<dd>Enable IPv4-only operation. IPv6 traffic will be ignored. By default, IPv6 operation is enabled as long as at least an IPv6 route and an interface address are configured on a given host interface.  </dd> 
<dt><b>-6</b>, <b>--ipv6-only</b></dt> 
<dd>Enable IPv6-only operation. IPv4 traffic will be ignored. By default, IPv4 operation is enabled as long as at least an IPv4 route and an interface address are configured on a given host interface.  </dd> 
<dt><b>-H</b>, <b>--hostname</b> <b><i>name</i></b></dt> 
<dd>Hostname to configure the client with. Send <i>name</i> as DHCP option 12 (hostname).  </dd> 
<dt><b>--fqdn</b> <b><i>name</i></b></dt> 
<dd>FQDN to configure the client with. Send <i>name</i> as Client FQDN: DHCP option 81 and DHCPv6 option 39.  </dd> 
<dt><b>-t</b>, <b>--tcp-ports</b> <b><i>spec</i></b></dt> 
<dd>Configure TCP port forwarding to guest or namespace. <i>spec</i> can be either:</dd>
</dl> 
<dl> 
<dt><b>none</b></dt> 
<dd>Don't forward any ports <p>or</p> </dd> 
<dt>[<i>address</i>[<b>%</b><i>interface</i>]<b>/</b>]<i>ports</i> ...</dt> 
<dd> <p>Ports to forward. Optionally, a specific listening address and interface name (since Linux 5.7) can be specified.</p> </dd>
</dl> <p><i>ports</i> is a comma-separated list of entries which may be any of:</p>
<dl> 
<dt><i>first</i>[<b>-</b><i>last</i>][<b>:</b>[<i>toaddr</i><b>/</b>]<i>tofirst</i>[<b>-</b><i>tolast</i>]]</dt> 
 
<dt><i>first</i>[<b>-</b><i>last</i>][<b>:</b><i>toaddr</i>]</dt> 
<dd>Include range. Forward port numbers between <i>first</i> and <i>last</i> (inclusive) to ports between <i>tofirst</i> and <i>tolast</i> to address <i>toaddr</i>. If <i>toaddr</i> is omitted, automatically determine the guest or namespace address. If <i>tofirst</i> and <i>tolast</i> are omitted, assume the same as <i>first</i> and <i>last</i>. If <i>last</i> is omitted, assume the same as <i>first</i>.  </dd> 
<dt><b>~</b><i>first</i>[<b>-</b><i>last</i>]</dt> 
<dd>Exclude range. Don't forward port numbers between <i>first</i> and <i>last</i>. This takes precedences over include ranges.  </dd> 
<dt><b>all[<b>:</b><i>toaddr</i>]</b></dt> 
<dd>Forward all unbound, non-ephemeral ports, not covered by exclude ranges above, as permitted by current capabilities, to the corresponding ports on address <i>toaddr</i>. If <i>toaddr</i> is omitted, automatically determine the guest or namespace address. For low (&lt; 1024) ports, see <b>NOTES</b>. No failures are reported for unavailable ports, unless no ports could be forwarded at all.  </dd> 
<dt><b>auto</b></dt> 
<dd><b>pasta</b> only. Only forward ports in the specified set if the target ports are bound in the namespace. The list of ports is periodically derived (every second) from listening sockets reported by <i>/proc/net/tcp</i> and <i>/proc/net/tcp6</i>, see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5).</dd>
</dl>
<p>Specifying excluded ranges only implies that all other non-ephemeral ports are forwarded. Specifying no ranges is equivalent to '<b>all</b>'. In this case, no failures are reported for unavailable ports, unless no ports could be forwarded at all.</p>
<p>Examples:</p> <dl> 
<dt>-t all</dt> 
<dd>Forward all unbound, non-ephemeral ports as permitted by current capabilities to the corresponding port on the guest or namespace</dd> 
<dt>-t ::1/all</dt> 
<dd>For the local address ::1, forward all unbound, non-ephemeral ports as permitted by current capabilities</dd> 
<dt>-t 22</dt> 
<dd>Forward local port 22 to port 22 on the guest or namespace</dd> 
<dt>-t 22:23</dt> 
<dd>Forward local port 22 to port 23 on the guest or namespace</dd> 
<dt>-t 22,25</dt> 
<dd>Forward local ports 22 and 25 to ports 22 and 25 on the guest or namespace</dd> 
<dt>-t 22-80</dt> 
<dd>Forward local ports between 22 and 80 to corresponding ports on the guest or namespace</dd> 
<dt>-t 22-80:32-90</dt> 
<dd>Forward local ports between 22 and 80 to ports between 32 and 90 on the guest or namespace</dd> 
<dt>-t 192.0.2.1/22</dt> 
<dd>Forward local port 22, bound to 192.0.2.1, to port 22 on the guest or namespace</dd> 
<dt>-t 192.0.2.1%eth0/22</dt> 
<dd>Forward local port 22, bound to 192.0.2.1 and interface eth0, to port 22</dd> 
<dt>-t %eth0/22</dt> 
<dd>Forward local port 22, bound to any address on interface eth0, to port 22</dd> 
<dt>-t 0.0.0.0/5000:192.0.2.5/6000</dt> 
<dd>Forward local port 5000, bound to any IPv4 address, to port 6000 on address 192.0.2.5.</dd> 
<dt>-t 127.0.0.6/all:192.0.2.6</dt> 
<dd>For the local address 127.0.0.6, forward all unbound, non-ephemeral ports as permitted by current capabilities to the corresponding port on 192.0.2.6.</dd> 
<dt>-t 2000-5000,~3000-3010</dt> 
<dd>Forward local ports between 2000 and 5000, except for those between 3000 and 3010</dd> 
<dt>-t 192.0.2.1/20-30,~25</dt> 
<dd>For the local address 192.0.2.1, forward ports between 20 and 24 and between 26 and 30</dd> 
<dt>-t ~20000-20010</dt> 
<dd>Forward all ports to the guest, except for the range from 20000 to 20010</dd> 
<dt>-t auto</dt> 
<dd>Automatically forward any ports which are bound in the namespace</dd> 
<dt>-t ::1/auto</dt> 
<dd>Automatically forward any ports which are bound in the namespace, listening only on local address ::1</dd> 
<dt>-t 8000-8010,auto</dt> 
<dd>Forward ports in the range 8000-8010 if and only if they are bound in the namespace</dd>
</dl> <p>Default is <b>none</b> for <b>passt</b> and <b>auto</b> for <b>pasta</b>.</p>

<dl> 
<dt><b>-u</b>, <b>--udp-ports</b> <b><i>spec</i></b></dt> 
<dd>Configure UDP port forwarding to guest. <i>spec</i> is as described for TCP above. <p>Note: unless overridden, UDP ports with numbers corresponding to forwarded TCP port numbers are forwarded too, without, however, any port translation. IPv6 bound ports are also forwarded for IPv4.</p> <p>Default is <b>none</b> for <b>passt</b> and <b>auto</b> for <b>pasta</b>.</p>  </dd>
</dl> <h3><b>passt</b>-only options</h3>
<dl> 
<dt><b>-s</b>, <b>--socket-path</b>, <b>--socket</b> <b><i>path</i></b></dt> 
<dd>Path for UNIX domain socket used by <b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1) to connect to <b>passt</b>. Default is to probe a free socket, not accepting connections, starting from <i>/tmp/passt_1.socket</i> to <i>/tmp/passt_64.socket</i>.  </dd> 
<dt><b>--vhost-user</b></dt> 
<dd>Enable vhost-user. The vhost-user command socket is provided by <b>--socket</b>.  </dd> 
<dt><b>--print-capabilities</b></dt> 
<dd>Print back-end capabilities in JSON format, only meaningful for vhost-user mode.  </dd> 
<dt><b>--repair-path</b> <b><i>path</i></b></dt> 
<dd>Path for UNIX domain socket used by the <b>passt-repair</b>(1) helper to connect to <b>passt</b> in order to set or clear the TCP_REPAIR option on sockets, during migration. <b>--repair-path none</b> disables this interface (if you need to specify a socket path called &quot;none&quot; you can prefix the path by <i>./</i>). <p>Default, for --vhost-user mode only, is to append <i>.repair</i> to the path chosen for the hypervisor UNIX domain socket. No socket is created if not in --vhost-user mode.</p>  </dd> 
<dt><b>--migrate-exit</b> <b>(DEPRECATED)</b></dt> 
<dd>Exit after a completed migration as source. By default, <b>passt</b> keeps running and the migrated guest can continue using its connection, or a new guest can connect. <p>Note that this configuration option is <b>deprecated</b> and will be removed in a future version. It is not expected to be of any use, and it simply reflects a legacy behaviour. If you have any use for this, refer to <b>REPORTING BUGS</b> below.</p>  </dd> 
<dt><b>--migrate-no-linger</b> <b>(DEPRECATED)</b></dt> 
<dd>Close TCP sockets on the source instance once migration completes. <p>By default, sockets are kept open, and events on data sockets are ignored, so that any further message reaching sockets after the source migrated is silently ignored, to avoid connection resets in case data is received after migration.</p> <p>Note that this configuration option is <b>deprecated</b> and will be removed in a future version. It is not expected to be of any use, and it simply reflects a legacy behaviour. If you have any use for this, refer to <b>REPORTING BUGS</b> below.</p>  </dd> 
<dt><b>-F</b>, <b>--fd</b> <b><i>FD</i></b></dt> 
<dd>Pass a pre-opened, connected socket to <b>passt</b>. Usually the socket is opened in the parent process and <b>passt</b> inherits it when run as a child. This allows the parent process to open sockets using another address family or requiring special privileges. <p>This option implies the behaviour described for --one-off, once this socket is closed.</p>  </dd> 
<dt><b>-1</b>, <b>--one-off</b></dt> 
<dd>Quit after handling a single client connection, that is, once the client closes the socket, or once we get a socket error. <p><b>Note</b>: this option has no effect after <b>passt</b> completes a migration as source, because, in that case, exiting would close sockets for active connections, which would in turn cause connection resets if any further data is received. See also the description of <i>--migrate-no-linger</i>.</p>  </dd>
</dl> <h3><b>pasta</b>-only options</h3>
<dl> 
<dt><b>-I</b>, <b>--ns-ifname</b> <b><i>name</i></b></dt> 
<dd>Name of tap interface to be created in target namespace. By default, the same interface name as the external, routable interface is used. If no such interface exists, the name <i>tap0</i> will be used instead.  </dd> 
<dt><b>-T</b>, <b>--tcp-ns</b> <b><i>spec</i></b></dt> 
<dd>Configure TCP port forwarding from target namespace to init namespace. <i>spec</i> is as described above for TCP. <p>Default is <b>auto</b>.</p>  </dd> 
<dt><b>-U</b>, <b>--udp-ns</b> <b><i>spec</i></b></dt> 
<dd>Configure UDP port forwarding from target namespace to init namespace. <i>spec</i> is as described above for UDP. <p>Default is <b>auto</b>.</p>  </dd> 
<dt><b>--host-lo-to-ns-lo</b></dt> 
<dd>If specified, connections to a host loopback address forwarded with <b>-t</b> or <b>-u</b> will be delivered to the same loopback address in the namespace. Without this option such connections are forwarded to the namespace's public address. This option is incompatible with <b>--no-splice</b>.  </dd> 
<dt><b>--userns</b> <b><i>spec</i></b></dt> 
<dd>Target user namespace to join, as a path. If PID is given, without this option, the user namespace will be the one of the corresponding process.  </dd> 
<dt><b>--netns</b> <b><i>spec</i></b></dt> 
<dd>Target network namespace to join, as a path or a name. A name is treated as with <b><a href="/docs/linux/man/8-ip-netns/">ip-netns</a>(8)</b> as equivalent to a path in <i>/run/netns</i>. <p>This option can't be specified with a PID.</p>  </dd> 
<dt><b>--netns-only</b></dt> 
<dd>Join only a target network namespace, not a user namespace, and don't create one for sandboxing purposes either. This is implied if PATH or NAME are given without --userns.  </dd> 
<dt><b>--no-netns-quit</b></dt> 
<dd>Do not exit once the target namespace reference is removed. <p>Without this option, <b>pasta</b> will terminate if the target network namespace is bound to the filesystem, and the given path is deleted, or if the target network namespace is represented by a procfs entry, and that entry is deleted, representing the fact that a process with the given PID terminated.</p>  </dd> 
<dt><b>--config-net</b></dt> 
<dd>Configure networking in the namespace: set up addresses and routes as configured or sourced from the host, and bring up the tap interface.  </dd> 
<dt><b>--no-copy-routes</b> <b>(DEPRECATED)</b></dt> 
<dd>With --config-net, do not copy all the routes associated to the interface we derive addresses and routes from: set up only the default gateway. Implied by -g, --gateway, for the corresponding IP version only. <p>Default is to copy all the routing entries from the interface in the outer namespace to the target namespace, translating the output interface attribute to the outbound interface in the namespace.</p> <p>Note that this configuration option is <b>deprecated</b> and will be removed in a future version. It is not expected to be of any use, and it simply reflects a legacy behaviour. If you have any use for this, refer to <b>REPORTING BUGS</b> below.</p>  </dd> 
<dt><b>--no-copy-addrs</b> <b>(DEPRECATED)</b></dt> 
<dd>With --config-net, do not copy all the addresses associated to the interface we derive addresses and routes from: set up a single one. Implied by -a, --address, for the corresponding IP version only. <p>Default is to copy all the addresses, except for link-local ones, from the interface from the outer namespace to the target namespace.</p> <p>Note that this configuration option is <b>deprecated</b> and will be removed in a future version. It is not expected to be of any use, and it simply reflects a legacy behaviour. If you have any use for this, refer to <b>REPORTING BUGS</b> below.</p>  </dd> 
<dt><b>--ns-mac-addr</b> <b><i>addr</i></b></dt> 
<dd>Configure MAC address <i>addr</i> on the tap interface in the namespace. <p>Default is to let the tap driver build a pseudorandom hardware address.</p>  </dd> 
<dt><b>--no-splice</b></dt> 
<dd>Disable the bypass path for inbound, local traffic. See the section <b>Handling</b> <b>of local traffic in pasta</b> in the <b>NOTES</b> for more details.  </dd> 
<dt><b>--splice-only</b></dt> 
<dd>Do not create a tap device in the namespace. In this mode, <i>pasta</i> only forwards loopback traffic between namespaces.  </dd>
</dl> <h2>EXAMPLES</h2> <h3><b>pasta</b></h3>
<p><b>Create and use a new, connected, user and network namespace</b></p> <pre>$ iperf3 -s -D
$ pasta --config-net
# ip address show
1: lo: &lt;LOOPBACK,UP,LOWER_UP&gt; mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo 
       valid_lft forever preferred_lft forever
2: enp9s0: &lt;BROADCAST,MULTICAST,UP,LOWER_UP&gt; mtu 65520 qdisc fq_codel state UNKNOWN group default qlen 1000
    link/ether be:16:49:5a:65:dc brd ff:ff:ff:ff:ff:ff
    inet 88.198.0.164/27 brd 88.198.0.191 scope global noprefixroute enp9s0
       valid_lft forever preferred_lft forever
    inet6 2a01:4f8:222:904::2/64 scope global nodad 
       valid_lft forever preferred_lft forever
    inet6 fe80::bc16:49ff:fe5a:65dc/64 scope link nodad proto kernel_ll 
       valid_lft forever preferred_lft forever
# ip route show
default via 88.198.0.161 dev enp9s0 proto dhcp metric 1002 
88.198.0.160/27 dev enp9s0 proto dhcp scope link metric 1002 
# ip -6 route show
2a01:4f8:222:904::/64 dev enp9s0 proto kernel metric 256 pref medium
fe80::/64 dev enp9s0 proto kernel metric 256 pref medium
default via fe80::1 dev enp9s0 metric 1024 onlink pref medium
# iperf3 -c 127.0.0.1 -t1
Connecting to host 127.0.0.1, port 5201
[  5] local 127.0.0.1 port 59112 connected to 127.0.0.1 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]   0.00-1.00   sec  3.89 GBytes  33.4 Gbits/sec    0   2.62 MBytes       
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-1.00   sec  3.89 GBytes  33.4 Gbits/sec    0             sender
[  5]   0.00-1.00   sec  3.89 GBytes  33.4 Gbits/sec                  receiver
iperf Done.
# iperf3 -c ::1 -t1
Connecting to host ::1, port 5201
[  5] local ::1 port 49138 connected to ::1 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]   0.00-1.00   sec  4.32 GBytes  37.0 Gbits/sec    0   1.06 MBytes       
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-1.00   sec  4.32 GBytes  37.0 Gbits/sec    0             sender
[  5]   0.00-1.00   sec  4.32 GBytes  37.0 Gbits/sec                  receiver
iperf Done.
# ping -nc1 -4 spaghetti.pizza
PING spaghetti.pizza (5.161.47.86) 56(84) bytes of data.
64 bytes from 5.161.47.86: icmp_seq=1 ttl=255 time=99.4 ms
--- spaghetti.pizza ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 99.433/99.433/99.433/0.000 ms
# ping -nc1 -6 spaghetti.pizza
PING spaghetti.pizza (2a01:4f8:1c1e:d6f1::1) 56 data bytes
64 bytes from 2a01:4f8:1c1e:d6f1::1: icmp_seq=1 ttl=255 time=3.11 ms
--- spaghetti.pizza ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 3.110/3.110/3.110/0.000 ms</pre> <p><b>Connect an existing user and network namespace</b></p> <pre>$ unshare -rUn
# echo $$
1295969</pre>
<p><b>[From another terminal]</b></p>
<pre>$ pasta --config-net 1295969
Template interface: enp9s0 (IPv4), enp9s0 (IPv6)
Namespace interface: enp9s0
MAC:
    host: 9a:55:9a:55:9a:55
    NAT to host 127.0.0.1: 88.198.0.161
DHCP:
    assign: 88.198.0.164
    mask: 255.255.255.224
    router: 88.198.0.161
DNS:
    185.12.64.1
    185.12.64.2
    NAT to host ::1: fe80::1
NDP/DHCPv6:
    assign: 2a01:4f8:222:904::2
    router: fe80::1
    our link-local: fe80::1
Inbound forwarding rules (HOST):
    TCP [*]:1-32767  =&gt;  1-32767  (best effort) (auto-scan)
    TCP [*]:61000-65535  =&gt;  61000-65535  (best effort) (auto-scan)
    UDP [*]:1-32767  =&gt;  1-32767  (best effort) (auto-scan)
    UDP [*]:61000-65535  =&gt;  61000-65535  (best effort) (auto-scan)
Outbound forwarding rules (SPLICE):
    TCP [*]%lo:1-32767  =&gt;  1-32767  (best effort) (auto-scan)
    TCP [*]%lo:61000-65535  =&gt;  61000-65535  (best effort) (auto-scan)
    UDP [*]%lo:1-32767  =&gt;  1-32767  (best effort) (auto-scan)
    UDP [*]%lo:61000-65535  =&gt;  61000-65535  (best effort) (auto-scan)</pre>
<p><b>[Back to the original terminal]</b></p>
<pre># ip address show
1: lo: &lt;LOOPBACK,UP,LOWER_UP&gt; mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo 
       valid_lft forever preferred_lft forever
2: enp9s0: &lt;BROADCAST,MULTICAST,UP,LOWER_UP&gt; mtu 65520 qdisc fq_codel state UNKNOWN group default qlen 1000
    link/ether 9a:44:5e:54:d3:2c brd ff:ff:ff:ff:ff:ff
    inet 88.198.0.164/27 brd 88.198.0.191 scope global noprefixroute enp9s0
       valid_lft forever preferred_lft forever
    inet6 2a01:4f8:222:904::2/64 scope global nodad 
       valid_lft forever preferred_lft forever
    inet6 fe80::9844:5eff:fe54:d32c/64 scope link nodad proto kernel_ll 
       valid_lft forever preferred_lft forever</pre>  <h3><b>passt</b></h3>
<p><b>Start and connect a guest with basic port forwarding</b></p> <pre>$ passt -f -t 2222:22
UNIX domain socket bound at /tmp/passt_1.socket
No IPv6 nameserver available for NDP/DHCPv6
Template interface: enp9s0 (IPv4), enp9s0 (IPv6)
MAC:
    host: 9a:55:9a:55:9a:55
    NAT to host 127.0.0.1: 88.198.0.161
DHCP:
    assign: 88.198.0.164
    mask: 255.255.255.224
    router: 88.198.0.161
DNS:
    185.12.64.1
    185.12.64.2
    NAT to host ::1: fe80::1
NDP/DHCPv6:
    assign: 2a01:4f8:222:904::2
    router: fe80::1
    our link-local: fe80::1
Inbound forwarding rules (HOST):
    TCP [*]:2222  =&gt;  22 
You can now start qemu (&gt;= 7.2, with commit 13c6be96618c):
    kvm ... -device virtio-net-pci,netdev=s -netdev stream,id=s,server=off,addr.type=unix,addr.path=/tmp/passt_1.socket</pre>
<p><b>[From another terminal]</b></p>
<pre>$ qemu-system-x86_64 -m 128 test.qcow2 -display none -nodefaults -nographic -device virtio-net-pci,netdev=s -netdev stream,id=s,server=off,addr.type=unix,addr.path=/tmp/passt_1.socket</pre>
<p><b>[Back to the original terminal]</b></p>
<pre>accepted connection from PID 1301736
New guest MAC address observed: 52:54:00:12:34:56
DHCP: offer to discover
    from 52:54:00:12:34:56
DHCP: ack to request
    from 52:54:00:12:34:56
NDP: received RS, sending RA</pre>
<p><b>[From yet another terminal]</b></p>
<pre>$ ssh -p 2222 root@localhost
root@localhost's password: </pre><p><b>[...]</b></p><pre># ip address show
1: lo: &lt;LOOPBACK,UP,LOWER_UP&gt; mtu 65536 qdisc noqueue state UNKNOWN qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host 
       valid_lft forever preferred_lft forever
2: eth0: &lt;BROADCAST,MULTICAST,UP,LOWER_UP&gt; mtu 1500 qdisc pfifo_fast state UP qlen 1000
    link/ether 52:54:00:12:34:56 brd ff:ff:ff:ff:ff:ff
    inet 88.198.0.164/27 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 2a01:4f8:222:904:5054:ff:fe12:3456/64 scope global dynamic flags 100 
       valid_lft forever preferred_lft forever
    inet6 fe80::5054:ff:fe12:3456/64 scope link 
       valid_lft forever preferred_lft forever</pre>  <h2>NOTES</h2> <h3>Handling of traffic with loopback destination and source addresses</h3>
<p>Both <b>passt</b> and <b>pasta</b> can bind on ports with a loopback address (127.0.0.0/8 or ::1), depending on the configuration. Loopback destination or source addresses need to be changed before packets are delivered to the guest or target namespace: most operating systems would drop packets received with loopback addresses on non-loopback interfaces, and it would also be impossible for guest or target namespace to route answers back.</p>
<p>For convenience, the source address on these packets is translated to the address specified by the <b>--map-host-loopback</b> option (with some exceptions in pasta mode, see next section below). If not specified this defaults, somewhat arbitrarily, to the address of default IPv4 or IPv6 gateway (if any) -- this is known to be an existing, valid address on the same subnet. If <b>--no-map-gw</b> or <b>--map-host-loopback none</b> are specified this translation is disabled and packets with loopback addresses are simply dropped.</p>
<p>Loopback destination addresses are translated to the observed external address of the guest or target namespace. For IPv6, the observed link-local address is used if the translated source address is link-local, otherwise the observed global address is used. For both IPv4 and IPv6, if no addresses have been seen yet, the configured addresses will be used instead.</p>
<p>For example, if <b>passt</b> or <b>pasta</b> receive a connection from 127.0.0.1, with destination 127.0.0.10, and the default IPv4 gateway is 192.0.2.1, while the last observed source address from guest or namespace is 192.0.2.2, this will be translated to a connection from 192.0.2.1 to 192.0.2.2.</p>
<p>Similarly, for traffic coming from guest or namespace, packets with destination address corresponding to the <b>--map-host-loopback</b> address will have their destination address translated to a loopback address.</p>
<p>As an exception, traffic identified as DNS, originally directed to the <b>--map-host-loopback</b> address, if this address matches a resolver address on the host, is <b>not</b> translated to loopback, but rather handled in the same way as if specified as --dns-forward address, if no such option was given. In the common case where the host gateway also acts a resolver, this avoids that the host mapping shadows the gateway/resolver itself.</p>
 <h3>Handling of local traffic in pasta</h3>
<p>Depending on the configuration, <b>pasta</b> can bind to local ports in the init namespace, in the target namespace, or both, and forward connections and packets to corresponding ports in the other namespace.</p>
<p>To avoid unnecessary overhead, these connections and packets are not forwarded through the tap device connecting the namespaces: <b>pasta</b> creates a socket in the destination namespace, with matching Layer-4 protocol, and uses it to forward local data. For TCP, data is forwarded between the originating socket and the new socket using the <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) system call, and for UDP, a pair of <b><a href="/docs/linux/man/2-recvmmsg/">recvmmsg</a></b>(2) and <b><a href="/docs/linux/man/2-sendmmsg/">sendmmsg</a></b>(2) system calls deals with packet transfers.</p>
<p>Because it's not possible to bind sockets to foreign addresses, this bypass only applies to local connections and traffic. It also means that the address translation differs slightly from passt mode. Connections from loopback to loopback on the host will appear to come from the target namespace's public address within the guest, unless <b>--host-lo-to-ns-lo</b> is specified, in which case they will appear to come from loopback in the namespace as well. The latter behaviour used to be the default, but is usually undesirable, since it can unintentionally expose namespace local services to the host.</p>
 <h3>Binding to low numbered ports (well-known or system ports, up to 1023)</h3>
<p>If the port forwarding configuration requires binding to ports with numbers lower than 1024, <b>passt</b> and <b>pasta</b> will try to bind to them, but will fail, unless, either:</p>

<ul> <li>the <i>sys.net.ipv4.ip_unprivileged_port_start</i> sysctl is set to the number of the lowest port <b>passt</b> and <b>pasta</b> need. For example, as root:  <pre>	sysctl -w net.ipv4.ip_unprivileged_port_start=443</pre> <p><b>Note</b>: this is the recommended way of enabling <b>passt</b> and <b>pasta</b> to bind to ports with numbers below 1024.</p>  </li> <li>or the <i>CAP_NET_BIND_SERVICE</i> Linux capability is granted, see <b><a href="/docs/linux/man/5-services/">services</a></b>(5) and <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7). <p>This is, in general, <b>not the recommended way</b>, because <b>passt</b> and <b>pasta</b> might be used as vector to effectively use this capability from another process.</p> <p>However, if your environment is sufficiently controlled by an LSM (Linux Security Module) such as <i>AppArmor</i>, <i>SELinux</i>, <i>Smack</i> or <i>TOMOYO</i>, and no other processes can interact in such a way in virtue of this, granting this capability to <b>passt</b> and <b>pasta</b> only can effectively prevent other processes from utilising it.</p> <p>Note that this will not work for automatic detection and forwarding of ports with <b>pasta</b>, because <b>pasta</b> will relinquish this capability at runtime.</p> <p>To grant this capability, you can issue, as root:</p>  <pre>	for p in $(which passt passt.avx2); do
		setcap 'cap_net_bind_service=+ep' &quot;${p}&quot;
	done</pre>  </li>
</ul>
 <h3>ICMP/ICMPv6 Echo sockets</h3>
<p>ICMP and ICMPv6 Echo requests coming from guest or target namespace are handled using so-called &quot;ping&quot; sockets, introduced in Linux 2.6.30. To preserve the original identifier (see RFC 792, page 14, for ICMP, and RFC 4443, section 4.1, for ICMPv6), <b>passt</b> and <b>pasta</b> try to bind these sockets using the observed source identifier as &quot;port&quot; -- that corresponds to Echo identifiers for &quot;ping&quot; sockets.</p>
<p>As <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) failures were seen with particularly restrictive SELinux policies, a fall-back mechanism maps different identifiers to different sockets, and identifiers in replies will be mapped back to the original identifier of the request. However, if <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) fails and the fall-back mechanism is used, echo requests will be forwarded with different, albeit unique, identifiers.</p>
<p>For ICMP and ICMPv6 Echo requests to work, the <i>ping_group_range</i> parameter needs to include the PID of <b>passt</b> or <b>pasta</b>, see <b><a href="/docs/linux/man/7-icmp/">icmp</a></b>(7).</p>
 <h3>pasta and loopback interface</h3>
<p>As <b>pasta</b> connects to an existing namespace, or once it creates a new namespace, it will also ensure that the loopback interface, <i>lo</i>, is brought up. This is needed to bind ports using the loopback address in the namespace.</p>
 <h3>TCP sending window and <i>TCP_INFO</i><b></b> <b>before</b> <b>Linux</b> <b>5.3</b></h3>
<p>To synchronise the TCP sending window from host Layer-4 sockets to the TCP parameters announced in TCP segments sent over the Layer-2 interface, <b>passt</b> and <b>pasta</b> routinely query the size of the sending window seen by the kernel on the corresponding socket using the <i>TCP_INFO</i> socket option, see <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7). Before Linux 5.3, i.e. before Linux kernel commit 8f7baad7f035 (&quot;tcp: Add snd_wnd to TCP_INFO&quot;), the sending window (<i>snd_wnd</i> field) is not available.</p>
<p>If the sending window cannot be queried, it will always be announced as the current sending buffer size to guest or target namespace. This might affect throughput of TCP connections.</p>
 <h3>Local mode for disconnected setups</h3>
<p>If <b>passt</b> and <b>pasta</b> fail to find a host interface with a configured address for a given IP version, other than loopback addresses, they will, obviously, not attempt to source addresses or routes from the host, for that IP version.</p>
<p>In this case, unless configured otherwise, they will assign the IPv4 link-local address 169.254.2.1 to the guest or target namespace, and no IPv6 address. The notion of the guest or target namespace IPv6 address is derived from the first link-local address observed.</p>
<p>Default gateways will be assigned as the link-local address 169.254.2.2 for IPv4, and as the link-local address fe80::1 for IPv6.</p>
 <h2>LIMITATIONS</h2>
<p>Currently, IGMP/MLD proxying (RFC 4605) and support for SCTP (RFC 4960) are not implemented.</p>
<p>TCP Selective Acknowledgment (RFC 2018), as well as Protection Against Wrapped Sequences (PAWS) and Round-Trip Time Measurement (RTTM), both described by RFC 7232, are currently not implemented.</p>
 <h2>AUTHORS</h2>
<p>Stefano Brivio &lt;sbrivio@redhat.com&gt;, David Gibson &lt;david@gibson.dropbear.id.au&gt;.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report issues on the bug tracker at https://passt.top/passt/bugs, or send a message to the passt-user@passt.top mailing list, see https://passt.top/passt/lists.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2020-2022 Red Hat GmbH.</p>
<p><b>passt</b> and <b>pasta</b> are free software: you can redistribute them and/or modify them under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7), <b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1), <b>qrap</b>(1), <b>slirp4netns</b>(1).</p>
<p>High-level documentation is available at https://passt.top/passt/about/.</p>

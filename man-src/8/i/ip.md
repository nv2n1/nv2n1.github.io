---
title: "ip(8)"
name: "ip"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip/"
description: "ip – show / manipulate routing, network devices, interfaces and tunnels"
---

<p>ip – show / manipulate routing, network devices, interfaces and tunnels</p> <h2>SYNOPSIS</h2>
<p>ip [ OPTIONS ] OBJECT { COMMAND | help }</p><p>ip [ -force ] -batch filename</p><p>OBJECT := { address | addrlabel | fou | help | ila | ioam | l2tp | link | macsec | maddress | monitor | mptcp | mroute | mrule | neighbor | neighbour | netconf | netns | nexthop | ntable | ntbl | route | rule | sr | tap | tcpmetrics | token | tunnel | tuntap | vrf | xfrm }</p><p>OPTIONS := { -V[ersion] | -h[uman-readable] | -s[tatistics] | -d[etails] | -r[esolve] | -iec | -f[amily] { inet | inet6 | link } | -4 | -6 | -B | -0 | -l[oops] { maximum-addr-flush-attempts } | -o[neline] | -rc[vbuf] [size] | -t[imestamp] | -ts[hort] | -n[etns] name | -N[umeric] | -a[ll] | -c[olor] | -br[ief] | -j[son] | -p[retty] }</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>,<b> -Version</b></dt> 
<dd>Print the version of the <b>ip</b> utility and exit.  </dd> 
<dt><b>-h</b>,<b> -human</b>,<b> -human-readable</b></dt> 
<dd>output statistics with human readable values followed by suffix.  </dd> 
<dt><b>-b</b>,<b> -batch </b>&lt;FILENAME&gt;</dt> 
<dd>Read commands from provided file or standard input and invoke them. First failure will cause termination of ip.  </dd> 
<dt><b>-force</b></dt> 
<dd>Don't terminate ip on errors in batch mode. If there were any errors during execution of the commands, the application return code will be non zero.  </dd> 
<dt><b>-s</b>,<b> -stats</b>,<b> -statistics</b></dt> 
<dd>Output more information. If the option appears twice or more, the amount of information increases. As a rule, the information is statistics or some time values.  </dd> 
<dt><b>-d</b>,<b> -details</b></dt> 
<dd>Output more detailed information.  </dd> 
<dt><b>-l</b>,<b> -loops </b>&lt;COUNT&gt;</dt> 
<dd>Specify maximum number of loops the 'ip address flush' logic will attempt before giving up. The default is 10. Zero (0) means loop until all addresses are removed.  </dd> 
<dt><b>-f</b>,<b> -family </b>&lt;FAMILY&gt;</dt> 
<dd>Specifies the protocol family to use. The protocol family identifier can be one of <b>inet</b>,<b> inet6</b>,<b> bridge</b>,<b> mpls</b> or <b>link</b>. If this option is not present, the protocol family is guessed from other arguments. If the rest of the command line does not give enough information to guess the family, <b>ip</b> falls back to the default one, usually <b>inet</b> or <b>any</b>. <b>link</b> is a special family identifier meaning that no networking protocol is involved.  </dd> 
<dt><b>-4</b></dt> 
<dd>shortcut for <b>-family inet</b>.  </dd> 
<dt><b>-6</b></dt> 
<dd>shortcut for <b>-family inet6</b>.  </dd> 
<dt><b>-B</b></dt> 
<dd>shortcut for <b>-family bridge</b>.  </dd> 
<dt><b>-M</b></dt> 
<dd>shortcut for <b>-family mpls</b>.  </dd> 
<dt><b>-0</b></dt> 
<dd>shortcut for <b>-family link</b>.  </dd> 
<dt><b>-o</b>,<b> -oneline</b></dt> 
<dd>output each record on a single line, replacing line feeds with the <b>'\'</b> character. This is convenient when you want to count records with <b><a href="/docs/linux/man/1-wc/">wc</a></b>(1) or to <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) the output.  </dd> 
<dt><b>-r</b>,<b> -resolve</b></dt> 
<dd>use the system's name resolver to print DNS names instead of host addresses.  </dd> 
<dt><b>-n</b>,<b> -netns </b>&lt;NETNS&gt;</dt> 
<dd>switches <b>ip</b> to the specified network namespace <i>NETNS</i>. Actually it just simplifies executing of: <p><b>ip netns exec</b> <i>NETNS</i> <b>ip</b> [ <i>OPTIONS</i> ] <i>OBJECT</i> { <i>COMMAND</i> | <b>help</b> }</p> <p>to</p> <p><b>ip</b> -n[etns] <i>NETNS</i> [ <i>OPTIONS</i> ] <i>OBJECT</i> { <i>COMMAND</i> | <b>help</b> }</p>  </dd> 
<dt><b>-N</b>,<b> -Numeric</b></dt> 
<dd>Print the number of protocol, scope, dsfield, etc directly instead of converting it to human readable name.  </dd> 
<dt><b>-a</b>,<b> -all</b></dt> 
<dd>executes specified command over all objects, it depends if command supports this option.  </dd> 
<dt><b>-c</b>[<b>color</b>][<b>=</b>{<b>always</b>|<b>auto</b>|<b>never</b>}</dt> 
<dd>Configure color output. If parameter is omitted or <b>always</b>, color output is enabled regardless of stdout state. If parameter is <b>auto</b>, stdout is checked to be a terminal before enabling color output. If parameter is <b>never</b>, color output is disabled. If specified multiple times, the last one takes precedence. This flag is ignored if <b>-json</b> is also given. <p>Used color palette can be influenced by <b>COLORFGBG</b> environment variable (see <b>ENVIRONMENT</b>).</p>  </dd> 
<dt><b>-t</b>,<b> -timestamp</b></dt> 
<dd>display current time when using monitor option.  </dd> 
<dt><b>-ts</b>,<b> -tshort</b></dt> 
<dd>Like <b>-timestamp</b>, but use shorter format.  </dd> 
<dt><b>-rc</b>,<b> -rcvbuf</b>&lt;SIZE&gt;</dt> 
<dd>Set the netlink socket receive buffer size, defaults to 1MB.  </dd> 
<dt><b>-iec</b></dt> 
<dd>print human readable rates in IEC units (e.g. 1Ki = 1024).  </dd> 
<dt><b>-br</b>,<b> -brief</b></dt> 
<dd>Print only basic information in a tabular format for better readability. This option is currently only supported by <b>ip addr show </b>,<b> ip link show </b>&amp;<b> ip neigh show </b>commands.  </dd> 
<dt><b>-j</b>,<b> -json</b></dt> 
<dd>Output results in JavaScript Object Notation (JSON).  </dd> 
<dt><b>-p</b>,<b> -pretty</b></dt> 
<dd>The default JSON format is compact and more efficient to parse but hard for most users to read. This flag adds indentation for readability.  </dd> 
<dt><b>-echo</b></dt> 
<dd>Request the kernel to send the applied configuration back.  </dd>
</dl> <h2>IP - COMMAND SYNTAX</h2> <h3><i>OBJECT</i></h3>
<dl> 
<dt><b>address</b></dt> 
<dd>- protocol (IP or IPv6) address on a device.  </dd> 
<dt><b>addrlabel</b></dt> 
<dd>- label configuration for protocol address selection.  </dd> 
<dt><b>fou</b></dt> 
<dd>- Foo-over-UDP receive port configuration.  </dd> 
<dt><b>ila</b></dt> 
<dd>- manage identifier locator addresses (ILA).  </dd> 
<dt><b>ioam</b></dt> 
<dd>- manage IOAM namespaces and IOAM schemas.  </dd> 
<dt><b>l2tp</b></dt> 
<dd>- tunnel ethernet over IP (L2TPv3).  </dd> 
<dt><b>link</b></dt> 
<dd>- network device.  </dd> 
<dt><b>macsec</b></dt> 
<dd>- MACsec device configuration.  </dd> 
<dt><b>maddress</b></dt> 
<dd>- multicast address.  </dd> 
<dt><b>monitor</b></dt> 
<dd>- watch for netlink messages.  </dd> 
<dt><b>mptcp</b></dt> 
<dd>- manage MPTCP path manager.  </dd> 
<dt><b>mroute</b></dt> 
<dd>- multicast routing cache entry.  </dd> 
<dt><b>mrule</b></dt> 
<dd>- rule in multicast routing policy database.  </dd> 
<dt><b>neighbour</b></dt> 
<dd>- manage ARP or NDISC cache entries.  </dd> 
<dt><b>netconf</b></dt> 
<dd>- network configuration monitoring.  </dd> 
<dt><b>netns</b></dt> 
<dd>- manage network namespaces.  </dd> 
<dt><b>nexthop</b></dt> 
<dd>- manage nexthop objects.  </dd> 
<dt><b>ntable</b></dt> 
<dd>- manage the neighbor cache's operation.  </dd> 
<dt><b>route</b></dt> 
<dd>- routing table entry.  </dd> 
<dt><b>rule</b></dt> 
<dd>- rule in routing policy database.  </dd> 
<dt><b>sr</b></dt> 
<dd>- manage IPv6 segment routing.  </dd> 
<dt><b>stats</b></dt> 
<dd>- manage and show interface statistics.  </dd> 
<dt><b>tcp_metrics/tcpmetrics</b></dt> 
<dd>- manage TCP Metrics.  </dd> 
<dt><b>token</b></dt> 
<dd>- manage tokenized interface identifiers.  </dd> 
<dt><b>tunnel</b></dt> 
<dd>- tunnel over IP.  </dd> 
<dt><b>tuntap</b></dt> 
<dd>- manage TUN/TAP devices.  </dd> 
<dt><b>vrf</b></dt> 
<dd>- manage virtual routing and forwarding devices.  </dd> 
<dt><b>xfrm</b></dt> 
<dd>- manage IPSec policies.  </dd>
</dl>
<p>The names of all objects may be written in full or abbreviated form, for example <b>address</b> can be abbreviated as <b>addr</b> or just <b>a.</b></p>
 <h3><i>COMMAND</i></h3>
<p>Specifies the action to perform on the object. The set of possible actions depends on the object type. As a rule, it is possible to <b>add</b>,<b> delete</b> and <b>show</b> (or <b>list</b> ) objects, but some objects do not allow all of these operations or have some additional commands. The <b>help</b> command is available for all objects. It prints out a list of available commands and argument syntax conventions.</p>
<p>If no command is given, some default command is assumed. Usually it is <b>list</b> or, if the objects of this class cannot be listed, <b>help</b>.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>COLORFGBG</b></dt> 
<dd>If set, it's value is used for detection whether background is dark or light and use contrast colors for it. <p>COLORFGBG environment variable usually contains either two or three values separated by semicolons; we want the last value in either case. If this value is 0-6 or 8, chose colors suitable for dark background:</p> <p>COLORFGBG=&quot;;0&quot; ip -c a</p>  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful, and 1 if there is a syntax error. If an error was reported by the kernel exit status is 2.</p>
 <h2>EXAMPLES</h2>
<p>ip addr</p>
<p>Shows addresses assigned to all network interfaces.</p>
<p>ip neigh</p>
<p>Shows the current neighbour table in kernel.</p>
<p>ip link set x up</p>
<p>Bring up interface x.</p>
<p>ip link set x down</p>
<p>Bring down interface x.</p>
<p>ip route</p>
<p>Show table routes.</p>
 <h2>HISTORY</h2>
<p><b>ip</b> was written by Alexey N. Kuznetsov and added in Linux 2.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip-address/">ip-address</a></b>(8), <b><a href="/docs/linux/man/8-ip-addrlabel/">ip-addrlabel</a></b>(8), <b><a href="/docs/linux/man/8-ip-fou/">ip-fou</a></b>(8), <b><a href="/docs/linux/man/8-ip-ioam/">ip-ioam</a></b>(8), <b><a href="/docs/linux/man/8-ip-l2tp/">ip-l2tp</a></b>(8), <b><a href="/docs/linux/man/8-ip-link/">ip-link</a></b>(8), <b><a href="/docs/linux/man/8-ip-macsec/">ip-macsec</a></b>(8), <b><a href="/docs/linux/man/8-ip-maddress/">ip-maddress</a></b>(8), <b><a href="/docs/linux/man/8-ip-monitor/">ip-monitor</a></b>(8), <b><a href="/docs/linux/man/8-ip-mptcp/">ip-mptcp</a></b>(8), <b><a href="/docs/linux/man/8-ip-mroute/">ip-mroute</a></b>(8), <b><a href="/docs/linux/man/8-ip-neighbour/">ip-neighbour</a></b>(8), <b><a href="/docs/linux/man/8-ip-netconf/">ip-netconf</a></b>(8), <b><a href="/docs/linux/man/8-ip-netns/">ip-netns</a></b>(8), <b><a href="/docs/linux/man/8-ip-nexthop/">ip-nexthop</a></b>(8), <b><a href="/docs/linux/man/8-ip-ntable/">ip-ntable</a></b>(8), <b><a href="/docs/linux/man/8-ip-route/">ip-route</a></b>(8), <b><a href="/docs/linux/man/8-ip-rule/">ip-rule</a></b>(8), <b><a href="/docs/linux/man/8-ip-sr/">ip-sr</a></b>(8), <b>ip-stats</b>(8), <b><a href="/docs/linux/man/8-ip-tcp_metrics/">ip-tcp_metrics</a></b>(8), <b><a href="/docs/linux/man/8-ip-token/">ip-token</a></b>(8), <b><a href="/docs/linux/man/8-ip-tunnel/">ip-tunnel</a></b>(8), <b><a href="/docs/linux/man/8-ip-vrf/">ip-vrf</a></b>(8), <b><a href="/docs/linux/man/8-ip-xfrm/">ip-xfrm</a></b>(8) <br/> IP Command reference <b>ip-cref.ps</b></p> <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Original Manpage by Michail Litvak &lt;mci@owl.openwall.com&gt;</p>

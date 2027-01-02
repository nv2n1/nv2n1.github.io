---
title: "smcrouted(8)"
name: "smcrouted"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smcrouted/"
description: "smcrouted – SMCRoute, a static multicast router"
---

<p><code>smcrouted</code> – SMCRoute, a static multicast router</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>smcrouted</code></td> <td>[<code>-nNhsv</code>] [<code>-c</code> <var>SEC</var>] [<code>-d</code> <var>SEC</var>] [<code>-e</code> <var>CMD</var>] [<code>-f</code> <var>FILE</var>] [<code>-F</code> <var>FILE</var>] [<code>-i</code> <var>NAME</var>] [<code>-l</code> <var>LVL</var>] [<code>-m</code> <var>SEC</var>] [<code>-p</code> <var>USER:GROUP</var>] [<code>-P</code> <var>FILE</var>] [<code>-t</code> <var>ID</var>] [<code>-u</code> <var>FILE</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>smcrouted</code> is a static multicast routing daemon providing fine grained control over the multicast forwarding cache (MFC) in the UNIX kernel. Both IPv4 and IPv6 are fully supported.</p>
<p><code>smcrouted</code> can be used as an alternative to dynamic multicast daemons like mrouted(8), pimd(8) or pim6sd(8) in situations where static multicast routes should be maintained and/or no proper IGMP or MLD signaling exists.</p>
<p>Multicast routes exist in the UNIX kernel only as long as a multicast routing daemon is running. On Linux, multiple multicast routers can run simultaneously using different multicast routing tables. To run <code>smcrouted</code> and, <code>mrouted</code> at the same time, set the former to use a routing table other than the default (0).</p>
<p><code>smcrouted</code> modifies the kernel routing table and needs either full <var>superuser rights</var>, or <code>CAP_NET_ADMIN</code> on Linux. This also applies to the friendly control tool smcroutectl(8).</p> <h3>Warning</h3>
<p>Be careful when creating multicast routes. You can easily flood your networks by inadvertently creating routing loops. Either direct loops listing an inbound interface also as an outbound, or indirect loops by going through other routers.</p> <h2>OPTIONS</h2>
<p>The following command line options are available:</p>
<dl> 
<dt><code>-c</code> <var>SEC</var></dt> 
<dd>Flush unused dynamic (*,G) multicast routes every <var>SEC</var> seconds. <p>This option is intended for systems with topology changes, i.e., when inbound multicast may change both interface and source IP address. E.g. in a setup with at least two VRRP routers. If there is no way of detecting such a topology change this option makes sure to periodically flush all dynamically learned multicast routes so that traffic may resume. Flushing of a specific route only occurs if it was unused during the last flush interval, i.e. there was no traffic matching it. This avoids toggling between different inbound interfaces if traffic arrives on several interfaces simultaneously. In this case, the first selected inbound interface is retained until traffic on it ceases.</p> <p>Default is 60 sec, set to 0 to disable. See also the <code>smcroutectl flush</code> command, which can be called manually on topology changes.</p> </dd> 
<dt><code>-d</code> <var>SEC</var></dt> 
<dd>Daemon startup delay. Delays the probe of interfaces and parsing of the configuration file. Note, the PID file is also not created, since the daemon is not ready yet. <p>This command line option, although useful in some use-cases, is fragile. It is almost always better to rely on an init or process supervisor that handles dependencies properly, like <a href="/docs/linux/man/8-finit/">finit</a>(8), which can wait for interfaces to come up and files to be created before starting a service.</p> </dd> 
<dt><code>-e</code> <var>CMD</var></dt> 
<dd>Specify external script or command to be called when <code>smcrouted</code> has loaded/reloaded all static multicast routes from the configuration file, or when a source-less (ANY) rule has been installed.</dd> 
<dt><code>-f</code> <var>FILE</var></dt> 
<dd>Alternate configuration file, default /etc/smcroute.conf</dd> 
<dt><code>-F</code> <var>FILE</var></dt> 
<dd>Check configuration file syntax, use <code>-l</code> <var>LEVEL</var> to increase verbosity. Returns non-zero on error.</dd> 
<dt><code>-h</code></dt> 
<dd>Show summary of command line options and exit.</dd> 
<dt><code>-i</code> <var>NAME</var></dt> 
<dd>Set daemon identity. Used to create unique PID, IPC socket, and configuration file names, as well as set the syslog identity. E.g., <code>-I</code> <var>foo</var> would make <code>smcrouted</code> look for <code>/etc/foo.conf</code>, write its PID to <code>/var/run/foo.pid</code> and create an IPC socket for <code>smcroutectl</code> in <code>/var/run/foo.sock</code>. <p>For <code>smcroutectl</code> the same option can be used to select the proper <code>smcrouted</code> instance to send IPC to.</p> <p>This option is required for both daemon and client when running multiple <code>smcrouted</code> instances, using multiple routing tables, on Linux.</p> </dd> 
<dt><code>-l</code> <var>LEVEL</var></dt> 
<dd>Set log level: none, err, notice, info, debug. Default is notice.</dd> 
<dt><code>-m</code> <var>SEC</var></dt> 
<dd>Modify Multicast Router Discovery (mrdisc) announcement interval. Default 20 sec. This option is only available when <code>smcrouted</code> is built with mrdisc support (Linux, and IPv4, only). RFC4286.</dd> 
<dt><code>-n</code></dt> 
<dd>Run daemon in foreground, do not detach from controlling terminal</dd> 
<dt><code>-N</code></dt> 
<dd>By default <code>smcrouted</code> enables multicast routing on all available, and multicast capable, interfaces in the system. These interfaces are enumerated as VIFs, virtual interfaces, of which most UNIX systems have a very limited amount, usually 32. This daemon option inverts the behavior so no interfaces are enabled by default. Useful on systems with many interfaces, where multicast routing only makes use of a few. <p>The config file setting <var>phyint IFNAME enable</var> is required to enable the required interfaces.</p> </dd> 
<dt><code>-p</code> <var>USER</var> [:GROUP]</dt> 
<dd>Drop root privileges to USER:GROUP after start and retain CAP_NET_ADMIN capabilities only. The :GROUP is optional. This option is only available when <code>smcrouted</code> is built with libcap support.</dd> 
<dt><code>-P</code> <var>FILE</var></dt> 
<dd>Set PID file name, and optionally full path, in case you need to override the default identity, or the identity set with <code>-i</code> <var>NAME</var>. Regardless, setting this option overrides all others, but it is recommended to use the ident option instead.</dd> 
<dt><code>-s</code></dt> 
<dd>Let daemon log to syslog, default unless running in foreground.</dd> 
<dt><code>-t</code> <var>ID</var></dt> 
<dd>Set multicast routing table ID. Remember to also create routing rules directing packets to the table. This example uses routing table ID 123: <pre>ip mrule add iif eth0 lookup 123
ip mrule add oif eth0 lookup 123</pre> <p><code>Note:</code> Only available on Linux.</p> </dd> 
<dt><code>-u</code> <var>FILE</var></dt> 
<dd>UNIX domain socket path, used for the IPC between <code>smcrouted</code> and <code>smcroutectl</code>. Use this to override the default socket path, derived from the daemon identity, <code>-i</code> <var>NAME</var>. This option can be useful when overriding the identity is not sufficient, e.g. for testing. The default depends on how <code>smcrouted</code> is configured at build time, see FILES.</dd> 
<dt><code>-v</code></dt> 
<dd>Show program version and support information.</dd>
</dl>
<p>The <code>-e</code> <var>CMD</var> option is useful if you want to trigger other processes to start when <code>smcrouted</code> has completed installing dynamic multicast routes from (*,G) rules in /etc/smcroute.conf, or when a source-less (ANY) route, a.k.a (*,G) multicast rule, from /etc/smcroute.conf. is matched and installed. For instance, calling <var>conntrack</var> on Linux to flush firewall connection tracking when NAT:ing multicast.</p>
<p>The script <var>CMD</var> is called with an argument <var>reload</var> or <var>install</var> to let the script know if it is called on SIGHUP/startup, or when a (*,G) rule is matched and installed. In the latter case <code>smcrouted</code> also sets two environment variables: <code>source</code>, and <code>group</code>. Beware that these environment variables are unconditionally overwritten by <code>smcrouted</code> and can thus not be used to pass information to the script from outside of <code>smcrouted</code>.</p> <h2>OPERATION</h2> <h3>Introduction</h3>
<p>When <code>smcrouted</code> starts up it scans for available network interfaces that have the <code>MULTICAST</code> flag set. Provided the <code>-N</code> flag is not set, each interface is enumerated as a virtual interface (VIF) which is what the kernel's multicast routing stack uses. The enumeration process on some operating systems also require each interface to have an IP address, but Linux and FreeBSD systems only require the ifindex and the MULTICAST flag. If the interface does not yet exist when <code>smcrouted</code> starts, the <code>-d</code> <var>SEC</var> flag can be used to delay startup. Otherwise <code>smcrouted</code> needs to be reloaded (e.g., using SIGHUP) when a new interface has been added to the system.</p>
<p>Since VIFs are a limited resource, most operating systems only support 32 in total, the administrator may need to declare which interfaces to use for multicast routing using the /etc/smcroute.conf <code>phyint</code> directive. It is recommended to always start <code>smcrouted</code> with the <code>-N</code> flag, disabling VIF creation by default, and then selectively enable each of the interfaces you are going to route between. See smcroute.conf(5) for more information.</p> <h3>Multicast Scoping</h3>
<p>Because multicast inherently is broadcast there is an obvious need to limit. On a LAN this is usually managed automatically by bridges (switches) with built-in multicast snooping (IGMP and MLD). Between LANs there is also the need to scope multicast, often the same multicast groups are used for different purposes on different LANs. This must be managed by administrators, at least three options exist:</p> <dl> 
<dt><code>TTL scoping</code></dt> 
<dd>The traditional way of &quot;raising walls&quot; between zones. The outbound interfaces of routers are given a TTL threshold greater than the hop it represents. The default TTL threshold is 1. Managing the routers is a lot easier than adjusting the TTL value of each multicast sender. The only real downside to this is that it scales poorly with the number of routers and it affects all multicast traversing the router's interfaces.</dd> 
<dt><code>Administrative scoping (RFC2365)</code></dt> 
<dd>This is one of the current best practices, defining boundaries for sets of multicast groups instead of limiting all multicast (as TTL scoping does). In the case of <code>smcrouted</code> this is left to the administrator to manage. See mrouted(8), and mrouted.conf(5), for more details.</dd> 
<dt><code>Filtering</code></dt> 
<dd>Some sort of filtering mechanism, e.g., firewall (Linux netfilter) or low-level filter (Linux tc or eBPF) that may even have some hardware offloading support (TCAM). The firewall is likely the most common since it is also often used to set up SNAT or 1:1 NAT (Linux netmap).</dd>
</dl> <h3>Multicast Routes</h3>
<p>A multicast route is defined by an input interface <var>IFNAME</var>, the sender's unicast IP address <var>SOURCE</var>, which is optional, the multicast group <var>GROUP</var> and a list of, at least one, output interface <var>IFNAME [IFNAME ...]</var>.</p> <pre>mroute from eth0                  group 225.1.2.3  to eth1 eth2
mroute from eth0 source 1.2.3.4   group 225.3.2.1  to eth1 eth2

mroute from eth0                  group  ff2e::42  to eth1 eth2
mroute from eth0 source 2001:3::1 group  ff2e::43  to eth1 eth2</pre> <p>The sender address and multicast group must both be either IPv4 or IPv6 addresses.</p>
<p>The output interfaces are not needed when removing routes using the <code>smcroutectl remove</code> command. The first three parameters are sufficient to identify the source of the multicast route.</p>
<p>The intended purpose of <code>smcrouted</code> is to aid in situations where dynamic multicast routing does not work properly. However, a dynamic multicast routing protocol is in nearly all cases the preferred solution. The reason for this is their ability to translate Layer-3 signaling to Layer-2 and vice versa (IGMP or MLD).</p>
<p><b>Note:</b> the optional source address multicast routes are not installed in the kernel multicast forwarding cache (MFC) by <code>smcrouted</code>. Instead, it dynamically installs new routes to the kernel MFC, matching the group and inbound interface, when the kernel notifies <code>smcrouted</code> using &quot;upcalls&quot; called <code>NOCACHE</code> messages. This feature was grafted onto <code>smcrouted</code> from mrouted(8), and may not work as intended in all use-cases.</p> <h3>Multicast Groups</h3>
<p><code>smcrouted</code> is capable of simple group join and leave by sending commands to the kernel. The kernel then handles sending Layer-2 IGMP/MLD join and leave frames as needed. This can be used for testing but is also useful sometimes to open up multicast from the sender if located on a LAN with switches equipped with IGMP/MLD Snooping. Such devices will prevent forwarding of multicast unless an IGMP/MLD capable router or multicast client is located on the same physical port as you run <code>smcrouted</code> on. However, this feature of <code>smcrouted</code> is only intended as a workaround. Some platforms impose a limit on the maximum number of groups that can be joined, some of these systems can be tuned to increase this limit. For bigger installations it is strongly recommended to instead address the root cause, e.g. enable multicast router ports on intermediate switches, either statically or by enabling the multicast router discovery feature of <code>smcrouted</code>.</p>
<p>To emulate a multicast client using <code>smcrouted</code> you use the <code>join</code> and <code>leave</code> commands to issue join and leave commands for a given multicast group on a given interface <var>IFNAME</var>. The <var>GROUP</var> may be given in an IPv4 or IPv6 address format.</p>
<p>The command is passed to the daemon that passes it to the kernel. The kernel then tries to join the multicast group <var>GROUP</var> on interface <var>IFNAME</var> by starting IGMP, or MLD for IPv6 group address, signaling on the given interface. This signaling may be received by routers/switches connected on that network supporting IGMP/MLD multicast signaling and, in turn, start forwarding the requested multicast stream eventually reach your desired interface.</p> <h3>Multiple Daemon Instances</h3>
<p>When running multiple <code>smcrouted</code> instances, using the <code>-t</code> <var>ID</var> command line flag, one per routing table on Linux, it is required to use the <code>-i</code> <var>NAME</var> option to both daemon and client. This because the name of the IPC socket used for communicating is composed from the identity.</p> <h2>DEBUGGING</h2>
<p>The most common problem when attempting to route multicast is the TTL. Always start by verifying that the TTL of your multicast stream is not set to 1, because the router decrements the TTL of an IP frame before routing it. Test your setup using <a href="/docs/linux/man/8-ping/">ping</a>(8) or <a href="/docs/linux/man/1-iperf/">iperf</a>(1). Either of which is capable of creating multicast traffic with an adjustable TTL. Iperf in particular is useful since it can act both as a multicast source (sender) and a multicast sink (receiver). For more advanced IP multicast testing the mcjoin(1) tool can be used.</p> <h3>Note</h3>
<p>A lot of extra information is sent under the daemon facility and the debug priority to the syslog daemon. Use ‘<code>smcrouted -s -l debug</code>’ to enable.</p> <h2>SIGNALS</h2>
<p>For convenience in sending signals, <code>smcrouted</code> writes its process ID to /var/run/smcroute.pid upon startup, unless the <code>-p</code> <var>FILE</var> or <code>-i</code> <var>NAME</var> options are used to change the identity or file name used. The following signals are supported:</p>

<dl> 
<dt><code>HUP</code></dt> 
<dd>Tell <code>smcrouted</code> to reload its configuration file and activate the changes.</dd> 
<dt><code>INT</code></dt> 
<dd>Terminates execution gracefully.</dd> 
<dt><code>TERM</code></dt> 
<dd>The same as INT.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/smcroute.conf</dt> 
<dd>Optional configuration file for <code>smcrouted</code>. Defined interfaces to use, groups to join, and routes to set when starting, or reloading <code>smcrouted</code> on <var>SIGHUP</var>. Like the PID file, the name of the configuration file may be different depending on command line options given to the daemon. Most notably, <code>-I</code> <var>IDENT</var> defines the full suite of files used by the <code>smcrouted</code> daemon. See smcroute.conf(5) for details.</dd> 
<dt>/etc/smcroute.d/*.conf</dt> 
<dd>Optional configuration directory, path defined by convention only, actual configuration directory, or file(s) to include, defined by /etc/smcroute.conf. See smcroute.conf(5) for details.</dd> 
<dt>/var/run/smcroute.pid</dt> 
<dd>Default PID file (re)created by <code>smcrouted</code> when it has started up and is ready to receive commands. See also the <code>-i</code> <var>NAME</var> or <code>-P</code> <var>FILE</var> options which can change the default name.</dd> 
<dt>/var/run/smcroute.sock</dt> 
<dd>IPC socket created by <code>smcrouted</code> for use by <code>smcroutectl</code>. Same caveats apply to this file as the previous two, command line options <code>-i</code> <var>NAME</var> and <code>-S</code> <var>FILE</var> to the daemon can be used to change the socket file name.</dd> 
<dt>/proc/net/ip_mr_cache</dt> 
<dd>Linux specific, holds active IPv4 multicast routes.</dd> 
<dt>/proc/net/ip_mr_vif</dt> 
<dd>Linux specific, holds the IPv4 virtual interfaces used by the active multicast routing daemon.</dd> 
<dt>/proc/net/ip6_mr_cache</dt> 
<dd>Linux specific, holds active IPv6 multicast routes.</dd> 
<dt>/proc/net/ip6_mr_vif</dt> 
<dd>Linux specific, holds the IPv6 virtual interfaces used by the active multicast routing daemon.</dd> 
<dt>/proc/net/igmp</dt> 
<dd>Linux specific, holds active IGMP ASM (*,G) joins.</dd> 
<dt>/proc/net/igmp6</dt> 
<dd>Linux specific, holds active MLD ASM (*,G) joins.</dd> 
<dt>/proc/net/mcfilter</dt> 
<dd>Linux specific, holds active IGMP SSM (S,G) joins.</dd> 
<dt>/proc/net/mcfilter6</dt> 
<dd>Linux specific, holds active MLD SSM (S,G) joins.</dd> 
<dt>/proc/sys/net/ipv4/igmp_max_memberships</dt> 
<dd>Linux specific tuning of max IGMP ASM (*,G) per socket, default 20.</dd> 
<dt>/proc/sys/net/ipv4/igmp_max_msf</dt> 
<dd>Linux specific tuning of max IGMP SSM (S,G) per socket, default 10.</dd>
</dl>
<p>BSD systems may consult the netstat(1) tool for stats on virtual multicast interface tables and multicast forwarding caches, and VIF/MIF allocation, as well as the ifmcstat(8) tool for querying group membership.</p> <h2>EXIT STATUS</h2>
<p><code>smcrouted</code> leverages BSD sysexits.h exit codes (64-78), which process supervisors like <a href="/docs/linux/man/1-systemd/">systemd</a>(1) and <a href="/docs/linux/man/8-finit/">finit</a>(8) understands. The following table details what codes are used for and how to interpret them.</p>
<table> <tr> <td><b>Status</b></td> <td><b>Symbolic Name</b></td> <td><b>Description</b></td> </tr> <tr> <td>0</td> <td>EX_OK</td> <td>Success</td> </tr> <tr> <td>64</td> <td>EX_USAGE</td> <td>Invalid command line option, or missing argument</td> </tr> <tr> <td>69</td> <td>EX_UNAVAILABLE</td> <td>Multicast routing socket (or table) already in use</td> </tr> <tr> <td>79</td> <td>EX_SOFTWARE</td> <td>Internal error, bug in <code>smcrouted</code></td> </tr> <tr> <td>71</td> <td>EX_OSERR</td> <td>Failed <code>fork</code>(), <code>daemon</code>(), <code>getifaddrs</code>(), <code>malloc</code>(), etc.</td> </tr> <tr> <td>76</td> <td>EX_PROTOCOL</td> <td>Kernel does not seem to support multicast routing</td> </tr> <tr> <td>77</td> <td>EX_NOPERM</td> <td>Not enough permissions to run</td> </tr> <tr> <td>78</td> <td>EX_CONFIG</td> <td>Parse error in configuration file</td> </tr>
</table> <h2>SEE ALSO</h2>
<p>smcroute.conf(5), smcroutectl(8), mrouted(8), pimd(8), pim6sd(8), <a href="/docs/linux/man/8-ping/">ping</a>(8), mcjoin(1), <a href="/docs/linux/man/1-iperf/">iperf</a>(1)</p> <h2>AUTHORS</h2>
<p>SMCRoute was originally created by Carsten Schill &lt;<a href="mailto:carsten@cschill.de">carsten@cschill.de</a>&gt;. Initial IPv6 support by Todd Hayton &lt;<a href="mailto:todd.hayton@gmail.com">todd.hayton@gmail.com</a>&gt;. Initial FreeBSD support by Micha Lenk &lt;<a href="mailto:micha@debian.org">micha@debian.org</a>&gt;.</p>
<p>SMCRoute is currently maintained by Joachim Wiberg &lt;<a href="mailto:troglobit@gmail.com">troglobit@gmail.com</a>&gt;, and Micha Lenk &lt;<a href="mailto:micha@debian.org">micha@debian.org</a>&gt; at <a href="https://github.com/troglobit/smcroute">GitHub</a>.</p>

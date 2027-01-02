---
title: "smcroute.conf(5)"
name: "smcroute-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-smcroute-conf/"
description: "smcroute.conf – smcrouted configuration file format"
---

<p><code>smcroute.conf</code> – smcrouted configuration file format</p> <h2>DESCRIPTION</h2>
<p>The file <code>smcroute.conf</code> is, strictly speaking, not critical to the operation of <code>smcrouted</code>. Some warnings may be logged, and provided the daemon is <b>not</b> started with <code>-N</code>, it enables VIFs for all interfaces it can find and then waits for commands from smcroutectl(8). As you can tell from that caveat, any non-trivial setup requires an <code>smcroute.conf</code>.</p>
<p>On most systems the configuration file(s) are available in:</p> <dl> 
<dt>/etc/smcroute.conf</dt> 
<dd>The traditional location, with all routes, group joins, and interfaces.</dd> 
<dt>/etc/smcroute.d/*.conf</dt> 
<dd>Recently an <code>include</code> directive was added to <code>smcroute.conf</code>, which allows for including other files. By convention /etc/smcroute.d/ has been selected as the default in the bundled example <code>smcroute.conf</code>. See more about the <code>include</code> directive below.</dd>
</dl> <p>In debug mode, <code>smcrouted</code> logs the success of parsing each line and setting up a route. There is also a basic syntax validator built-in, see smcrouted(8) for more information.</p> <h2>SYNTAX</h2>
<p>This section details the syntax of each of the available configuration file directives.</p>
<p>Comments start with “#” and run to the end of line. See the EXAMPLE below.</p> <dl> 
<dt><code>phyint</code> <var>IFNAME</var> [<code>enable</code> | <code>disable</code>] [<code>mrdisc</code>] [<code>ttl-threshold</code> <var>TTL</var>]</dt> 
<dd>By default all interfaces on the system are enabled and possible to route between, provided they have the <code>MULTICAST</code> interface flag set. The <code>phyint</code> directive can be used to selectively enable, or disable, interfaces from being mapped to virtual interfaces (VIFs), which the multicast routing stack actually employs. VIFs are limited, most operating systems only have 32, it is recommended to disable all interfaces by default, with ‘<code><code>smcrouted</code> <code>-N</code></code>’, and enable them one by one using this directive. <p><code>mrdisc</code> is an IPv4 specific feature flag to enable Multicast Router Discovery protocol, RFC4286, announcement. This standard is supported by some switch (and router) manufacturers and may be used instead of having <code>mgroup</code> statements for all possible multicast groups you may want to forward.</p> <p><code>ttl-threshold</code> is a very useful setting to help implement &quot;TTL scoping&quot;. I.e., the minimum TTL level a multicast stream must exceed for the kernel to consider it to be routed. The default value (1) means a TTL of 2 or higher is needed for a frame to be forwarded to the routing stack, otherwise it is considered link-local. See smcrouted(8) for more information on multicast scoping.</p> <p><b>Note:</b> all <code>phyint</code> directives must be read by <code>smcrouted</code> before any <code>mgroup</code> or <code>mroute</code> that refer to them! Hence, either place all <code>phyint</code> directives in the main <code>smcroute.conf</code> or, if /etc/smcroute.d/*.conf is used, first in a file named, 00-phyint.conf, or similar.</p> </dd> 
<dt><code>mgroup from</code> <var>IIF</var> [<code>source</code> <var>SOURCE[/LEN]</var>] <code>group</code> <var>GROUP[/LEN]</var></dt> 
<dd>Join a multicast group, with optional prefix length, on a given inbound interface (IIF). The source address is optional, but if given a source specific (SSM) join is performed. Every <code>/LEN</code> is translated to as many sources and groups as specified. To attempt to overcome (configured) kernel limitations, <code>smcrouted</code> probes the amount of joins available per socket. When the socket has been exhausted, another one is opened. At most 2048 sockets are opened. <p>The purpose of joining groups is to use layer-2 signaling to inform switches, and other routers, to open up multicast traffic to your interfaces. Leaving a group is not supported from the configuration file, instead remove the <code>mgroup,</code> or trim its arguments, <code>SIGHUP</code> or <code>smcroutectl reload</code> your daemon.</p> <p><b>Note:</b> use of the <code>mgroup</code> command should be avoided if possible. Instead configure &quot;router ports&quot; or similar on the switches (bridges) on your LAN. This to have them direct all the multicast to your router, or direct select groups if they have such capabilities. Usually MAC multicast filters exist.</p> </dd> 
<dt><code>mroute from</code> <var>IIF</var> [<code>source</code> <var>SOURCE[/LEN]</var>] <code>group</code> <var>GROUP[/LEN]</var> <code>to</code> <var>OIF</var> [<var>OIF ...</var>]</dt> 
<dd>Add a multicast route for packets received on network interface <code>IIF</code>, originating from IP address <code>SOURCE</code>, and sent to the multicast group address <code>GROUP</code>, to the outbound network interface(s) <code>OIF</code> [<code>OIF ...</code>]. <p>The interfaces provided as <code>IIF</code> and <code>OIF</code> can be any network interface name available in the system, as long as it has the <code>MULTICAST</code> flag set. Furthermore, the kernel usually only forwards traffic if the interface(s) have an IP address. These are limitations posed by the kernel, not <code>smcrouted</code>.</p> <p>To add a (*,G) route, either leave SOURCE out completely or set it to 0.0.0.0, and if you want to specify a range, set GROUP/LEN, e.g. 225.0.0.0/24.</p> </dd> 
<dt><code>include</code> <var>PATH</var></dt> 
<dd>Include another <code>smcroute.conf</code> file, or set of files. Matching is performed using <a href="/docs/linux/man/3-glob/">glob</a>(3), and matches are sorted alphabetically. By convention, the example <code>smcroute.conf</code> bundled with <code>smcrouted</code> includes /etc/smcroute.d/*.conf.</dd>
</dl> <h2>EXAMPLE</h2>
<p><code>smcrouted</code> supports reading and setting up multicast routes from a config file. The default location is <var>/etc/smcroute.conf</var>, but this can be overridden using the <code>-f</code> <var>FILE</var> command line option.</p>
<p>The <var>IIF</var> and <var>OIF</var> arguments below are interface names, or interface wildcards of the form <var>eth+</var>, which matches <var>eth0</var>, <var>eth10</var>, etc. Wildcards are available for inbound interfaces.</p> <pre>#
# smcroute.conf example
#
# Syntax:
#   phyint IFNAME &lt;enable|disable&gt; [mrdisc] [ttl-threshold &lt;1-255&gt;]
#   mgroup from IIF [source ADDR[/LEN]] group GROUP[/LEN]
#   mroute from IIF [source ADDR[/LEN]] group GROUP[/LEN] to OIF [OIF ...]
#   include /path/to/*.conf

# Assuming smcrouted was started with the `-N` flag.  Enable interfaces
# required for inbound and outbound traffic.  TTL scoping is enabled on
# all interfaces, e.g., to use eth0 as n outbound interface (OIF), all
# multicast frames must have a TTL of 12 or greater when ingressing.
phyint eth0 enable ttl-threshold 11
phyint eth1 enable ttl-threshold 3
phyint eth2 enable ttl-threshold 5
phyint virbr0 enable ttl-threshold 5

# Instruct the kernel to join the multicast group 225.1.2.3 on interface
# eth0.  Then add an mroute of the same multicast stream, from the host
# 192.168.1.42 on interface eth0 and forward to eth1 and eth2.
mgroup from eth0                     group 225.1.2.3
mroute from eth0 source 192.168.1.42 group 225.1.2.3 to eth1 eth2

# Similarly, but using source-specific group join
mgroup from virbr0 source 192.168.123.110 group 225.1.2.4
mroute from virbr0 source 192.168.123.110 group 225.1.2.4 to eth0

# Allow multicast for group 225.3.2.1, from ANY source, ingressing on
# interface eth0 to be forwarded to eth1 and eth2.  When the kernel
# receives a frame from unknown multicast sender, it asks smcrouted who
# use this &quot;template&quot; to match against, if the ingressing interface and
# group matches, smcrouted installs an (S,G) route in the kernel MFC.
mgroup from eth0 group 225.3.2.1
mroute from eth0 group 225.3.2.1 to eth1 eth2

# The previous is an example of the (*,G) support.  It is also possible
# to specify a range of such rules.
mgroup from eth0 group 225.0.0.0/24
mroute from eth0 group 225.0.0.0/24 to eth1 eth2

# Include any snippet in /etc/smcroute.d/, but please remember that
# all phyint statements must be read first.
include /etc/smcroute.d/*.conf</pre> <h2>CAVEATS</h2>
<p>The source address is optional for both IPv4 and IPv6 multicast routes, this is called (*,G) routing. When omitted, <code>smcrouted</code> dynamically installs (S,G) routes, matching the group and inbound interface, to the kernel when it learns of new inbound multicast. This feature was inherited from mrouted(8), and may not work as intended in all use-cases. Also, depending on kernel and CPU load, account for the setup time to detect and install the route, expect at least one initial frame to be lost when using (*,G) rules.</p> <h2>FILES</h2>
<p>/etc/smcroute.conf, /etc/smcroute.d/*.conf</p> <h2>SEE ALSO</h2>
<p>smcrouted(8), smcroute.conf(5)</p> <h2>AUTHORS</h2>
<p>SMCRoute was originally created by Carsten Schill &lt;<a href="mailto:carsten@cschill.de">carsten@cschill.de</a>&gt;. Initial IPv6 support by Todd Hayton &lt;<a href="mailto:todd.hayton@gmail.com">todd.hayton@gmail.com</a>&gt;. Initial FreeBSD support by Micha Lenk &lt;<a href="mailto:micha@debian.org">micha@debian.org</a>&gt;.</p>
<p>SMCRoute is currently maintained by Joachim Wiberg &lt;<a href="mailto:troglobit@gmail.com">troglobit@gmail.com</a>&gt;, and Micha Lenk &lt;<a href="mailto:micha@debian.org">micha@debian.org</a>&gt; at <a href="https://github.com/troglobit/smcroute">GitHub</a>.</p>

---
title: "smcroutectl(8)"
name: "smcroutectl"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smcroutectl/"
description: "smcroutectl – Control and status tool for smcrouted(8)"
---

<p><code>smcroutectl</code> – Control and status tool for smcrouted(8)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>smcroutectl</code></td> <td>[<code>-bdptv</code>] [<code>-i</code> <var>NAME</var>] [<code>-u</code> <var>FILE</var>] [<var>COMMAND</var>]</td> </tr>
</table><table> <tr> <td><code>smcroutectl</code></td> <td>⟨help | flush | kill | reload | version⟩</td> </tr>
</table><table> <tr> <td><code>smcroutectl</code></td> <td>⟨show⟩ [groups | routes]</td> </tr>
</table><table> <tr> <td><code>smcroutectl</code></td> <td>⟨add  |   rem⟩ IIF [SOURCE] <var>GROUP[/LEN] OIF</var> [OIF ...]</td> </tr>
</table><table> <tr> <td><code>smcroutectl</code></td> <td>⟨join | leave⟩ IIF [SOURCE] <var>GROUP[/LEN]</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>smcroutectl</code> is the control tool for smcrouted(8). It can be used to query status, debug, modify the kernel multicast forwarding cache (MFC), manage group interface memberships, reload <code>smcroute.conf</code>, and kill a running <code>smcrouted</code>.</p> <h2>OPTIONS</h2>
<p>The following <code>smcroutectl</code> options are available:</p>
<dl> 
<dt><code>-b</code></dt> 
<dd>Batch mode, read commands from stdin. <pre>$ sudo smcroutectl -b &lt;&lt;-EOF
	join eth0 225.1.2.3
	add eth0 192.168.1.42 225.1.2.3 eth1 eth2
	rem eth1 225.3.4.5 eth3
	leave eth1 225.3.4.5
	EOF</pre> </dd> 
<dt><code>-d</code></dt> 
<dd>Enable detailed output in show commands.</dd> 
<dt><code>-i</code> <var>NAME</var></dt> 
<dd>Connect to an <code>smcrouted</code> instance that runs with another identity, <var>NAME</var>. <p>This option is required for both <code>smcrouted</code> and <code>smcroutectl</code> when running multiple <code>smcrouted</code> instances, e.g., when using multiple routing tables, on Linux.</p> </dd> 
<dt><code>-p</code></dt> 
<dd>Use plain table headings in <code>show</code> command output. No ANSI control characters are used, not even for probing screen width.</dd> 
<dt><code>-t</code></dt> 
<dd>Skip table headings entirely in <code>show</code> command output.</dd> 
<dt><code>-u</code> <var>FILE</var></dt> 
<dd>UNIX domain socket path, used for the IPC between <code>smcrouted</code> and <code>smcroutectl</code>. Use this to override the default socket path, otherwise derived from the identity, <code>-i</code> <var>NAME</var>. This option can be useful when overriding the identity is not sufficient, e.g. for testing. The default depends on how <code>smcroutectl</code> is configured at build time, see FILES.</dd>
</dl> <h2>OPERATION</h2>
<p>The <var>IIF</var> and <var>OIF</var> arguments in the below <code>smcroutectl</code> commands are the interface names, or interface wildcards of the form <var>eth+</var>, which matches <var>eth0</var>, <var>eth10</var>, etc. Wildcards are available for both inbound and outbound interfaces.</p>
<p>A multicast route is defined by an input interface <var>IIF</var>, the sender's unicast IP address <var>SOURCE</var>, which is optional, the multicast group <var>GROUP</var> and a list of, at least one, output interface <var>OIF [OIF ...]</var>.</p>
<p>Please refer to smcrouted(8) for more details on the operation and how ASM/SSM multicast works.</p> <h2>COMMANDS</h2>
<p>Commands can be abbreviated to the minimum unambiguous prefix; for example, <code>s g</code> for <code>show groups</code>. The following commands are available:</p>
<dl> 
<dt><code>add</code> <var>IIF [SOURCE[/LEN]] GROUP[/LEN] OIF [OIF ...]</var></dt> 
<dd>Add a new multicast route the the kernel MFC, or modify the outbound interfaces (OIF) an existing route. <p>The arguments are, in order: <var>IIF</var> the inbound interface, <var>SOURCE</var> originating IP address (may need to be reachable in the unicast routing table to be allowed by the kernel reverse-path check), <var>GROUP</var> the multicast group address, and <var>OIF</var> [<var>OIF ...</var>] the outbound network interface(s).</p> <p>The interfaces provided as <var>IIF</var> and <var>OIF</var> can be any multicast capable network interface as listed by ‘<code><code>ifconfig</code></code>’ or ‘<code><code>ip link list</code></code>’, including tunnel interfaces and loopback. Provided <code>smcrouted</code> has &quot;enumerated&quot; them. See smcrouted(8), in particular the command line option <code>-N</code>, and the smcroute.conf(5) ‘<code><code>phyint</code></code>’ directive.</p> <p>To add a (*,G) route, either omit the <var>SOURCE</var> argument completely, or set it to <var>0.0.0.0</var> for IPv4, and if you want to specify a range of groups, use the ‘<code>GROUP/LEN</code>’ modifier, e.g. ‘<code>225.0.0.0/24</code>’.</p> </dd> 
<dt><code>remove</code> <var>IIF [SOURCE[/LEN]] GROUP[/LEN] [OIF [OIF ...]]</var></dt> 
<dd>Remove or modify the outbound interfaces of a multicast route in the kernel MFC. <p>When no <var>OIF</var> argument is given, this command removes the entire route. With one or more <var>OIF</var> arguments, each outbound interface listed is removed. Skipping any unmatched or invalid interface names. When no more outbound interfaces exist, the route will have been transformed into a &quot;stop filter&quot;. To remove the route entirely, the command must be given with no <var>OIF</var> arguments.</p> </dd> 
<dt><code>flush</code></dt> 
<dd>Flush dynamic (*,G) multicast routes now. Similar to how <code>-c</code> <var>SEC</var> works in <code>smcrouted</code>, this command initiates an immediate flush of all dynamically installed (*,G) multicast routes. Useful when a topology change has been detected and need to be propagated to <code>smcrouted.</code></dd> 
<dt><code>join</code> <var>IIF [SOURCE[/LEN]] GROUP[/LEN]</var></dt> 
<dd>Join a multicast group, with an optional prefix length, on the given (inbound) interface. The source address is optional, but if given a source specific (SSM) join is performed. Note, joining groups is only ever necessary on the inbound interface, never on the outbound. Unless, two-way routing the same group. <p>Note, as mentioned in smcrouted(8), joining a group to open up traffic in layer-2 network switches is only a workaround to direct multicast towards SMCRoute. When routing lots of traffic it is advised to avoid this mechanism. Instead, use multicast router ports, or similar settings on the switches, or if they support multicast router discovery (MRDISC), see RFC4286.</p> </dd> 
<dt><code>leave</code> <var>IIF [SOURCE[/LEN]] GROUP[/LEN]</var></dt> 
<dd>Leave a multicast group, with optional prefix length, on a given (inbound) interface. As with the join command, above, the source address is optional, but if the group was subscribed to with source it must be unsubscribed with source as well.</dd> 
<dt><code>help [cmd]</code></dt> 
<dd>Print a usage information message.</dd> 
<dt><code>kill</code></dt> 
<dd>Tell a running <code>smcrouted</code> to exit gracefully, same as <var>SIGTERM</var>.</dd> 
<dt><code>reload</code></dt> 
<dd>Tell <code>smcrouted</code> to reload its configuration and activate the changes. Same as <var>SIGHUP</var>. Note, any routes or groups added or removed with <code>smcroutectl</code> will be lost. Only the configuration set in the file smcroute.conf is activated.</dd> 
<dt><code>show [groups|routes]</code></dt> 
<dd>Show joined multicast groups or multicast routes, defaults to show routes. Can be combined with the <code>-d</code> option to get details for each multicast route.</dd> 
<dt><code>version</code></dt> 
<dd>Show program version and support information.</dd>
</dl> <h2>SEE ALSO</h2>
<p>smcrouted(8), smcroute.conf(5)</p> <h2>AUTHORS</h2>
<p>SMCRoute was originally created by Carsten Schill &lt;<a href="mailto:carsten@cschill.de">carsten@cschill.de</a>&gt;. Initial IPv6 support by Todd Hayton &lt;<a href="mailto:todd.hayton@gmail.com">todd.hayton@gmail.com</a>&gt;. Initial FreeBSD support by Micha Lenk &lt;<a href="mailto:micha@debian.org">micha@debian.org</a>&gt;.</p>
<p>SMCRoute is currently maintained by Joachim Wiberg &lt;<a href="mailto:troglobit@gmail.com">troglobit@gmail.com</a>&gt;, and Micha Lenk &lt;<a href="mailto:micha@debian.org">micha@debian.org</a>&gt; at <a href="https://github.com/troglobit/smcroute">GitHub</a>.</p>

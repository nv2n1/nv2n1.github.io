---
title: "dhcpcd(8)"
name: "dhcpcd"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dhcpcd/"
description: "dhcpcd – a DHCP client"
---

<p><code>dhcpcd</code> – a DHCP client</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dhcpcd</code></td> <td>[<code>-146ABbDdEGgHJKLMNPpqTV</code>] [<code>-C</code>, <code>--nohook</code> <var>hook</var>] [<code>-c</code>, <code>--script</code> <var>script</var>] [<code>-e</code>, <code>--env</code> <var>value</var>] [<code>-F</code>, <code>--fqdn</code> <var>FQDN</var>] [<code>-f</code>, <code>--config</code> <var>file</var>] [<code>-h</code>, <code>--hostname</code> <var>hostname</var>] [<code>-I</code>, <code>--clientid</code> <var>clientid</var>] [<code>-i</code>, <code>--vendorclassid</code> <var>vendorclassid</var>] [<code>-j</code>, <code>--logfile</code> <var>logfile</var>] [<code>-l</code>, <code>--leasetime</code> <var>seconds</var>] [<code>-m</code>, <code>--metric</code> <var>metric</var>] [<code>-O</code>, <code>--nooption</code> <var>option</var>] [<code>-o</code>, <code>--option</code> <var>option</var>] [<code>-Q</code>, <code>--require</code> <var>option</var>] [<code>-r</code>, <code>--request</code> <var>address</var>] [<code>-S</code>, <code>--static</code> <var>value</var>] [<code>-s</code>, <code>--inform</code> <var>address</var>[<var>/cidr</var>[<var>/broadcast_address</var>]]] [<code>--inform6</code>] [<code>-t</code>, <code>--timeout</code> <var>seconds</var>] [<code>-u</code>, <code>--userclass</code> <var>class</var>] [<code>-v</code>, <code>--vendor</code> <var>code</var>, <var>value</var>] [<code>-W</code>, <code>--whitelist</code> <var>address</var>[<var>/cidr</var>]] [<code>-w</code>] [<code>--waitip</code>=[4 | 6]] [<code>-y</code>, <code>--reboot</code> <var>seconds</var>] [<code>-X</code>, <code>--blacklist</code> <var>address</var>[<var>/cidr</var>]] [<code>-Z</code>, <code>--denyinterfaces</code> <var>pattern</var>] [<code>-z</code>, <code>--allowinterfaces</code> <var>pattern</var>] [<code>--inactive</code>] [<code>--configure</code>] [<code>--noconfigure</code>] [interface] [...]</td> </tr>
</table><table> <tr> <td><code>dhcpcd</code></td> <td><code>-n</code>, <code>--rebind</code> [interface]</td> </tr>
</table><table> <tr> <td><code>dhcpcd</code></td> <td><code>-k</code>, <code>--release</code> [interface]</td> </tr>
</table><table> <tr> <td><code>dhcpcd</code></td> <td><code>-U</code>, <code>--dumplease</code> [<var>interface</var>]</td> </tr>
</table><table> <tr> <td><code>dhcpcd</code></td> <td><code>--version</code></td> </tr>
</table><table> <tr> <td><code>dhcpcd</code></td> <td><code>-x</code>, <code>--exit</code> [interface]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dhcpcd</code> is an implementation of the DHCP client specified in <code>RFC 2131</code>. <code>dhcpcd</code> gets the host information (IP address, routes, etc) from a DHCP server and configures the network <var>interface</var> of the machine on which it is running. <code>dhcpcd</code> then runs the configuration script which writes DNS information to <a href="/docs/linux/man/8-resolvconf/">resolvconf</a>(8), if available, otherwise directly to /etc/resolv.conf. If the hostname is currently blank, (null) or localhost, or <var>force_hostname</var> is YES or TRUE or 1 then <code>dhcpcd</code> sets the hostname to the one supplied by the DHCP server. <code>dhcpcd</code> then daemonises and waits for the lease renewal time to lapse. It will then attempt to renew its lease and reconfigure if the new lease changes when the lease begins to expire or the DHCP server sends a message to renew early.</p>
<p>If any interface reports a working carrier then <code>dhcpcd</code> will try to obtain a lease before forking to the background, otherwise it will fork right away. This behaviour can be modified with the <code>-b</code>, <code>--background</code> and <code>-w</code>, <code>--waitip</code> options.</p>
<p><code>dhcpcd</code> is also an implementation of the BOOTP client specified in <code>RFC 951</code>.</p>
<p><code>dhcpcd</code> is also an implementation of the IPv6 Router Solicitor as specified in <code>RFC 4861</code> and <code>RFC 6106</code>.</p>
<p><code>dhcpcd</code> is also an implementation of the IPv6 Privacy Extensions to AutoConf as specified in <code>RFC 4941</code>. This feature needs to be enabled in the kernel and <code>dhcpcd</code> will start using it.</p>
<p><code>dhcpcd</code> is also an implementation of the DHCPv6 client as specified in <code>RFC 3315</code>. By default, <code>dhcpcd</code> only starts DHCPv6 when instructed to do so by an IPV6 Router Advertisement. If no Identity Association is configured, then a Non-temporary Address is requested.</p> <h3>Local Link configuration</h3>
<p>If <code>dhcpcd</code> failed to obtain a lease, it probes for a valid IPv4LL address (aka ZeroConf, aka APIPA). Once obtained it restarts the process of looking for a DHCP server to get a proper address.</p>
<p>When using IPv4LL, <code>dhcpcd</code> nearly always succeeds and returns an exit code of 0. In the rare case it fails, it normally means that there is a reverse ARP proxy installed which always defeats IPv4LL probing. To disable this behaviour, you can use the <code>-L</code>, <code>--noipv4ll</code> option.</p> <h3>Multiple interfaces</h3>
<p>If a list of interfaces are given on the command line, then <code>dhcpcd</code> only works with those interfaces, otherwise <code>dhcpcd</code> discovers available Ethernet interfaces that can be configured. When <code>dhcpcd</code> is not limited to one interface on the command line, it is running in Manager mode. The <code>dhcpcd-ui</code> project expects dhcpcd to be running this way.</p>
<p>If a single interface is given then <code>dhcpcd</code> only works for that interface and runs as a separate instance to other <code>dhcpcd</code> processes. The <code>-w</code>, <code>--waitip</code> option is enabled in this instance to maintain compatibility with older versions. Using a single interface, optionally further limited to an address protocol, also affects the <code>-k</code>, <code>-N</code>, <code>-n</code> and <code>-x</code> options, where the same interface and any address protocol will need to be specified, as a lack of an interface will imply Manager mode which this is not. To force starting in Manager mode with only one interface, the <code>-M</code>, <code>--manager</code> option can be used.</p>
<p>Interfaces are preferred by carrier, DHCP lease/IPv4LL and then lowest metric. For systems that support route metrics, each route will be tagged with the metric, otherwise <code>dhcpcd</code> changes the routes to use the interface with the same route and the lowest metric. See options below for controlling which interfaces we allow and deny through the use of patterns.</p>
<p>Non-ethernet interfaces and some virtual ethernet interfaces such as TAP and bridge are ignored by default, as is the FireWire interface. To work with these devices they either need to be specified on the command line, be listed in <code>--allowinterfaces</code> or have an interface directive in /etc/dhcpcd.conf.</p> <h3>Hooking into events</h3>
<p><code>dhcpcd</code> runs /usr/libexec/dhcpcd-run-hooks, or the script specified by the <code>-c</code>, <code>--script</code> option. This script runs each script found in /usr/libexec/dhcpcd-hooks in a lexical order. The default installation supplies the scripts 01-test, 20-resolv.conf and 30-hostname. You can disable each script by using the <code>-C</code>, <code>--nohook</code> option. See dhcpcd-run-hooks(8) for details on how these scripts work. <code>dhcpcd</code> currently ignores the exit code of the script.</p>
<p>More scripts are supplied in /usr/share/dhcpcd/hooks and need to be copied to /usr/libexec/dhcpcd-hooks if you intend to use them. For example, you could install 29-lookup-hostname so that <code>dhcpcd</code> can lookup the hostname of the IP address in DNS if no hostname is given by the lease and one is not already set.</p> <h3>Fine tuning</h3>
<p>You can fine-tune the behaviour of <code>dhcpcd</code> with the following options:</p>
<dl> 
<dt><code>-b</code>, <code>--background</code></dt> 
<dd>Background immediately. This is useful for startup scripts which don't disable link messages for carrier status.</dd> 
<dt><code>-c</code>, <code>--script</code> <var>script</var></dt> 
<dd>Use this <var>script</var> instead of the default /usr/libexec/dhcpcd-run-hooks.</dd> 
<dt><code>-D</code>, <code>--duid</code> [<var>ll</var> | <var>lt</var> | <var>uuid</var> | <var>value</var>]</dt> 
<dd>Use a DHCP Unique Identifier. If persistent storage is available then a DUID-LLT (link local address + time) is generated, otherwise DUID-LL is generated (link local address). The DUID type can be hinted as an optional parameter if the file /var/lib/dhcpcd/duid does not exist. If not <var>ll</var>, <var>lt</var> or <var>uuid</var> then <var>value</var> will be converted from 00:11:22:33 format. This, plus the IAID will be used as the <code>-I</code>, <code>--clientid</code>. The DUID generated will be held in /var/lib/dhcpcd/duid and should not be copied to other hosts. This file also takes precedence over the above rules except for setting a value.</dd> 
<dt><code>-d</code>, <code>--debug</code></dt> 
<dd>Echo debug messages to the stderr and syslog.</dd> 
<dt><code>-E</code>, <code>--lastlease</code></dt> 
<dd>If <code>dhcpcd</code> cannot obtain a lease, then try to use the last lease acquired for the interface.</dd> 
<dt><code>--lastleaseextend</code></dt> 
<dd>Same as the above, but the lease will be retained even if it expires. <code>dhcpcd</code> will give it up if any other host tries to claim it for their own via ARP. This violates RFC 2131, section 3.7, which states the lease should be dropped once it has expired.</dd> 
<dt><code>-e</code>, <code>--env</code> <var>value</var></dt> 
<dd>Push <var>value</var> to the environment for use in dhcpcd-run-hooks(8). For example, you can force the hostname hook to always set the hostname with <code>-e</code> <var>force_hostname=YES</var>.</dd> 
<dt><code>-g</code>, <code>--reconfigure</code></dt> 
<dd><code>dhcpcd</code> will re-apply IP address, routing and run dhcpcd-run-hooks(8) for each interface. This is useful so that a 3rd party such as PPP or VPN can change the routing table and / or DNS, etc and then instruct <code>dhcpcd</code> to put things back afterwards. <code>dhcpcd</code> does not read a new configuration when this happens - you should rebind if you need that functionality.</dd> 
<dt><code>-F</code>, <code>--fqdn</code> <var>fqdn</var></dt> 
<dd>Requests that the DHCP server update DNS using FQDN instead of just a hostname. Valid values for <var>fqdn</var> are disable, none, ptr and both. <code>dhcpcd</code> itself never does any DNS updates. <code>dhcpcd</code> encodes the FQDN hostname as specified in <code>RFC 1035</code>.</dd> 
<dt><code>-f</code>, <code>--config</code> <var>file</var></dt> 
<dd>Specify a config to load instead of /etc/dhcpcd.conf. <code>dhcpcd</code> always processes the config file before any command line options.</dd> 
<dt><code>-h</code>, <code>--hostname</code> <var>hostname</var></dt> 
<dd>Sends <var>hostname</var> to the DHCP server so it can be registered in DNS. If <var>hostname</var> is an empty string then the current system hostname is sent. If <var>hostname</var> is a FQDN (i.e., contains a .) then it will be encoded as such.</dd> 
<dt><code>-I</code>, <code>--clientid</code> <var>clientid</var></dt> 
<dd>Send the <var>clientid</var>. If the string is of the format 01:02:03 then it is encoded as hex. For interfaces whose hardware address is longer than 8 bytes, or if the <var>clientid</var> is an empty string then <code>dhcpcd</code> sends a default <var>clientid</var> of the hardware family and the hardware address.</dd> 
<dt><code>-i</code>, <code>--vendorclassid</code> <var>vendorclassid</var></dt> 
<dd>Override the DHCPv4 <var>vendorclassid</var> field sent. The default is dhcpcd-&lt;version&gt;:&lt;os&gt;:&lt;machine&gt;:&lt;platform&gt;. For example <p>dhcpcd-5.5.6:NetBSD-6.99.5:i386:i386</p> If not set then none is sent. Some badly configured DHCP servers reject unknown vendorclassids. To work around it, try and impersonate Windows by using the MSFT vendorclassid.</dd> 
<dt><code>-j</code>, <code>--logfile</code> <var>logfile</var></dt> 
<dd>Writes to the specified <var>logfile</var>. <code>dhcpcd</code> still writes to <a href="/docs/linux/man/3-syslog/">syslog</a>(3). The <var>logfile</var> is reopened when <code>dhcpcd</code> receives the <code>SIGUSR2</code> signal.</dd> 
<dt><code>-k</code>, <code>--release</code> [<var>interface</var>]</dt> 
<dd>This causes an existing <code>dhcpcd</code> process running on the <var>interface</var> to release its lease and de-configure the <var>interface</var> regardless of the <code>-p</code>, <code>--persistent</code> option. If no <var>interface</var> is specified then this applies to all interfaces in Manager mode. If no interfaces are left running, <code>dhcpcd</code> will exit.</dd> 
<dt><code>-l</code>, <code>--leasetime</code> <var>seconds</var></dt> 
<dd>Request a lease time of <var>seconds</var>. <var>-1</var> represents an infinite lease time. By default <code>dhcpcd</code> does not request any lease time and leaves it in the hands of the DHCP server.</dd> 
<dt><code>-M</code>, <code>--manager</code></dt> 
<dd>Start <code>dhcpcd</code> in Manager mode even if only one interface specified on the command line. See the Multiple Interfaces section above.</dd> 
<dt><code>-m</code>, <code>--metric</code> <var>metric</var></dt> 
<dd>Metrics are used to prefer an interface over another one, lowest wins. <code>dhcpcd</code> will supply a default metric of 1000 + <a href="/docs/linux/man/3-if_nametoindex/">if_nametoindex</a>(3). This will be offset by 2000 for wireless interfaces, with additional offsets of 1000000 for IPv4LL and 2000000 for roaming interfaces.</dd> 
<dt><code>-n</code>, <code>--rebind</code> [<var>interface</var>]</dt> 
<dd>Notifies <code>dhcpcd</code> to reload its configuration and rebind the specified <var>interface</var>. If no <var>interface</var> is specified then this applies to all interfaces in Manager mode. If <code>dhcpcd</code> is not running, then it starts up as normal.</dd> 
<dt><code>-N</code>, <code>--renew</code> [<var>interface</var>]</dt> 
<dd>Notifies <code>dhcpcd</code> to renew existing addresses on the specified <var>interface</var>. If no <var>interface</var> is specified then this applies to all interfaces in Manager mode. If <code>dhcpcd</code> is not running, then it starts up as normal. Unlike the <code>-n</code>, <code>--rebind</code> option above, the configuration for <code>dhcpcd</code> is not reloaded.</dd> 
<dt><code>-o</code>, <code>--option</code> <var>option</var></dt> 
<dd>Request the DHCP <var>option</var> variable for use in /usr/libexec/dhcpcd-run-hooks.</dd> 
<dt><code>-p</code>, <code>--persistent</code></dt> 
<dd><code>dhcpcd</code> de-configures the <var>interface</var> when it exits unless this option is enabled. Sometimes, this isn't desirable if, for example, you have root mounted over NFS or SSH clients connect to this host and they need to be notified of the host shutting down. You can use this option to stop this from happening.</dd> 
<dt><code>-r</code>, <code>--request</code> <var>address</var></dt> 
<dd>Request the <var>address</var> in the DHCP DISCOVER message. There is no guarantee this is the address the DHCP server will actually give. If no <var>address</var> is given then the first address currently assigned to the <var>interface</var> is used.</dd> 
<dt><code>-s</code>, <code>--inform</code> <var>address</var>[<var>/cidr</var>[<var>/broadcast_address</var>]]</dt> 
<dd>Behaves like <code>-r</code>, <code>--request</code> as above, but sends a DHCP INFORM instead of DISCOVER/REQUEST. This does not get a lease as such, just notifies the DHCP server of the <var>address</var> in use. You should also include the optional <var>cidr</var> network number in case the address is not already configured on the interface. <code>dhcpcd</code> remains running and pretends it has an infinite lease. <code>dhcpcd</code> will not de-configure the interface when it exits. If <code>dhcpcd</code> fails to contact a DHCP server then it returns a failure instead of falling back on IPv4LL.</dd> 
<dt><code>--inform6</code></dt> 
<dd>Performs a DHCPv6 Information Request. No address is requested or specified, but all other DHCPv6 options are allowed. This is normally performed automatically when the IPv6 Router Advertises that the client should perform this operation. This option is only needed when <code>dhcpcd</code> is not processing IPv6RA messages and the need for DHCPv6 Information Request exists.</dd> 
<dt><code>-S</code>, <code>--static</code> <var>value</var></dt> 
<dd>Configures a static DHCP <var>value</var>. If you set <code>ip_address</code> then <code>dhcpcd</code> will not attempt to obtain a lease and just use the value for the address with an infinite lease time. <p>Here is an example which configures a static address, routes and DNS.</p> <p>dhcpcd -S ip_address=192.168.0.10/24 \</p> <p>-S routers=192.168.0.1 \</p> <p>-S domain_name_servers=192.168.0.1 \</p> <p>eth0</p> <p>You cannot presently set static DHCPv6 values. Use the <code>-e</code>, <code>--env</code> option instead.</p> </dd> 
<dt><code>-t</code>, <code>--timeout</code> <var>seconds</var></dt> 
<dd>Timeout after <var>seconds</var>, instead of the default 30. On timeout, <code>dhcpcd</code> will exit if the <code>-1</code>, <code>--oneshot</code> option has been given, otherwise it will fork into the background and keep on trying. A setting of 0 <var>seconds</var> causes <code>dhcpcd</code> to wait forever to get a lease.</dd> 
<dt><code>-u</code>, <code>--userclass</code> <var>class</var></dt> 
<dd>Tags the DHCPv4 message with the userclass <var>class</var>. DHCP servers use this to give members of the class DHCP options other than the default, without having to know things like hardware address or hostname.</dd> 
<dt><code>-v</code>, <code>--vendor</code> <var>code</var>,<var>value</var></dt> 
<dd>Add an encapsulated vendor option. <var>code</var> should be between 1 and 254 inclusive. To add a raw vendor string, omit <var>code</var> but keep the comma. Examples. <p>Set the vendor option 01 with an IP address.</p> <p>dhcpcd -v 01,192.168.0.2 eth0</p> Set the vendor option 02 with a hex code. <p>dhcpcd -v 02,01:02:03:04:05 eth0</p> Set the vendor option 03 with an IP address as a string. <p>dhcpcd -v 03,\&quot;192.168.0.2\&quot; eth0</p> Set un-encapsulated vendor option to hello world. <p>dhcpcd -v ,&quot;hello world&quot; eth0</p> </dd> 
<dt><code>--version</code></dt> 
<dd>Display both program version and copyright information. <code>dhcpcd</code> then exits before doing any configuration.</dd> 
<dt><code>-w</code></dt> 
<dd>Wait for an address to be assigned before forking to the background. Does not take an argument, unlike the below option.</dd> 
<dt><code>--waitip</code>=[4 | 6]</dt> 
<dd>Wait for an address to be assigned before forking to the background. 4 means wait for an IPv4 address to be assigned. 6 means wait for an IPv6 address to be assigned. If no argument is given, <code>dhcpcd</code> will wait for any address protocol to be assigned. It is possible to wait for more than one address protocol and <code>dhcpcd</code> will only fork to the background when all waiting conditions are satisfied.</dd> 
<dt><code>-x</code>, <code>--exit</code> [<var>interface</var>]</dt> 
<dd>This will signal an existing <code>dhcpcd</code> process running on the <var>interface</var> to exit. If no <var>interface</var> is specified, then the above is applied to all interfaces in Manager mode. See the <code>-p</code>, <code>--persistent</code> option to control configuration persistence on exit, which is enabled by default in dhcpcd.conf(5). <code>dhcpcd</code> then waits until this process has exited.</dd> 
<dt><code>-y</code>, <code>--reboot</code> <var>seconds</var></dt> 
<dd>Allow <var>reboot</var> seconds before moving to the discover phase if we have an old lease to use. Allow <var>reboot</var> seconds before starting fallback states from the discover phase. IPv4LL is started when the first <var>reboot</var> timeout is reached. The default is 5 seconds. A setting of 0 seconds causes <code>dhcpcd</code> to skip the reboot phase and go straight into discover. This has no effect on DHCPv6 other than skipping the reboot phase.</dd>
</dl> <h3>Restricting behaviour</h3>
<p><code>dhcpcd</code> will try to do as much as it can by default. However, there are sometimes situations where you don't want the things to be configured exactly how the DHCP server wants. Here are some options that deal with turning these bits off.</p>
<p>Note that when <code>dhcpcd</code> is restricted to a single interface then the interface also needs to be specified when asking <code>dhcpcd</code> to exit using the commandline. If the protocol is restricted as well then the protocol needs to be included with the exit instruction.</p>
<dl> 
<dt><code>-1</code>, <code>--oneshot</code></dt> 
<dd>Exit after configuring an interface. Use the <code>-w</code>, <code>--waitip</code> option to specify which protocol(s) to configure before exiting.</dd> 
<dt><code>-4</code>, <code>--ipv4only</code></dt> 
<dd>Configure IPv4 only.</dd> 
<dt><code>-6</code>, <code>--ipv6only</code></dt> 
<dd>Configure IPv6 only.</dd> 
<dt><code>-A</code>, <code>--noarp</code></dt> 
<dd>Don't request or claim the address by ARP. This also disables IPv4LL.</dd> 
<dt><code>-B</code>, <code>--nobackground</code></dt> 
<dd>Don't run in the background when we acquire a lease. This is mainly useful for running under the control of another process, such as a debugger or a network manager.</dd> 
<dt><code>-C</code>, <code>--nohook</code> <var>script</var></dt> 
<dd>Don't run this hook script. Matches full name, or prefixed with 2 numbers optionally ending with .sh. <p>So to stop <code>dhcpcd</code> from touching your DNS settings you would do:-</p> <p>dhcpcd -C resolv.conf eth0</p> </dd> 
<dt><code>-G</code>, <code>--nogateway</code></dt> 
<dd>Don't set any default routes.</dd> 
<dt><code>-H</code>, <code>--xidhwaddr</code></dt> 
<dd>Use the last four bytes of the hardware address as the DHCP xid instead of a randomly generated number.</dd> 
<dt><code>-J</code>, <code>--broadcast</code></dt> 
<dd>Instructs the DHCP server to broadcast replies back to the client. Normally this is only set for non-Ethernet interfaces, such as FireWire and InfiniBand. In most instances, <code>dhcpcd</code> will set this automatically.</dd> 
<dt><code>-K</code>, <code>--nolink</code></dt> 
<dd>Don't receive link messages for carrier status. You should only have to use this with buggy device drivers or running <code>dhcpcd</code> through a network manager.</dd> 
<dt><code>-L</code>, <code>--noipv4ll</code></dt> 
<dd>Don't use IPv4LL (aka APIPA, aka Bonjour, aka ZeroConf).</dd> 
<dt><code>-O</code>, <code>--nooption</code> <var>option</var></dt> 
<dd>Removes the <var>option</var> from the DHCP message before processing.</dd> 
<dt><code>-P</code>, <code>--printpidfile</code></dt> 
<dd>Print the pidfile <code>dhcpcd</code> will use based on command-line arguments to stdout.</dd> 
<dt><code>-Q</code>, <code>--require</code> <var>option</var></dt> 
<dd>Requires the <var>option</var> to be present in all DHCP messages, otherwise the message is ignored. To enforce that <code>dhcpcd</code> only responds to DHCP servers and not BOOTP servers, you can <code>-Q</code> <var>dhcp_message_type</var>.</dd> 
<dt><code>-q</code>, <code>--quiet</code></dt> 
<dd>Quiet <code>dhcpcd</code> on the command line, only warnings and errors will be displayed. If this option is used another time then all console output is disabled. These messages are still logged via <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</dd> 
<dt><code>-T</code>, <code>--test</code></dt> 
<dd>On receipt of DHCP messages just call /usr/libexec/dhcpcd-run-hooks with the reason of TEST which echos the DHCP variables found in the message to the console. The interface configuration isn't touched and neither are any configuration files. The <var>rapid_commit</var> option is not sent in TEST mode so that the server does not lease an address. To test INFORM the interface needs to be configured with the desired address before starting <code>dhcpcd</code>.</dd> 
<dt><code>-U</code>, <code>--dumplease</code> [<var>interface</var>]</dt> 
<dd>Dumps the current lease for the <var>interface</var> to stdout. If no <var>interface</var> is given then all interfaces are dumped. Use the <code>-4</code> or <code>-6</code> flags to specify an address family. If a lease is piped in via standard input then use the special interface named <var>-</var> to dump it. In this case, specifying an address family is mandatory.</dd> 
<dt><code>-V</code>, <code>--variables</code></dt> 
<dd>Display a list of option codes, the associated variable and encoding for use in dhcpcd-run-hooks(8). Variables are prefixed with new_ and old_ unless the option number is -. Variables without an option are part of the DHCP message and cannot be directly requested.</dd> 
<dt><code>-W</code>, <code>--whitelist</code> <var>address</var>[/cidr]</dt> 
<dd>Only accept packets from <var>address</var>[/cidr]. <code>-X</code>, <code>--blacklist</code> is ignored if <code>-W</code>, <code>--whitelist</code> is set.</dd> 
<dt><code>-X</code>, <code>--blacklist</code> <var>address</var>[<var>/cidr</var>]</dt> 
<dd>Ignore all packets from <var>address</var>[<var>/cidr</var>].</dd> 
<dt><code>-Z</code>, <code>--denyinterfaces</code> <var>pattern</var></dt> 
<dd>When discovering interfaces, the interface name must not match <var>pattern</var> which is a space or comma separated list of patterns passed to <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3).</dd> 
<dt><code>-z</code>, <code>--allowinterfaces</code> <var>pattern</var></dt> 
<dd>When discovering interfaces, the interface name must match <var>pattern</var> which is a space or comma separated list of patterns passed to <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3). If the same interface is matched in <code>-Z</code>, <code>--denyinterfaces</code> then it is still denied.</dd> 
<dt><code>--inactive</code></dt> 
<dd>Don't start any interfaces other than those specified on the command line. This allows <code>dhcpcd</code> to be started in Manager mode and then wait for subsequent <code>dhcpcd</code> commands to start each interface as required.</dd> 
<dt><code>--configure</code></dt> 
<dd>Allows <code>dhcpcd</code> to configure the system. This is the default behaviour and sets <code>if_configured=true</code>.</dd> 
<dt><code>--noconfigure</code></dt> 
<dd><code>dhcpcd</code> will not configure the system at all. This is only of use if the <code>--script</code> that <code>dhcpcd</code> calls at each network event configures the system instead. This is different from <code>-T</code>, <code>--test</code> mode in that it's not one shot and the only change to the environment is the addition of <code>if_configured=false</code>.</dd> 
<dt><code>--nodev</code></dt> 
<dd>Don't load any /dev management modules.</dd>
</dl> <h2>3RDPARTY LINK MANAGEMENT</h2>
<p>Some interfaces require configuration by 3rd parties, such as PPP or VPN. When an interface configuration in <code>dhcpcd</code> is marked as STATIC or INFORM without an address then <code>dhcpcd</code> will monitor the interface until an address is added or removed from it and act accordingly. For point to point interfaces (like PPP), a default route to its destination is automatically added to the configuration. If the point to point interface is configured for INFORM, then <code>dhcpcd</code> unicasts INFORM to the destination, otherwise it defaults to STATIC.</p> <h2>NOTES</h2>
<p><code>dhcpcd</code> requires a Berkeley Packet Filter, or BPF device on BSD based systems and a Linux Socket Filter, or LPF device on Linux based systems for all IPv4 configuration.</p>
<p>If restricting <code>dhcpcd</code> to a single interface and optionally address family via the command-line then all further calls to <code>dhcpcd</code> to rebind, reconfigure or exit need to include the same restrictive flags so that <code>dhcpcd</code> knows which process to signal.</p>
<p>Some DHCP servers implement ClientID filtering. If <code>dhcpcd</code> is replacing an in-use DHCP client then you might need to adjust the clientid option <code>dhcpcd</code> sends to match. If using a DUID in place of the ClientID, edit /var/lib/dhcpcd/duid accordingly.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/dhcpcd.conf</dt> 
<dd>Configuration file for dhcpcd. If you always use the same options, put them here.</dd> 
<dt>/usr/libexec/dhcpcd-run-hooks</dt> 
<dd>Bourne shell script that is run to configure or de-configure an interface.</dd> 
<dt>/usr/lib/aarch64-linux-gnu/dhcpcd/dev</dt> 
<dd>Linux /dev management modules.</dd> 
<dt>/usr/libexec/dhcpcd-hooks</dt> 
<dd>A directory containing Bourne shell scripts that are run by the above script. Each script can be disabled by using the <code>-C</code>, <code>--nohook</code> option described above.</dd> 
<dt>/var/lib/dhcpcd/duid</dt> 
<dd>Text file that holds the DUID used to identify the host.</dd> 
<dt>/var/lib/dhcpcd/secret</dt> 
<dd>Text file that holds a secret key known only to the host.</dd> 
<dt>/var/lib/dhcpcd/<var>interface</var><var>-ssid</var>.lease</dt> 
<dd>The actual DHCP message sent by the server. We use this when reading the last lease and use the file's mtime as when it was issued.</dd> 
<dt>/var/lib/dhcpcd/<var>interface</var><var>-ssid</var>.lease6</dt> 
<dd>The actual DHCPv6 message sent by the server. We use this when reading the last lease and use the file's mtime as when it was issued.</dd> 
<dt>/var/lib/dhcpcd/rdm_monotonic</dt> 
<dd>Stores the monotonic counter used in the <var>replay</var> field in Authentication Options.</dd> 
<dt>/run/dhcpcd/pid</dt> 
<dd>Stores the PID of <code>dhcpcd</code> running on all interfaces.</dd> 
<dt>/run/dhcpcd/<var>interface</var>.pid</dt> 
<dd>Stores the PID of <code>dhcpcd</code> running on the <var>interface</var>.</dd> 
<dt>/run/dhcpcd/sock</dt> 
<dd>Control socket to the manager daemon.</dd> 
<dt>/run/dhcpcd/<var>interface</var>.sock</dt> 
<dd>Control socket to per interface daemon.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3), <a href="/docs/linux/man/3-if_nametoindex/">if_nametoindex</a>(3), dhcpcd.conf(5), <a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a>(5), dhcpcd-run-hooks(8), <a href="/docs/linux/man/8-resolvconf/">resolvconf</a>(8)</p> <h2>STANDARDS</h2>
<p>RFC 951, RFC 1534, RFC 2104, RFC 2131, RFC 2132, RFC 2563, RFC 2855, RFC 3004, RFC 3118, RFC 3203, RFC 3315, RFC 3361, RFC 3633, RFC 3396, RFC 3397, RFC 3442, RFC 3495, RFC 3925, RFC 3927, RFC 4039, RFC 4075, RFC 4242, RFC 4361, RFC 4390, RFC 4702, RFC 4074, RFC 4861, RFC 4833, RFC 4941, RFC 5227, RFC 5942, RFC 5969, RFC 6106, RFC 6334, RFC 6355, RFC 6603, RFC 6704, RFC 7217, RFC 7550, RFC 7844.</p> <h2>AUTHORS</h2>
<p>Roy Marples &lt;<a href="mailto:roy@marples.name">roy@marples.name</a>&gt;</p> <h2>BUGS</h2>
<p>Please report them to <a href="https://roy.marples.name/projects/dhcpcd">https://roy.marples.name/projects/dhcpcd</a></p>

---
title: "connmanctl(1)"
name: "connmanctl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-connmanctl/"
description: "connmanctl – Connman CLI"
---

<p>connmanctl – Connman CLI</p> <h2>SYNOPSIS</h2>
<pre><code>connmanctl [state | technologies | enable technology|offline | disable technology|offline | tether technology on|off | tether wifi on|off ssid passphrase freq | services [service] | peers peer | scan technology | connect service|peer | disconnect service|peer | config service option arg... | vpnconnections [connection] | help]</code></pre><h2>DESCRIPTION</h2>
<p>Connmanctl is a Connman command line interface which can be run in two modes: a plain synchronous command input, and an asynchronous interactive shell. To run a specific command the user may enter <b>connmanctl </b><i><b>command </b></i><b>[</b><i><b>options</b></i><b>]</b><i><b></b></i> or just <b>connmanctl</b>, in the latter case an interactive shell will start.</p>
<p>Connmanctl can handle most network connections. It can be used to enable/disable any technology that exists on the system, display a list of services available, connect/disconnect networks, show properties of the system, the technologies, and any individual service, and configure all of the properties. It is also able to monitor changes in the properties of the services, technologies, and the system.</p>
<p>In the interactive shell, all of the same commands can be used. It provides quicker usage when needing to use connmanctl more extensively. In addition, connecting to protected wireless access points for the first time requires interactive shell.</p> <h2>COMMANDS AND OPTIONS</h2>
<dl> 
<dt><b>help</b></dt> 
<dd>Shows the abbreviated help menu in the terminal.</dd> 
<dt><b>state</b></dt> 
<dd>Shows the system properties. Includes the online state of the system, offline mode, and session mode.</dd> 
<dt><b>technologies</b></dt> 
<dd>Shows a list of all technology types existing on the system and their properties. See the properties section of the Technology API for explanations of each property.</dd> 
<dt><b>enable</b><i> technology</i></dt> 
<dd>Enables the given technology type (e.g. ethernet, wifi, 3g, etc.) Turns power on to the technology, but doesn't connect unless there is a service with autoconnect set to True.</dd> 
<dt><b>disable</b><i> technology</i></dt> 
<dd>Disables the given technology type. Turns power off to the technology and disconnects if it is already connected.</dd> 
<dt><b>enable offline</b></dt> 
<dd>Enables offline mode. Disconnects and powers down all technologies system-wide, however each technology can be powered back on individually.</dd> 
<dt><b>disable offline</b></dt> 
<dd>Disables offline mode. Technologies are powered back on according to their individual policies.</dd> 
<dt><b>tether</b><i> technology</i><b> on</b><i> | </i><b>off</b></dt> 
<dd>Enable or disable tethering on <i>technology</i>. Ethernet cannot be tethered by default since tethering it usually breaks local networks. See <b><a href="/docs/linux/man/5-connman-conf/">connman.conf</a></b>(5) for enabling.</dd> 
<dt><b>tether wifi on</b> | <b>off</b> <i>ssid passphrase [freq]</i></dt> 
<dd>Enable or disable wireless tethering, as well set the SSID and passphrase.</dd> 
<dt><b>services</b></dt> 
<dd>Shows a list of all available services. This includes the nearby wifi networks, the wired ethernet connections, bluetooth devices, etc. An asterisk in front of the service indicates that the service has been connected before.</dd> 
<dt><b>services</b><i> service</i></dt> 
<dd>Shows a list of all properties for that service. Only the service path (e.g. wifi_6834534139723_managed_none) is accepted as a parameter.</dd> 
<dt><b>scan</b><i> technology</i></dt> 
<dd>Scans for new services on the given technology.</dd> 
<dt><b>connect</b><i> service</i></dt> 
<dd>Connects to the given service. Some services need a so-called <b>provisioning file</b> in order to connect to them, see <b>connman-service.config</b>(5).</dd> 
<dt><b>disconnect</b><i> service</i></dt> 
<dd>Disconnects from the given service.</dd> 
<dt><b>move-before</b><i> service target-service</i></dt> 
<dd>Prefer connecting to <i>service</i> over <i>target-service</i>.</dd> 
<dt><b>move-after</b><i> service target-service</i></dt> 
<dd>Prefer connecting to <i>target-service</i> over <i>service</i>.</dd> 
<dt><b>config</b><i> service option arg...</i></dt> 
<dd>Configures a writable property of the given service to the value(s) entered after <i>option</i>. See the <b>Config Options</b> subsection for details.</dd> 
<dt><b>monitor</b><i> target</i></dt> 
<dd>Listens for and displays DBus signals sent by Connman. If a currently monitored property changes, the changes will be shown. If no <i>target</i> is specified, all changes will be shown. See the <b>Monitor Options</b> subsection for a summary of parameters.</dd> 
<dt><b>vpnconnections</b></dt> 
<dd>Shows a list of all available vpn connections.</dd> 
<dt><b>vpnconnections</b><i> connection</i></dt> 
<dd>Shows the current properties of <i>connection</i>.</dd>
</dl> <h3>Commands only available in interactive mode:</h3>
<dl> 
<dt><b>agent on</b> | <b>off</b></dt> 
<dd>Enable or disable the wireless agent, used for entering wireless network passphrases. See the <b>EXAMPLE</b> section of this man page for an example of connecting to a wireless access point.</dd> 
<dt><b>vpnagent on</b> | <b>off</b></dt> 
<dd>Enable or disable the vpn agent, used for entering vpn credentials.</dd>
</dl> <h3>Config Options:</h3>
<dl> 
<dt><b><b>autoconnect on</b></b><b> | </b><b><b>off</b></b></dt> 
<dd>Sets the autoconnect property of the service.</dd> 
<dt><b>ipv4 off</b> | <b>dhcp</b> | <b>manual <i>address netmask gateway</i></b></dt> 
<dd>Configures the IPv4 settings for the service. The argument <b>off</b> means that IPv4 won't be used, <b>dhcp</b> means that dhcp will be used to get the settings and <b>manual</b> means that the given arguments will be used as IPv4 settings. <i>address</i>, <i>netmask</i> and <i>gateway</i> must be valid IPv4 addresses. See the <b>EXAMPLE</b> section of this man page for details.</dd> 
<dt><b>ipv6 off</b> | <b>auto</b> | <b>manual <i>address prefixlength gateway</i></b></dt> 
<dd>Configures the IPv6 settings for the service. The argument <b>off</b> means that IPv6 won't be used, <b>auto</b> means that settings will be asked from the network and <b>manual</b> means that the given arguments will be used as IPv6 settings. <i>address</i> and <i>gateway</i> must be valid IPv6 addresses. <i>prefixlength</i> is the length of the prefix in bits. See the <b>EXAMPLE</b> section of this man page for details.</dd> 
<dt><b>nameservers </b><i>dns [...]</i></dt> 
<dd>Set the list of nameservers, separated by spaces.</dd> 
<dt><b>timeservers </b><i>server [...]</i></dt> 
<dd>Set the list of timeservers, separated by spaces.</dd> 
<dt><b>domains </b><i>domain [...]</i></dt> 
<dd>Set the list of search domains, separated by spaces.</dd> 
<dt><b>proxy direct</b> | <b>auto<i> URL</i></b><i> | </i><b><i>manual </i><i>server</i></b><i>[...] [--excludes </i><b><i></i><i>server</i></b><i>[...]]</i></dt> 
<dd>Configures the proxy settings for the service. <b>direct</b> means that no proxy will be used. If using <b>auto</b> without a parameter, the network will be asked for the proxy settings. Otherwise, use <i>URL</i> as an proxy autoconfiguration URL. When set to <b>manual</b>, the first list of servers is used as proxy servers, and the traffic to the second list of servers are excluded from the proxy. The list of excluded servers is optional. See the <b>EXAMPLE</b> section of this man page for details.</dd>
</dl> <h3>Monitor Options:</h3>
<dl> 
<dt><b>services </b>[<b>off</b>]</dt> 
<dd>Listens for changes to services, for example a service getting an IP address.</dd> 
<dt><b>tech </b>[<b>off</b>]</dt> 
<dd>Listens for changes to technologies, for example a technology getting enabled.</dd> 
<dt><b>manager </b>[<b>off</b>]</dt> 
<dd>Listens for the changes to global properties, available technologies, services, and peers.</dd> 
<dt><b>vpnmanager </b>[<b>off</b>]</dt> 
<dd>Listens for added or removed vpn connections.</dd> 
<dt><b>vpnconnection </b>[<b>off</b>]</dt> 
<dd>Listens for the changes to vpn connections, for example connecting to a VPN.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Listing available technologies:</p>
<p> <br/> $ connmanctl technologies</p>
<p>Listing available services:</p>
<p> <br/> $ connmanctl services</p>
<p>Scanning for wireless networks:</p>
<p> <br/> $ connmanctl scan wifi</p>
<p>Using the interactive mode to access a wireless access point:</p>
<p> <br/> $ connmanctl <br/> connmanctl&gt; agent on <br/> Agent registered <br/> connmanctl&gt; connect wifi_100ba9d170fc_666f6f626172_managed_psk <br/> Agent RequestInput wifi_100ba9d170fc_666f6f626172_managed_psk <br/> Passphrase = [ Type=psk, Requirement=mandatory ] <br/> Passphrase? password <br/> Connected wifi_100ba9d170fc_666f6f626172_managed_psk <br/> connmanctl&gt;</p>
<p>Configuring a static IP from the command line:</p>
<p> <br/> $ connmanctl config wifi_100ba9d170fc_666f6f626172_managed_psk ipv4 manual 192.168.1.101 255.255.255.0 192.168.1.1</p>
<p>Changing the IP back to dhcp:</p>
<p> <br/> $ connmanctl config wifi_100ba9d170fc_666f6f626172_managed_psk ipv4 dhcp</p>
<p>Setting a proxy server:</p>
<p> <br/> $ connmanctl config wifi_100ba9d170fc_666f6f626172_managed_psk proxy manual proxy.example.com</p>
<p>Setting multiple proxy servers:</p>
<p> <br/> $ connmanctl config wifi_100ba9d170fc_666f6f626172_managed_psk proxy manual proxy.example.com http://httpproxy.example.com --excludes internal.example.com</p>
<p>Tethering a wireless connection (ssid &quot;SSID&quot;, passphrase &quot;password&quot;):</p>
<p> <br/> $ connmanctl tether wifi on SSID password</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-connman-conf/">connman.conf</a></b>(5),<b> connman-service.config</b>(5),<b></b><b> connman-vpn-provider.config</b>(5),<b> connman</b>(8),<b> connman-vpn</b>(8)</p>

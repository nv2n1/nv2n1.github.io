---
title: "interfaces-wireguard(5)"
name: "interfaces-wireguard"
section: "5"
letter: "i"
url: "/docs/linux/man/5-interfaces-wireguard/"
description: "interfaces-wireguard – Wireguard extensions for the interfaces(5) file format"
---

<p><b>interfaces-wireguard</b> - Wireguard extensions for the <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5) file format</p> <h2>DESCRIPTION</h2>
<p>Wireguard is a comtemporary in-Kernel layer 3 VPN protocol implementation which aims to provide fast and secure tunnels. The following options allow to set up Wireguard VPN tunnels.</p> <h2>WIREGUARD-RELATED OPTIONS</h2>
<p><b>wireguard-config-path</b> <i>path</i></p>
<p>Denotes the absolute <i>path</i> to the Wireguard configuration file. If no path is given, <i>/etc/wireguard/&lt;interface&gt;.conf</i> will be used. In the latter case <i>use wireguard</i> has to be explicitly set to the interface configuration.</p><p>Be aware that the given configuration file will be loaded using <b>wg setconf</b> and not with <b>wg-quick</b>. The file format for both tools isn't compatible so you have to make sure you provide a valid configuration file for the <b>wg</b> tool. If you already have a configuration file for <b>wg-quick</b> you can set up the tunnel manually once and then dump the configuration using <b>wg showconf</b> and save this to <i>path</i>.</p> <h2>EXAMPLES</h2>
<p>A Wireguard VPN tunnel with explicit configuration file specified</p>
 <pre>auto wg-foo
iface wg-foo
	wireguard-config-path /etc/wireguard/foo.conf
	#
	address 192.0.2.23/42
	address 2001:db8::23/64</pre> <p>A Wireguard VPN tunnel with implicit configuration file:</p>
 <pre>auto wg-bar
iface wg-bar
	use wireguard
	#
	address 192.0.2.23/42
	address 2001:db8::23/64</pre> <h2>SEE ALSO</h2>
<p><b>interfaces-wireguard-quick</b>(5)</p> <h2>AUTHORS</h2>
<p>Maximilian Wilhelm &lt;max@sdn.clinic&gt;</p>

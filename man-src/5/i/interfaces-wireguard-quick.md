---
title: "interfaces-wireguard-quick(5)"
name: "interfaces-wireguard-quick"
section: "5"
letter: "i"
url: "/docs/linux/man/5-interfaces-wireguard-quick/"
description: "interfaces-wireguard-quick – wg-quick extensions for the interfaces(5) file format"
---

<p><b>interfaces-wireguard-quick</b> - wg-quick extensions for the <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5) file format</p> <h2>DESCRIPTION</h2>
<p>Wireguard is a comtemporary in-Kernel layer 3 VPN protocol implementation which aims to provide fast and secure tunnels. The wireguard-quick executor allows to set up Wireguard VPN tunnels using wg-quick.</p>
<p>The configuration file used by wg-quick will be named `/etc/wireguard/<i>interface</i>.conf`.</p> <h2>EXAMPLES</h2>
<p>A Wireguard VPN tunnel configured with wg-quick:</p>
 <pre>auto wg-foo
iface wg-foo
        use wireguard-quick</pre> <h2>AUTHORS</h2>
<p>Ariadne Conill &lt;ariadne@dereferenced.org&gt;</p>

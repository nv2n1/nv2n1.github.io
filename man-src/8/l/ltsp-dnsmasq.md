---
title: "ltsp-dnsmasq(8)"
name: "ltsp-dnsmasq"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ltsp-dnsmasq/"
description: "ltsp dnsmasq – configure dnsmasq for LTSP"
---

<p><b>ltsp dnsmasq</b> - configure dnsmasq for LTSP</p>
 <h2>SYNOPSIS</h2>
<pre><code>ltsp [ltsp-options] dnsmasq [-d dns] [-p proxy-dhcp] [-r real-dhcp] [-s dns-server] [-t tftp]</code></pre><h2>DESCRIPTION</h2>
<p>Install /etc/dnsmasq.d/ltsp-dnsmasq.conf, while adjusting the template with the provided parameters.</p>
 <h2>OPTIONS</h2>
<p>See the <b>ltsp(8)</b> man page for <i>ltsp-options</i>.</p>
<dl> 
<dt><b>-d</b>, <b>--dns</b>=<i>0|1</i></dt> 
<dd>Enable or disable the DNS service. Defaults to 0. Enabling the DNS service of dnsmasq allows caching of client requests, custom DNS results, blacklisting etc, and automatically disables DNSStubListener in systemd-resolved on the LTSP server.  </dd> 
<dt><b>-p</b>, <b>--proxy-dhcp</b>=<i>0|1</i></dt> 
<dd>Enable or disable the proxy DHCP service. Defaults to 1. Proxy DHCP means that the LTSP server sends the boot filename, but it leaves the IP leasing to an external DHCP server, for example a router or pfsense or a Windows DHCP server. It's the easiest way to set up LTSP, as it only requires a single NIC with no static IP, no need to rewire switches etc.  </dd> 
<dt><b>-r</b>, <b>--real-dhcp</b>=<i>0|1</i></dt> 
<dd>Enable or disable the real DHCP service. Defaults to 1. In dual NIC setups, you only need to configure the internal NIC to a static IP of 192.168.67.1; LTSP will try to autodetect everything else. The real DHCP service doesn't take effect if your IP isn't 192.168.67.x, so there's no need to disable it in single NIC setups unless you want to run isc-dhcp-server on the LTSP server.  </dd> 
<dt><b>-s</b>, <b>--dns-server</b>=<i>&quot;space separated list&quot;</i></dt> 
<dd>Set the DNS server DHCP option. Defaults to autodetection. Proxy DHCP clients don't receive DHCP options, so it's recommended to use the ltsp.conf DNS_SERVER parameter when autodetection isn't appropriate.  </dd> 
<dt><b>-t</b>, <b>--tftp</b>=<i>0|1</i></dt> 
<dd>Enable or disable the TFTP service. Defaults to 1.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a default dnsmasq configuration, overwriting the old one:</p>

<pre>ltsp dnsmasq
</pre>

<p>A dual NIC setup with the DNS service enabled:</p>

<pre>ltsp dnsmasq -d1 -p0 --dns-server=&quot;0.0.0.0 8.8.8.8 208.67.222.222&quot;
</pre>
 <h2>COPYRIGHT</h2>
<p>Copyright 2019-2022 the LTSP team, see AUTHORS.</p>
 <h2>SEE ALSO</h2>
<p><b>ltsp</b>(8), <b>ltsp.conf</b>(5), <b>ltsp-image</b>(8), <b>ltsp-info</b>(8), <b>ltsp-initrd</b>(8), <b>ltsp-ipxe</b>(8), <b>ltsp-kernel</b>(8), <b>ltsp-nfs</b>(8), <b>ltsp-remoteapps</b>(8)</p>

<p>Online documentation is available on https://ltsp.org</p>

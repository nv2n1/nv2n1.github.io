---
title: "interfaces-vrf(5)"
name: "interfaces-vrf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-interfaces-vrf/"
description: "interfaces-vrf – VRF extensions for the interfaces(5) file format"
---

<p><b>interfaces-vrf</b> - VRF extensions for the <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5) file format</p> <h2>DESCRIPTION</h2>
<p>Linux has support for Virtual Routing and Forwarding (VRF) instances since Kernel &gt;= 4.4. The following options allow to set up VRFs and adding configured interfaces to VRFs.</p>
<p>Note that in the Linux Kernel VRFs are represented as network interfaces, too. See https://www.kernel.org/doc/Documentation/networking/vrf.rst for more details.</p> <h2>VRF-RELATED OPTIONS</h2>
<p><b>vrf-table</b> <i>table id</i></p>
<p>The <i>id</i> of the kernel routing table associated with this VRF interface. This parameter indicates that the interface where it is specified shall be a VRF.</p>
<p><b>vrf</b> <i>vrf interface</i></p>
<p>The <i>vrf</i> the interface should be assigned to. This parameter is specified on regular interfaces which should be within the given <i>vrf</i>.</p> <h2>EXAMPLES</h2>
<p>A VRF interface:</p>
 <pre>auto vrf_external
iface vrf_external
	vrf-table 1023</pre> <p>A regular interface which should be within a VRF:</p>
 <pre>auto eth0
iface eth0
	address 192.2.0.42/24
	address 2001:db8::42/64
	gateway 192.2.0.1
	gateway 2001:db::1
	vrf vrf_external</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip-vrf/">ip-vrf</a></b>(8) <b><a href="/docs/linux/man/8-ip-link/">ip-link</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Maximilian Wilhelm &lt;max@sdn.clinic&gt;</p>

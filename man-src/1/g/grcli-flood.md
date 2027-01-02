---
title: "grcli-flood(1)"
name: "grcli-flood"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli-flood/"
description: "grcli-flood – Flood list management."
---

<p>grcli-flood – Flood list management.</p> <h2>SYNOPSIS</h2>
<p>flood vtep add ADDR vni VNI [vrf VRF]</p><p>Add a VXLAN flood VTEP.</p><p>flood vtep del ADDR vni VNI [vrf VRF]</p><p>Delete a VXLAN flood VTEP.</p><p>flood vtep show [vrf VRF]</p><p>List VXLAN flood VTEPs.</p><h2>OPTIONS</h2>
<p><i>ADDR</i></p>
<p>Remote VTEP IP address.</p>
<p><i>VNI</i></p>
<p>VXLAN Network Identifier (1-16777215).</p>
<p><i>VRF</i></p>
<p>L3 routing domain name.</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1) <b>grcli-address</b>(1) <b>grcli-route</b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>

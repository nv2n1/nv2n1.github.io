---
title: "grcli-dnat44(1)"
name: "grcli-dnat44"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli-dnat44/"
description: "grcli-dnat44 – Static destination NAT44."
---

<p>grcli-dnat44 – Static destination NAT44.</p> <h2>SYNOPSIS</h2>
<p>dnat44 add interface IFACE destination DEST replace REPLACE</p><p>Create a DNAT44 rule.</p><p>dnat44 del interface IFACE destination DEST</p><p>Delete a DNAT44 rule.</p><p>dnat44 show [vrf VRF]</p><p>Display DNAT44 rules.</p><h2>OPTIONS</h2>
<p><i>IFACE</i></p>
<p>Input interface.</p>
<p><i>DEST</i></p>
<p>Destination IPv4 address to match.</p>
<p><i>REPLACE</i></p>
<p>Replace match with this IPv4 address.</p>
<p><i>VRF</i></p>
<p>L3 routing domain name.</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1) <b>grcli-address</b>(1) <b>grcli-interface</b>(1) <b>grcli-route</b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>

---
title: "grcli-address(1)"
name: "grcli-address"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli-address/"
description: "grcli-address – IP addresses."
---

<p>grcli-address – IP addresses.</p> <h2>SYNOPSIS</h2>
<p>address add ADDR iface IFACE</p><p>Add an address to an interface.</p><p>address del ADDR iface IFACE</p><p>Remove an address from an interface.</p><p>address flush (ipv4|ipv6) iface IFACE</p><p>Remove all addresses from an interface.</p><p>address show [(ipv4|ipv6) [iface IFACE]]</p><p>Display interface addresses.</p><h2>OPTIONS</h2>
<p><i>ADDR</i></p>
<p>IP address with prefix length.</p>
<p><i>IFACE</i></p>
<p>Interface name.</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1) <b>grcli-interface</b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>

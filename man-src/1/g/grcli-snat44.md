---
title: "grcli-snat44(1)"
name: "grcli-snat44"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli-snat44/"
description: "grcli-snat44 – Dynamic source NAT44."
---

<p>grcli-snat44 – Dynamic source NAT44.</p> <h2>SYNOPSIS</h2>
<p>snat44 add interface IFACE subnet NET replace REPLACE</p><p>Create a SNAT44 policy.</p><p>snat44 del interface IFACE subnet NET replace REPLACE</p><p>Delete a SNAT44 policy.</p><p>snat44 show</p><p>Display SNAT44 policies.</p><h2>OPTIONS</h2>
<p><i>IFACE</i></p>
<p>Output interface.</p>
<p><i>NET</i></p>
<p>Source address subnet for which to perform source NAT.</p>
<p><i>REPLACE</i></p>
<p>Replace source address with this IPv4 address.</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1) <b>grcli-interface</b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>

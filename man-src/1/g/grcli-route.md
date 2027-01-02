---
title: "grcli-route(1)"
name: "grcli-route"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli-route/"
description: "grcli-route – Routing tables."
---

<p>grcli-route – Routing tables.</p> <h2>SYNOPSIS</h2>
<p>route add DEST via (NH|id ID) [vrf VRF]</p><p>Add a new route.</p><p>route del DEST [vrf VRF]</p><p>Delete a route.</p><p>route get DEST [vrf VRF]</p><p>Get the route associated with a destination IP address.</p><p>route config set default [rib4-routes RIB4_ROUTES] [rib6-routes RIB6_ROUTES]</p><p>Set default maximum number of routes for new VRFs. Default: 65536.</p><p>route config show [(ipv4|ipv6) [vrf VRF]]</p><p>Show FIB configuration and current sizes.</p><p>route show [[vrf VRF] [max MAX] (ipv4|ipv6)]</p><p>Show IP routes.</p><h2>OPTIONS</h2>
<p><i>DEST</i></p>
<p>IP destination address.</p>
<p><i>NH</i></p>
<p>IP next hop address.</p>
<p><i>ID</i></p>
<p>Next hop user ID.</p>
<p><i>VRF</i></p>
<p>L3 routing domain name.</p>
<p><i>RIB4_ROUTES</i></p>
<p>Default max IPv4 routes.</p>
<p><i>RIB6_ROUTES</i></p>
<p>Default max IPv6 routes.</p>
<p><i>MAX</i></p>
<p>Max. number of routes to display (default 1000, use 0 for unlimited).</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1) <b>grcli-address</b>(1) <b>grcli-nexthop</b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>

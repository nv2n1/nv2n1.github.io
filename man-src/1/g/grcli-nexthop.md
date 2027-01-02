---
title: "grcli-nexthop(1)"
name: "grcli-nexthop"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli-nexthop/"
description: "grcli-nexthop – Nexthops."
---

<p>grcli-nexthop – Nexthops.</p> <h2>SYNOPSIS</h2>
<p>nexthop add srv6 seglist SEGLIST+ [[src SRC] [vrf VRF] [id ID] [encap (h.encaps|h.encaps.red)]]</p><p>Add SRv6 encap nexthop.</p><p>nexthop add srv6-local behavior (end [[block-bits BLOCK_BITS] [csid-bits CSID_BITS] [flavor [[usd next-csid psp]]]]|end.x nexthop ADDR iface IFACE [[block-bits BLOCK_BITS] [csid-bits CSID_BITS] [flavor [[usd next-csid psp]]]]|end.t [[block-bits BLOCK_BITS] [csid-bits CSID_BITS] [flavor [[usd next-csid psp]]]] table TABLE|(end.dt6|end.dt46|end.dt4) [table TABLE]) [[id ID] [vrf VRF]]</p><p>Create a new local endpoint.</p><p>nexthop add l3 iface IFACE [[address IP] [mac MAC] remote [id ID]]</p><p>Add a new L3 nexthop.</p><p>nexthop add (blackhole|reject) [[id ID] [vrf VRF]]</p><p>Add a new blackhole nexthop.</p><p>nexthop add group [id ID] member NHID [weight WEIGHT]+</p><p>Add a new nexthop group.</p><p>nexthop config set [lifetime LIFE] [unreachable UNREACH] [held-packets HELD] [ucast-probes UCAST] [bcast-probes BCAST] [max MAX]</p><p>Change the nexthop configuration.</p><p>nexthop config show</p><p>Show the current nexthop configuration.</p><p>nexthop del ID</p><p>Delete a next hop.</p><pre><code>nexthop flush origin (learn|static)</code></pre><p>Flush all nexthops with the given origin.</p><pre><code>nexthop show ([id ID]|[[type TYPE] internal [max MAX] [vrf VRF]])</code></pre><p>Show next hops, or a single next hop by ID.</p><h2>OPTIONS</h2>
<p><i>SEGLIST</i></p>
<p>Next SID to visit.</p>
<p><i>SRC</i></p>
<p>Encap source address.</p>
<p><i>VRF</i></p>
<p>L3 routing domain name.</p>
<p><i>ID</i></p>
<p>Nexthop ID.</p>
<p><i>BLOCK_BITS</i></p>
<p>Locator-block length in bits.</p>
<p><i>CSID_BITS</i></p>
<p>Compressed SID length in bits.</p>
<p><i>ADDR</i></p>
<p>L3 nexthop IPv6 address.</p>
<p><i>IFACE</i></p>
<p>Output interface.</p>
<p><i>TABLE</i></p>
<p>L3 routing domain name.</p>
<p><i>IP</i></p>
<p>IPv4/6 address.</p>
<p><i>MAC</i></p>
<p>Ethernet address.</p>
<p><i>LIFE</i></p>
<p>Reachable next hop lifetime in seconds after last probe reply received before it is marked as STALE.</p>
<p><i>UNREACH</i></p>
<p>Duration in seconds after last unreplied probe was sent before it is destroyed.</p>
<p><i>HELD</i></p>
<p>Max number of packets to hold per next hop waiting for resolution.</p>
<p><i>UCAST</i></p>
<p>Max number of unicast probes to send after lifetime has expired.</p>
<p><i>BCAST</i></p>
<p>Max number of multicast/broadcast probes to send after unicast probes failed.</p>
<p><i>MAX</i></p>
<p>Max. number of nexthops to display (default 1000, use 0 for unlimited).</p>
<p><i>TYPE</i></p>
<p>Nexthop type (default all).</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1) <b>grcli-address</b>(1) <b>grcli-interface</b>(1) <b>grcli-route</b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>

---
title: "probe::netfilter.bridge.forward(3)"
name: "probe-netfilter-bridge-forward"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-netfilter-bridge-forward/"
description: "probe::netfilter.bridge.forward – Called on an incoming bridging packet destined for some other computer"
---

<p>probe::netfilter.bridge.forward – Called on an incoming bridging packet destined for some other computer</p> <h2>SYNOPSIS</h2>
<pre><code>netfilter.bridge.forward </code></pre><h2>VALUES</h2>
<p><i>data_str</i></p>
<p>A string representing the packet buffer contents</p>
<p><i>br_vid</i></p>
<p>Protocol version identifier</p>
<p><i>br_poid</i></p>
<p>Port identifier</p>
<p><i>br_cost</i></p>
<p>Total cost from transmitting bridge to root</p>
<p><i>nf_accept</i></p>
<p>Constant used to signify an 'accept' verdict</p>
<p><i>br_type</i></p>
<p>BPDU type</p>
<p><i>nf_queue</i></p>
<p>Constant used to signify a 'queue' verdict</p>
<p><i>llcpdu</i></p>
<p>Address of LLC Protocol Data Unit</p>
<p><i>br_max</i></p>
<p>Max age in 1/256 secs</p>
<p><i>pf</i></p>
<p>Protocol family -- always “bridge”</p>
<p><i>nf_stop</i></p>
<p>Constant used to signify a 'stop' verdict</p>
<p><i>nf_drop</i></p>
<p>Constant used to signify a 'drop' verdict</p>
<p><i>br_flags</i></p>
<p>BPDU flags</p>
<p><i>br_htime</i></p>
<p>Hello time in 1/256 secs</p>
<p><i>br_rid</i></p>
<p>Identity of root bridge</p>
<p><i>br_bid</i></p>
<p>Identity of bridge</p>
<p><i>br_prid</i></p>
<p>Protocol identifier</p>
<p><i>outdev_name</i></p>
<p>Name of network device packet will be routed to (if known)</p>
<p><i>br_fd</i></p>
<p>Forward delay in 1/256 secs</p>
<p><i>data_hex</i></p>
<p>A hexadecimal string representing the packet buffer contents</p>
<p><i>brhdr</i></p>
<p>Address of bridge header</p>
<p><i>br_mac</i></p>
<p>Bridge MAC address</p>
<p><i>outdev</i></p>
<p>Address of net_device representing output device, 0 if unknown</p>
<p><i>protocol</i></p>
<p>Packet protocol</p>
<p><i>br_msg</i></p>
<p>Message age in 1/256 secs</p>
<p><i>indev_name</i></p>
<p>Name of network device packet was received on (if known)</p>
<p><i>br_rmac</i></p>
<p>Root bridge MAC address</p>
<p><i>nf_stolen</i></p>
<p>Constant used to signify a 'stolen' verdict</p>
<p><i>llcproto_stp</i></p>
<p>Constant used to signify Bridge Spanning Tree Protocol packet</p>
<p><i>nf_repeat</i></p>
<p>Constant used to signify a 'repeat' verdict</p>
<p><i>indev</i></p>
<p>Address of net_device representing input device, 0 if unknown</p>
<p><i>length</i></p>
<p>The length of the packet buffer contents, in bytes</p> <h2>SEE ALSO0</h2>
<p><i>tapset::netfilter</i>(3stap)</p>

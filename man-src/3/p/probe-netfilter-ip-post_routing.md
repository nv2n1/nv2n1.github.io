---
title: "probe::netfilter.ip.post_routing(3)"
name: "probe-netfilter-ip-post_routing"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-netfilter-ip-post_routing/"
description: "probe::netfilter.ip.post_routing – Called immediately before an outgoing IP packet leaves the computer"
---

<p>probe::netfilter.ip.post_routing – Called immediately before an outgoing IP packet leaves the computer</p> <h2>SYNOPSIS</h2>
<pre><code>netfilter.ip.post_routing </code></pre><h2>VALUES</h2>
<p><i>rst</i></p>
<p>TCP RST flag (if protocol is TCP; ipv4 only)</p>
<p><i>dport</i></p>
<p>TCP or UDP destination port (ipv4 only)</p>
<p><i>data_str</i></p>
<p>A string representing the packet buffer contents</p>
<p><i>ipproto_udp</i></p>
<p>Constant used to signify that the packet protocol is UDP</p>
<p><i>nf_queue</i></p>
<p>Constant used to signify a 'queue' verdict</p>
<p><i>daddr</i></p>
<p>A string representing the destination IP address</p>
<p><i>nf_accept</i></p>
<p>Constant used to signify an 'accept' verdict</p>
<p><i>nf_stop</i></p>
<p>Constant used to signify a 'stop' verdict</p>
<p><i>pf</i></p>
<p>Protocol family -- either “ipv4” or “ipv6”</p>
<p><i>nf_drop</i></p>
<p>Constant used to signify a 'drop' verdict</p>
<p><i>family</i></p>
<p>IP address family</p>
<p><i>ipproto_tcp</i></p>
<p>Constant used to signify that the packet protocol is TCP</p>
<p><i>data_hex</i></p>
<p>A hexadecimal string representing the packet buffer contents</p>
<p><i>outdev_name</i></p>
<p>Name of network device packet will be routed to (if known)</p>
<p><i>saddr</i></p>
<p>A string representing the source IP address</p>
<p><i>protocol</i></p>
<p>Packet protocol from driver (ipv4 only)</p>
<p><i>ack</i></p>
<p>TCP ACK flag (if protocol is TCP; ipv4 only)</p>
<p><i>fin</i></p>
<p>TCP FIN flag (if protocol is TCP; ipv4 only)</p>
<p><i>indev_name</i></p>
<p>Name of network device packet was received on (if known)</p>
<p><i>urg</i></p>
<p>TCP URG flag (if protocol is TCP; ipv4 only)</p>
<p><i>outdev</i></p>
<p>Address of net_device representing output device, 0 if unknown</p>
<p><i>length</i></p>
<p>The length of the packet buffer contents, in bytes</p>
<p><i>nf_repeat</i></p>
<p>Constant used to signify a 'repeat' verdict</p>
<p><i>indev</i></p>
<p>Address of net_device representing input device, 0 if unknown</p>
<p><i>nf_stolen</i></p>
<p>Constant used to signify a 'stolen' verdict</p>
<p><i>iphdr</i></p>
<p>Address of IP header</p>
<p><i>psh</i></p>
<p>TCP PSH flag (if protocol is TCP; ipv4 only)</p>
<p><i>syn</i></p>
<p>TCP SYN flag (if protocol is TCP; ipv4 only)</p>
<p><i>sport</i></p>
<p>TCP or UDP source port (ipv4 only)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::netfilter</i>(3stap)</p>

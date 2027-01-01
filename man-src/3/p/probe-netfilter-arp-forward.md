---
title: "probe::netfilter.arp.forward(3)"
name: "probe-netfilter-arp-forward"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-netfilter-arp-forward/"
description: "probe::netfilter.arp.forward – - Called for each ARP packet to be forwarded"
---

<p>probe::netfilter.arp.forward – - Called for each ARP packet to be forwarded</p> <h2>SYNOPSIS</h2>
<pre><code>netfilter.arp.forward </code></pre><h2>VALUES</h2>
<p><i>ar_tip</i></p>
<p>Ethernet+IP only (ar_pro==0x800): target IP address</p>
<p><i>ar_pro</i></p>
<p>Format of protocol address</p>
<p><i>data_str</i></p>
<p>A string representing the packet buffer contents</p>
<p><i>ar_data</i></p>
<p>Address of ARP packet data region (after the header)</p>
<p><i>nf_queue</i></p>
<p>Constant used to signify a 'queue' verdict</p>
<p><i>ar_op</i></p>
<p>ARP opcode (command)</p>
<p><i>nf_accept</i></p>
<p>Constant used to signify an 'accept' verdict</p>
<p><i>pf</i></p>
<p>Protocol family -- always “arp”</p>
<p><i>nf_stop</i></p>
<p>Constant used to signify a 'stop' verdict</p>
<p><i>nf_drop</i></p>
<p>Constant used to signify a 'drop' verdict</p>
<p><i>ar_tha</i></p>
<p>Ethernet+IP only (ar_pro==0x800): target hardware (MAC) address</p>
<p><i>arphdr</i></p>
<p>Address of ARP header</p>
<p><i>ar_sip</i></p>
<p>Ethernet+IP only (ar_pro==0x800): source IP address</p>
<p><i>data_hex</i></p>
<p>A hexadecimal string representing the packet buffer contents</p>
<p><i>ar_hrd</i></p>
<p>Format of hardware address</p>
<p><i>ar_pln</i></p>
<p>Length of protocol address</p>
<p><i>outdev_name</i></p>
<p>Name of network device packet will be routed to (if known)</p>
<p><i>ar_hln</i></p>
<p>Length of hardware address</p>
<p><i>indev_name</i></p>
<p>Name of network device packet was received on (if known)</p>
<p><i>outdev</i></p>
<p>Address of net_device representing output device, 0 if unknown</p>
<p><i>ar_sha</i></p>
<p>Ethernet+IP only (ar_pro==0x800): source hardware (MAC) address</p>
<p><i>nf_repeat</i></p>
<p>Constant used to signify a 'repeat' verdict</p>
<p><i>length</i></p>
<p>The length of the packet buffer contents, in bytes</p>
<p><i>indev</i></p>
<p>Address of net_device representing input device, 0 if unknown</p>
<p><i>nf_stolen</i></p>
<p>Constant used to signify a 'stolen' verdict</p> <h2>SEE ALSO0</h2>
<p><i>tapset::netfilter</i>(3stap)</p>

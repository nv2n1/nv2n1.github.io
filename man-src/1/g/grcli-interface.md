---
title: "grcli-interface(1)"
name: "grcli-interface"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli-interface/"
description: "grcli-interface – Interfaces."
---

<p>grcli-interface – Interfaces.</p> <h2>SYNOPSIS</h2>
<p>interface add vxlan NAME vni VNI local LOCAL [[mac MAC] [dst_port DST_PORT] (up|down) [promisc (on|off)] [neigh_snoop (on|off)] [mtu MTU] ([vrf VRF]|[domain DOMAIN]) [description DESCR] [encap_vrf ENCAP_VRF]]</p><p>Create a new VXLAN tunnel interface.</p><p>interface add bridge NAME [[promisc (on|off)] [neigh_snoop (on|off)] [mtu MTU] ([vrf VRF]|[domain DOMAIN]) [description DESCR] [ageing_time AGE] [mac MAC] [flood (on|off)] [learn (on|off)] [neigh_suppress (on|off)] (up|down)]</p><p>Create a new bridge interface.</p><p>interface add ipip NAME local LOCAL remote REMOTE [[promisc (on|off)] [neigh_snoop (on|off)] [mtu MTU] ([vrf VRF]|[domain DOMAIN]) [description DESCR] (up|down)]</p><p>Create a new IPIP tunnel interface.</p><p>interface add vlan NAME parent PARENT vlan_id VLAN [[promisc (on|off)] [neigh_snoop (on|off)] [mtu MTU] ([vrf VRF]|[domain DOMAIN]) [description DESCR] [mac MAC] (up|down)]</p><p>Create a new VLAN sub interface.</p><p>interface add port NAME devargs DEVARGS [[promisc (on|off)] [neigh_snoop (on|off)] [mtu MTU] ([vrf VRF]|[domain DOMAIN]) [description DESCR] [mac MAC] [rxqs N_RXQ] [qsize Q_SIZE] (up|down)]</p><p>Create a new port.</p><p>interface add vrf NAME [[fib4-tbl8 FIB4_TBL8] [rib6-routes RIB6_ROUTES] [fib6-tbl8 FIB6_TBL8] [mac MAC] [description DESCR] [rib4-routes RIB4_ROUTES]]</p><p>Create a new VRF.</p><p>interface add bond NAME mode (active-backup|lacp) [[promisc (on|off)] [neigh_snoop (on|off)] [mtu MTU] ([vrf VRF]|[domain DOMAIN]) [description DESCR] [balance (rss|l2|l3+l4)] [mac MAC] (up|down)]</p><p>Create a new bond interface.</p><p>interface set vxlan NAME [vni VNI] [local LOCAL] [encap_vrf ENCAP_VRF] [mac MAC] [dst_port DST_PORT] (up|down) [promisc (on|off)] [neigh_snoop (on|off)] [mtu MTU] ([vrf VRF]|[domain DOMAIN]) [description DESCR] [name NEW_NAME]</p><p>Modify VXLAN parameters.</p><p>interface set bridge NAME (up|down) [promisc (on|off)] [neigh_snoop (on|off)] [mtu MTU] ([vrf VRF]|[domain DOMAIN]) [description DESCR] [ageing_time AGE] [mac MAC] [flood (on|off)] [learn (on|off)] [neigh_suppress (on|off)] [name NEW_NAME]</p><p>Modify bridge parameters.</p><p>interface set ipip NAME [local LOCAL] [remote REMOTE] (up|down) [promisc (on|off)] [neigh_snoop (on|off)] [mtu MTU] ([vrf VRF]|[domain DOMAIN]) [description DESCR] [name NEW_NAME]</p><p>Modify ipip parameters.</p><p>interface set vlan NAME [parent PARENT] [vlan_id VLAN] (up|down) [promisc (on|off)] [neigh_snoop (on|off)] [mtu MTU] ([vrf VRF]|[domain DOMAIN]) [description DESCR] [mac MAC] [name NEW_NAME]</p><p>Modify VLAN parameters.</p><p>interface set port NAME (up|down) [promisc (on|off)] [neigh_snoop (on|off)] [mtu MTU] ([vrf VRF]|[domain DOMAIN]) [description DESCR] [mac MAC] [rxqs N_RXQ] [qsize Q_SIZE] [name NEW_NAME]</p><p>Modify port parameters.</p><p>interface set vrf NAME [rib4-routes RIB4_ROUTES] [fib4-tbl8 FIB4_TBL8] [rib6-routes RIB6_ROUTES] [fib6-tbl8 FIB6_TBL8] [mac MAC] [description DESCR] [name NEW_NAME]</p><p>Reconfigure a VRF.</p><p>interface set bond NAME [primary PRIMARY] [mode (active-backup|lacp)] (up|down) [promisc (on|off)] [neigh_snoop (on|off)] [mtu MTU] ([vrf VRF]|[domain DOMAIN]) [description DESCR] [balance (rss|l2|l3+l4)] [mac MAC] [name NEW_NAME]</p><p>Modify bond parameters.</p><p>interface del NAME</p><p>Delete an existing interface.</p><p>interface stats</p><p>Show interface counters.</p><p>interface rates</p><p>Show interface counter rates.</p><pre><code>interface show ([name NAME]|[type TYPE])</code></pre><p>Show interface details.</p><h2>OPTIONS</h2>
<p><i>NAME</i></p>
<p>Show only this interface.</p>
<p><i>VNI</i></p>
<p>VXLAN Network Identifier (1-16777215).</p>
<p><i>LOCAL</i></p>
<p>Local tunnel endpoint address.</p>
<p><i>MAC</i></p>
<p>Set the bond MAC address.</p>
<p><i>DST_PORT</i></p>
<p>UDP destination port (default 4789).</p>
<p><i>MTU</i></p>
<p>Maximum transmission unit size.</p>
<p><i>VRF</i></p>
<p>L3 addressing/routing domain name.</p>
<p><i>DOMAIN</i></p>
<p>Link domain interface.</p>
<p><i>DESCR</i></p>
<p>Interface description.</p>
<p><i>ENCAP_VRF</i></p>
<p>L3 routing domain name for encap addresses.</p>
<p><i>AGE</i></p>
<p>Expiration time for learned MAC addresses.</p>
<p><i>REMOTE</i></p>
<p>Remote tunnel endpoint address.</p>
<p><i>PARENT</i></p>
<p>Parent port interface.</p>
<p><i>VLAN</i></p>
<p>VLAN ID.</p>
<p><i>DEVARGS</i></p>
<p>DPDK device args.</p>
<p><i>N_RXQ</i></p>
<p>Number of Rx queues.</p>
<p><i>Q_SIZE</i></p>
<p>Rx/Tx queues size.</p>
<p><i>FIB4_TBL8</i></p>
<p>IPv4 TBL8 groups.</p>
<p><i>RIB6_ROUTES</i></p>
<p>Max IPv6 routes.</p>
<p><i>FIB6_TBL8</i></p>
<p>IPv6 TBL8 groups.</p>
<p><i>RIB4_ROUTES</i></p>
<p>Max IPv4 routes.</p>
<p><i>NEW_NAME</i></p>
<p>New interface name.</p>
<p><i>PRIMARY</i></p>
<p>Primary member.</p>
<p><i>TYPE</i></p>
<p>Show only this type of interface.</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1) <b>grcli-route</b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>

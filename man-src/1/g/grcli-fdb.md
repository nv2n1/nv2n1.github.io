---
title: "grcli-fdb(1)"
name: "grcli-fdb"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli-fdb/"
description: "grcli-fdb – Forwarding database."
---

<p>grcli-fdb – Forwarding database.</p> <h2>SYNOPSIS</h2>
<p>fdb add MAC iface IFACE [vlan VLAN]</p><p>Add a static FDB entry.</p><p>fdb del bridge BRIDGE MAC [vlan VLAN]</p><p>Delete an FDB entry.</p><p>fdb flush [[iface IFACE] [mac MAC] all [bridge BRIDGE]]</p><p>Flush dynamic FDB entries.</p><p>fdb config set max MAX</p><p>Change the FDB configuration.</p><p>fdb config show</p><p>Show the current FDB configuration.</p><p>fdb show [[iface IFACE] (learn|extern|static) [bridge BRIDGE]]</p><p>Show FDB entries.</p><h2>OPTIONS</h2>
<p><i>MAC</i></p>
<p>Flush only entries matching this MAC address.</p>
<p><i>IFACE</i></p>
<p>Show only entries on this interface.</p>
<p><i>VLAN</i></p>
<p>VLAN ID.</p>
<p><i>BRIDGE</i></p>
<p>Show only entries on this bridge.</p>
<p><i>MAX</i></p>
<p>Maximum number of FDB entries.</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1) <b>grcli-interface</b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>

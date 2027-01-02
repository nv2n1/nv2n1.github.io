---
title: "grcli-affinity(1)"
name: "grcli-affinity"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli-affinity/"
description: "grcli-affinity – CPU and physical queue affinity."
---

<p>grcli-affinity – CPU and physical queue affinity.</p> <h2>SYNOPSIS</h2>
<p>affinity cpus set [control CONTROL] [datapath DATAPATH]</p><p>Change the CPU affinity lists.</p><p>affinity cpus show</p><p>Display CPU affinity lists.</p><p>affinity qmap set NAME rxq RXQ cpu CPU</p><p>Set DPDK port queue affinity.</p><p>affinity qmap show</p><p>Display DPDK port RXQ affinity.</p><h2>OPTIONS</h2>
<p><i>CONTROL</i></p>
<p>CPUs reserved for control plane threads.</p>
<p><i>DATAPATH</i></p>
<p>CPUs reserved for datapath worker threads.</p>
<p><i>NAME</i></p>
<p>Interface name.</p>
<p><i>RXQ</i></p>
<p>RX queue ID.</p>
<p><i>CPU</i></p>
<p>Worker CPU ID.</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1) <b>grcli-interface</b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>

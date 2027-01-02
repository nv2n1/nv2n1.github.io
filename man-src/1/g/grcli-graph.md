---
title: "grcli-graph(1)"
name: "grcli-graph"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli-graph/"
description: "grcli-graph – Packet processing graph"
---

<p>grcli-graph – Packet processing graph</p> <h2>SYNOPSIS</h2>
<p>graph config set [vector-max VECTOR] [rx-burst-max BURST]</p><p>Configure maximum burst sizes of the packet processing graph.</p><p>graph config show</p><p>Show the current maximum burst sizes of the packet processing graph.</p><p>graph show [layers compact (brief|full)]</p><p>Show packet processing graph info.</p><h2>OPTIONS</h2>
<p><i>VECTOR</i></p>
<p>Maximum size of graph vectors.</p>
<p><i>BURST</i></p>
<p>Maximum size of RX queue burst.</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>

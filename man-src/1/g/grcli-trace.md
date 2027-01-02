---
title: "grcli-trace(1)"
name: "grcli-trace"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli-trace/"
description: "grcli-trace – Packet tracing."
---

<p>grcli-trace – Packet tracing.</p> <h2>SYNOPSIS</h2>
<pre><code>trace enable (all|iface NAME)</code></pre><p>Enable packet tracing for all or specified interface.</p><pre><code>trace disable (all|iface NAME)</code></pre><p>Disable packet tracing for all or specified interface.</p><p>trace show [count COUNT]</p><p>Show captured packets in the trace buffer.</p><p>trace clear</p><p>Clear packet tracing buffer.</p><h2>OPTIONS</h2>
<p><i>NAME</i></p>
<p>Interface name.</p>
<p><i>COUNT</i></p>
<p>Maximum number of packets to show (default 10).</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1) <b>grcli-interface</b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>

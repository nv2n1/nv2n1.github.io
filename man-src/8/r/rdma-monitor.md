---
title: "rdma-monitor(8)"
name: "rdma-monitor"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rdma-monitor/"
description: "rdma-monitor – RDMA events monitoring"
---

<p>rdma-monitor – RDMA events monitoring</p> <h2>SYNOPSIS</h2>
<p>rdma [ OPTIONS ] monitor { help }</p><p>OPTIONS := { -V[ersion] }</p><p>rdma monitor</p><p>rdma monitor help</p><h2>DESCRIPTION</h2> <h3>rdma monitor - monitor RDMA device events</h3>
<p>This utility can monitor RDMA device events on all RDMA devices.</p>

<p><b>rdma</b> opens an RDMA Netlink socket, listens on it and dumps the event info.</p>
<p>The event types supported are RDMA device registration/unregistration and net device attachment/detachment.</p>
 <h2>EXAMPLES</h2>
<p>rdma monitor</p>
<p>Listen for events of all RDMA devices.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rdma/">rdma</a></b>(8), <b><a href="/docs/linux/man/8-rdma-link/">rdma-link</a></b>(8), <b><a href="/docs/linux/man/8-rdma-resource/">rdma-resource</a></b>(8), <b><a href="/docs/linux/man/8-rdma-system/">rdma-system</a></b>(8), <b><a href="/docs/linux/man/8-rdma-statistic/">rdma-statistic</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Chiara Meiohas &lt;cmeiohas@nvidia.com&gt;</p>

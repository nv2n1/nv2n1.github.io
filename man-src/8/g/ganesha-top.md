---
title: "ganesha-top(8)"
name: "ganesha-top"
section: "8"
letter: "g"
url: "/docs/linux/man/8-ganesha-top/"
description: "ganesha-top – A tool for the information monitoring like top"
---

<p>ganesha-top – A tool for the information monitoring like top</p> <h2>SYNOPSIS</h2>
<pre><code>ganesha-top [--help] [--interval INTERVAL]</code></pre><h2>DESCRIPTION</h2>
<p>This tool allows the administrator to monitor the system and NFS-Ganesha status. In the header block, there are pieces of information like memory usage (including RSIZE/VSIZE/SWAP), CPU usage, number of Exports, Clients, and operations of NFS-Ganesha. Also included is the cache (MDCache) information.</p>
<p>This tool can also display the detail about Exports, Clients, and all NFSv4 OPs. For the administrator, that can help analyze the system status by OPs, latency, and other information.</p> <h2>OPTIONS</h2>
<p><b>--interval</b></p>
<p>Specify the update interval, the default value is 5 seconds.</p>

---
title: "rdmaucma-bpfcc(8)"
name: "rdmaucma-bpfcc"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rdmaucma-bpfcc/"
description: "rdmaucma – Trace RDMA Userspace Connection Manager Access Event. For Linux, uses BCC, eBPF."
---

<p>rdmaucma – Trace RDMA Userspace Connection Manager Access Event. For Linux, uses BCC, eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>rdmaucma [-h] [-D]</code></pre><h2>DESCRIPTION</h2>
<p>This program traces RDMA UCMA(Userspace Connection Manager Access) events, This can be useful to analyze issues on RDMA CM.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-D</dt> 
<dd>Show debug infomation of bpf text.</dd>
</dl> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>zhenwei pi</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-rdma/">rdma</a>(8)</p>

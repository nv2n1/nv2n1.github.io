---
title: "virtiostat-bpfcc(8)"
name: "virtiostat-bpfcc"
section: "8"
letter: "v"
url: "/docs/linux/man/8-virtiostat-bpfcc/"
description: "virtiostat – Trace VIRTIO devices input/output statistics. Uses Linux eBPF/bcc."
---

<p>virtiostat – Trace VIRTIO devices input/output statistics. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>virtiostat [-h] [-T] [-D] [-d DRIVER] [-n DEVNAME] [INTERVAL] [COUNT]</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces VIRTIO devices input/output statistics. It works in lower layer of VIRTIO base driver, so it could trace all the devices of VIRTIO family. For example, we can't get IO statistics of 9p-fs in a guest virtual machine by iostat command, but we can analyze IO statistics by virtiostat. The outputing result shows In/Out SGs(scatter list operation) to represent positive correlation IOPS, and In/Out BW to represent throughput.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-T</dt> 
<dd>Include a time column on output (HH:MM:SS).</dd> 
<dt>-D</dt> 
<dd>Show debug infomation of bpf text.</dd> 
<dt>-d DRIVER</dt> 
<dd>Filter for driver name.</dd> 
<dt>-n DEVNAME</dt> 
<dd>Filter for device name.</dd> 
<dt>INTERVAL</dt> 
<dd>Print output every interval seconds.</dd> 
<dt>COUNT</dt> 
<dd>Total count of trace in seconds.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace virtio device statistics and print 1 second summaries, 10 times:</dt> 
<dd># <b>virtiostat 1 10</b></dd> 
<dt>Trace virtio block deivces only:</dt> 
<dd># <b>virtiostat -d virtio_blk</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel virtqueue_add_sgs, virtqueue_add_outbuf, virtqueue_add_inbuf, virtqueue_add_inbuf_ctx functions. The rate of this depends on all the VIRTIO devices IOPS.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>zhenwei pi</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-iostat/">iostat</a>(1), <a href="/docs/linux/man/8-iftop/">iftop</a>(8), funccount(8)</p>

---
title: "rbd-replay(8)"
name: "rbd-replay"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rbd-replay/"
description: "rbd-replay – replay rados block device (RBD) workloads"
---

<p>rbd-replay – replay rados block device (RBD) workloads</p> <h2>SYNOPSIS</h2>
<pre><code>rbd-replay [ options ] replay_file</code></pre><h2>DESCRIPTION</h2>
<p><b>rbd-replay</b> is a utility for replaying rados block device (RBD) workloads.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c ceph.conf, --conf ceph.conf</b></dt> 
<dd>Use ceph.conf configuration file instead of the default /etc/ceph/ceph.conf to determine monitor addresses during startup.</dd>
</dl><dl> 
<dt><b>-p pool, --pool pool</b></dt> 
<dd>Interact with the given pool. Defaults to 'rbd'.</dd>
</dl><dl> 
<dt><b>--latency-multiplier</b></dt> 
<dd>Multiplies inter-request latencies. Default: 1.</dd>
</dl><dl> 
<dt><b>--read-only</b></dt> 
<dd>Only replay non-destructive requests.</dd>
</dl><dl> 
<dt><b>--map-image rule</b></dt> 
<dd>Add a rule to map image names in the trace to image names in the replay cluster. A rule of image1@snap1=image2@snap2 would map snap1 of image1 to snap2 of image2.</dd>
</dl><dl> 
<dt><b>--dump-perf-counters</b></dt> 
<dd><b>Experimental</b> Dump performance counters to standard out before an image is closed. Performance counters may be dumped multiple times if multiple images are closed, or if the same image is opened and closed multiple times. Performance counters and their meaning may change between versions.</dd>
</dl><h2>EXAMPLES</h2>
<p>To replay workload1 as fast as possible:</p> 
<pre>rbd-replay --latency-multiplier=0 workload1
</pre>
<p>To replay workload1 but use test_image instead of prod_image:</p> 
<pre>rbd-replay --map-image=prod_image=test_image workload1
</pre>
<h2>AVAILABILITY</h2>
<p><b>rbd-replay</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>rbd-replay-prep &lt;&gt;(8), rbd &lt;&gt;(8)</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>

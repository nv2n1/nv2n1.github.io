---
title: "rbd-replay-prep(8)"
name: "rbd-replay-prep"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rbd-replay-prep/"
description: "rbd-replay-prep – prepare captured rados block device (RBD) workloads for replay"
---

<p>rbd-replay-prep – prepare captured rados block device (RBD) workloads for replay</p> <h2>SYNOPSIS</h2>
<pre><code>rbd-replay-prep [ --window seconds ] [ --anonymize ] trace_dir replay_file</code></pre><h2>DESCRIPTION</h2>
<p><b>rbd-replay-prep</b> processes raw rados block device (RBD) traces to prepare them for <b>rbd-replay</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--window seconds</b></dt> 
<dd>Requests further apart than 'seconds' seconds are assumed to be independent.</dd>
</dl><dl> 
<dt><b>--anonymize</b></dt> 
<dd>Anonymizes image and snap names.</dd>
</dl><dl> 
<dt><b>--verbose</b></dt> 
<dd>Print all processed events to console</dd>
</dl><h2>EXAMPLES</h2>
<p>To prepare workload1-trace for replay:</p> 
<pre>rbd-replay-prep workload1-trace/ust/uid/1000/64-bit workload1
</pre>
<h2>AVAILABILITY</h2>
<p><b>rbd-replay-prep</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>rbd-replay &lt;&gt;(8), rbd &lt;&gt;(8)</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>

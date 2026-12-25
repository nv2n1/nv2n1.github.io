---
title: "rbd-replay-many(8)"
name: "rbd-replay-many"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rbd-replay-many/"
description: "rbd-replay-many – replay a rados block device (RBD) workload on several clients"
---

<p>rbd-replay-many – replay a rados block device (RBD) workload on several clients</p> <h2>SYNOPSIS</h2>
<pre><code>rbd-replay-many [ options ] --original-image name host1 [ host2 [ ... ] ] -- rbd_replay_args</code></pre><h2>DESCRIPTION</h2>
<p><b>rbd-replay-many</b> is a utility for replaying a rados block device (RBD) workload on several clients. Although all clients use the same workload, they replay against separate images. This matches normal use of librbd, where each original client is a VM with its own image.</p>
<p>Configuration and replay files are not automatically copied to clients. Replay images must already exist.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--original-image name</b></dt> 
<dd>Specifies the name (and snap) of the originally traced image. Necessary for correct name mapping.</dd>
</dl><dl> 
<dt><b>--image-prefix prefix</b></dt> 
<dd>Prefix of image names to replay against. Specifying --image-prefix=foo results in clients replaying against foo-0, foo-1, etc. Defaults to the original image name.</dd>
</dl><dl> 
<dt><b>--exec program</b></dt> 
<dd>Path to the rbd-replay executable.</dd>
</dl><dl> 
<dt><b>--delay seconds</b></dt> 
<dd>Delay between starting each client. Defaults to 0.</dd>
</dl><h2>EXAMPLES</h2>
<p>Typical usage:</p> 
<pre>rbd-replay-many host-0 host-1 --original-image=image -- -c ceph.conf replay.bin
</pre>
<p>This results in the following commands being executed:</p> 
<pre>ssh host-0 'rbd-replay' --map-image 'image=image-0' -c ceph.conf replay.bin
ssh host-1 'rbd-replay' --map-image 'image=image-1' -c ceph.conf replay.bin
</pre>
<h2>AVAILABILITY</h2>
<p><b>rbd-replay-many</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>rbd-replay &lt;&gt;(8), rbd &lt;&gt;(8)</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>

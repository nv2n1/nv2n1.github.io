---
title: "ceph-rbdnamer(8)"
name: "ceph-rbdnamer"
section: "8"
letter: "c"
url: "/docs/linux/man/8-ceph-rbdnamer/"
description: "ceph-rbdnamer – udev helper to name RBD devices"
---

<p>ceph-rbdnamer – udev helper to name RBD devices</p> <h2>SYNOPSIS</h2>
<pre><code>ceph-rbdnamer num</code></pre><h2>DESCRIPTION</h2>
<p><b>ceph-rbdnamer</b> prints the pool, namespace, image and snapshot names for a given RBD device to stdout. It is used by <i>udev</i> device manager to set up RBD device symlinks. The appropriate <i>udev</i> rules are provided in a file named <i>50-rbd.rules</i>.</p> <h2>AVAILABILITY</h2>
<p><b>ceph-rbdnamer</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>rbd &lt;&gt;(8), ceph &lt;&gt;(8)</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>

---
title: "nfs-cp(1)"
name: "nfs-cp"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfs-cp/"
description: "nfs-cp – Utility to copy files to/from and NFS server"
---

<p>nfs-cp – Utility to copy files to/from and NFS server</p> <h2>SYNOPSIS</h2>
<pre><code>nfs-cp &lt;src&gt; &lt;dst&gt;</code></pre><h2>DESCRIPTION</h2>
<p>nfs-cp is a utility to copy files to/from and NFS server.</p>
<p>Examples:</p>
 <pre>$ nfs-cp foo.c nfs://127.0.0.1/data/tmp/foo.c
$ nfs-cp nfs://127.0.0.1/data/tmp/foo.c bob.c
$ nfs-cp nfs://127.0.0.1/data/tmp/foo.c nfs://127.0.0.1/data/tmp/copy-of-foo.c
      </pre>  <h2>SEE ALSO</h2>
<p><b>http://github.com/sahlberg/libnfs</b></p>

---
title: "nfs-cat(1)"
name: "nfs-cat"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfs-cat/"
description: "nfs-cat – Utility to read a file off NFS"
---

<p>nfs-cat – Utility to read a file off NFS</p> <h2>SYNOPSIS</h2>
<pre><code>nfs-cat &lt;NFS-URL&gt;</code></pre><h2>DESCRIPTION</h2>
<p>nfs-cat is a utility to read a file off an NFS server.</p>
<p>Example: Print the content of a file:</p>
 <pre>$ nfs-cat nfs://127.0.0.1/data/tmp/foo.c
      </pre>  <h2>SEE ALSO</h2>
<p><b>http://github.com/sahlberg/libnfs</b></p>

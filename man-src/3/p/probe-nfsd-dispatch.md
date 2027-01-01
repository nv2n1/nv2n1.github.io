---
title: "probe::nfsd.dispatch(3)"
name: "probe-nfsd-dispatch"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfsd-dispatch/"
description: "probe::nfsd.dispatch – NFS server receives an operation from client"
---

<p>probe::nfsd.dispatch – NFS server receives an operation from client</p> <h2>SYNOPSIS</h2>
<pre><code>nfsd.dispatch </code></pre><h2>VALUES</h2>
<p><i>client_ip</i></p>
<p>the ip address of client</p>
<p><i>prog</i></p>
<p>program number</p>
<p><i>proto</i></p>
<p>transfer protocol</p>
<p><i>version</i></p>
<p>nfs version</p>
<p><i>xid</i></p>
<p>transmission id</p>
<p><i>proc</i></p>
<p>procedure number</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfsd</i>(3stap)</p>

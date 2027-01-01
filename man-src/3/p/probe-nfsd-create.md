---
title: "probe::nfsd.create(3)"
name: "probe-nfsd-create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfsd-create/"
description: "probe::nfsd.create – NFS server creating a file(regular,dir,device,fifo) for client"
---

<p>probe::nfsd.create – NFS server creating a file(regular,dir,device,fifo) for client</p> <h2>SYNOPSIS</h2>
<pre><code>nfsd.create </code></pre><h2>VALUES</h2>
<p><i>filelen</i></p>
<p>the length of file name</p>
<p><i>fh</i></p>
<p>file handle (the first part is the length of the file handle)</p>
<p><i>iap_valid</i></p>
<p>Attribute flags</p>
<p><i>client_ip</i></p>
<p>the ip address of client</p>
<p><i>iap_mode</i></p>
<p>file access mode</p>
<p><i>type</i></p>
<p>file type(regular,dir,device,fifo ...)</p>
<p><i>filename</i></p>
<p>file name</p> <h2>DESCRIPTION</h2>
<p>Sometimes nfsd will call nfsd_create_v3 instead of this this probe point.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfsd</i>(3stap)</p>

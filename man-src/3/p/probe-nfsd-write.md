---
title: "probe::nfsd.write(3)"
name: "probe-nfsd-write"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfsd-write/"
description: "probe::nfsd.write – NFS server writing data to a file for client"
---

<p>probe::nfsd.write – NFS server writing data to a file for client</p> <h2>SYNOPSIS</h2>
<pre><code>nfsd.write </code></pre><h2>VALUES</h2>
<p><i>vec</i></p>
<p>struct kvec, includes buf address in kernel address and length of each buffer</p>
<p><i>vlen</i></p>
<p>read blocks</p>
<p><i>client_ip</i></p>
<p>the ip address of client</p>
<p><i>size</i></p>
<p>read bytes</p>
<p><i>offset</i></p>
<p>the offset of file</p>
<p><i>file</i></p>
<p>argument file, indicates if the file has been opened.</p>
<p><i>fh</i></p>
<p>file handle (the first part is the length of the file handle)</p>
<p><i>count</i></p>
<p>read bytes</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfsd</i>(3stap)</p>

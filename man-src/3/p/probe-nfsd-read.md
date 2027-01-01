---
title: "probe::nfsd.read(3)"
name: "probe-nfsd-read"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfsd-read/"
description: "probe::nfsd.read – NFS server reading data from a file for client"
---

<p>probe::nfsd.read – NFS server reading data from a file for client</p> <h2>SYNOPSIS</h2>
<pre><code>nfsd.read </code></pre><h2>VALUES</h2>
<p><i>offset</i></p>
<p>the offset of file</p>
<p><i>fh</i></p>
<p>file handle (the first part is the length of the file handle)</p>
<p><i>file</i></p>
<p>argument file, indicates if the file has been opened.</p>
<p><i>count</i></p>
<p>read bytes</p>
<p><i>vec</i></p>
<p>struct kvec, includes buf address in kernel address and length of each buffer</p>
<p><i>vlen</i></p>
<p>read blocks</p>
<p><i>client_ip</i></p>
<p>the ip address of client</p>
<p><i>size</i></p>
<p>read bytes</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfsd</i>(3stap)</p>

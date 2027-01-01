---
title: "probe::nfsd.proc.read(3)"
name: "probe-nfsd-proc-read"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfsd-proc-read/"
description: "probe::nfsd.proc.read – NFS server reading file for client"
---

<p>probe::nfsd.proc.read – NFS server reading file for client</p> <h2>SYNOPSIS</h2>
<pre><code>nfsd.proc.read </code></pre><h2>VALUES</h2>
<p><i>vlen</i></p>
<p>read blocks</p>
<p><i>client_ip</i></p>
<p>the ip address of client</p>
<p><i>size</i></p>
<p>read bytes</p>
<p><i>count</i></p>
<p>read bytes</p>
<p><i>proto</i></p>
<p>transfer protocol</p>
<p><i>offset</i></p>
<p>the offset of file</p>
<p><i>fh</i></p>
<p>file handle (the first part is the length of the file handle)</p>
<p><i>uid</i></p>
<p>requester's user id</p>
<p><i>version</i></p>
<p>nfs version</p>
<p><i>gid</i></p>
<p>requester's group id</p>
<p><i>vec</i></p>
<p>struct kvec, includes buf address in kernel address and length of each buffer</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfsd</i>(3stap)</p>

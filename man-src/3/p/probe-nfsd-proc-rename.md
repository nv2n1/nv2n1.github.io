---
title: "probe::nfsd.proc.rename(3)"
name: "probe-nfsd-proc-rename"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfsd-proc-rename/"
description: "probe::nfsd.proc.rename – NFS Server renaming a file for client"
---

<p>probe::nfsd.proc.rename – NFS Server renaming a file for client</p> <h2>SYNOPSIS</h2>
<pre><code>nfsd.proc.rename </code></pre><h2>VALUES</h2>
<p><i>fh</i></p>
<p>file handler of old path</p>
<p><i>tname</i></p>
<p>new file name</p>
<p><i>client_ip</i></p>
<p>the ip address of client</p>
<p><i>tlen</i></p>
<p>length of new file name</p>
<p><i>flen</i></p>
<p>length of old file name</p>
<p><i>tfh</i></p>
<p>file handler of new path</p>
<p><i>filename</i></p>
<p>old file name</p>
<p><i>uid</i></p>
<p>requester's user id</p>
<p><i>gid</i></p>
<p>requester's group id</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfsd</i>(3stap)</p>

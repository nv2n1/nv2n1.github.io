---
title: "probe::nfsd.createv3(3)"
name: "probe-nfsd-createv3"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfsd-createv3/"
description: "probe::nfsd.createv3 – NFS server creating a regular file or set file attributes for client"
---

<p>probe::nfsd.createv3 – NFS server creating a regular file or set file attributes for client</p> <h2>SYNOPSIS</h2>
<pre><code>nfsd.createv3 </code></pre><h2>VALUES</h2>
<p><i>verifier</i></p>
<p>file attributes (atime,mtime,mode). It's used to reset file attributes for CREATE_EXCLUSIVE</p>
<p><i>client_ip</i></p>
<p>the ip address of client</p>
<p><i>iap_mode</i></p>
<p>file access mode</p>
<p><i>filename</i></p>
<p>file name</p>
<p><i>filelen</i></p>
<p>the length of file name</p>
<p><i>createmode</i></p>
<p>create mode .The possible values could be: NFS3_CREATE_EXCLUSIVE, NFS3_CREATE_UNCHECKED, or NFS3_CREATE_GUARDED</p>
<p><i>truncp</i></p>
<p>trunp arguments, indicates if the file shouldbe truncate</p>
<p><i>iap_valid</i></p>
<p>Attribute flags</p>
<p><i>fh</i></p>
<p>file handle (the first part is the length of the file handle)</p> <h2>DESCRIPTION</h2>
<p>This probepoints is only called by nfsd3_proc_create and nfsd4_open when op_claim_type is NFS4_OPEN_CLAIM_NULL.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfsd</i>(3stap)</p>

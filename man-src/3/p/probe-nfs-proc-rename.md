---
title: "probe::nfs.proc.rename(3)"
name: "probe-nfs-proc-rename"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-rename/"
description: "probe::nfs.proc.rename – NFS client renames a file on server"
---

<p>probe::nfs.proc.rename – NFS client renames a file on server</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.rename </code></pre><h2>VALUES</h2>
<p><i>new_filelen</i></p>
<p>length of new file name</p>
<p><i>old_fh</i></p>
<p>file handle of old parent dir</p>
<p><i>new_name</i></p>
<p>new file name</p>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>server_ip</i></p>
<p>IP address of server</p>
<p><i>old_filelen</i></p>
<p>length of old file name</p>
<p><i>version</i></p>
<p>NFS version (the function is used for all NFS version)</p>
<p><i>old_name</i></p>
<p>old file name</p>
<p><i>new_fh</i></p>
<p>file handle of new parent dir</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>

---
title: "ceph-post-file(8)"
name: "ceph-post-file"
section: "8"
letter: "c"
url: "/docs/linux/man/8-ceph-post-file/"
description: "ceph-post-file – post files for ceph developers"
---

<p>ceph-post-file – post files for ceph developers</p> <h2>SYNOPSIS</h2>
<pre><code>ceph-post-file [-d description] [-u *user] file or dir ...</code></pre><h2>DESCRIPTION</h2>
<p><b>ceph-post-file</b> will upload files or directories to ceph.com for later analysis by Ceph developers.</p>
<p>Each invocation uploads files or directories to a separate directory with a unique tag. That tag can be passed to a developer or referenced in a bug report (&lt;http://tracker.ceph.com/&gt;). Once the upload completes, the directory is marked non-readable and non-writeable to prevent access or modification by other users.</p> <h2>WARNING</h2>
<p>Basic measures are taken to make posted data be visible only to developers with access to ceph.com infrastructure. However, users should think twice and/or take appropriate precautions before posting potentially sensitive data (for example, logs or data directories that contain Ceph secrets).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-d *description*, --description *description*</b></dt> 
<dd>Add a short description for the upload. This is a good opportunity to reference a bug number. There is no default value.</dd>
</dl><dl> 
<dt><b>-u *user*</b></dt> 
<dd>Set the user metadata for the upload. This defaults to <i>whoami`@`hostname -f</i>.</dd>
</dl><h2>EXAMPLES</h2>
<p>To upload a single log:</p> 
<pre>ceph-post-file /var/log/ceph/ceph-mon.`hostname`.log
</pre>
<p>To upload several directories:</p> 
<pre>ceph-post-file -d 'mon data directories' /var/log/ceph/mon/*
</pre>
<h2>AVAILABILITY</h2>
<p><b>ceph-post-file</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>ceph &lt;&gt;(8), ceph-debugpack &lt;&gt;(8),</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>

---
title: "ceph-syn(8)"
name: "ceph-syn"
section: "8"
letter: "c"
url: "/docs/linux/man/8-ceph-syn/"
description: "ceph-syn – ceph synthetic workload generator"
---

<p>ceph-syn – ceph synthetic workload generator</p> <h2>SYNOPSIS</h2>
<pre><code>ceph-syn [ -m monaddr:port ] --syn command ...</code></pre><h2>DESCRIPTION</h2>
<p><b>ceph-syn</b> is a simple synthetic workload generator for the Ceph distributed file system. It uses the userspace client library to generate simple workloads against a currently running file system. The file system need not be mounted via ceph-fuse(8) or the kernel client.</p>
<p>One or more <b>--syn</b> command arguments specify the particular workload, as documented below.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-d</b></dt> 
<dd>Detach from console and daemonize after startup.</dd>
</dl><dl> 
<dt><b>-c ceph.conf, --conf=ceph.conf</b></dt> 
<dd>Use <i>ceph.conf</i> configuration file instead of the default <b>/etc/ceph/ceph.conf</b> to determine monitor addresses during startup.</dd>
</dl><dl> 
<dt><b>-m monaddress[:port]</b></dt> 
<dd>Connect to specified monitor (instead of looking through <b>ceph.conf</b>).</dd>
</dl><dl> 
<dt><b>--num_client num</b></dt> 
<dd>Run num different clients, each in a separate thread.</dd>
</dl><dl> 
<dt><b>--syn workloadspec</b></dt> 
<dd>Run the given workload. May be specified as many times as needed. Workloads will normally run sequentially.</dd>
</dl><h2>WORKLOADS</h2>
<p>Each workload should be preceded by <b>--syn</b> on the command line. This is not a complete list.</p> <dl> 
<dt><b>mknap</b> <i>path</i> <i>snapname</i></dt> 
<dd>Create a snapshot called <i>snapname</i> on <i>path</i>.</dd> 
<dt><b>rmsnap</b> <i>path</i> <i>snapname</i></dt> 
<dd>Delete snapshot called <i>snapname</i> on <i>path</i>.</dd> 
<dt><b>rmfile</b> <i>path</i></dt> 
<dd>Delete/unlink <i>path</i>.</dd> 
<dt><b>writefile</b> <i>sizeinmb</i> <i>blocksize</i></dt> 
<dd>Create a file, named after our client id, that is <i>sizeinmb</i> MB by writing <i>blocksize</i> chunks.</dd> 
<dt><b>readfile</b> <i>sizeinmb</i> <i>blocksize</i></dt> 
<dd>Read file, named after our client id, that is <i>sizeinmb</i> MB by writing <i>blocksize</i> chunks.</dd> 
<dt><b>rw</b> <i>sizeinmb</i> <i>blocksize</i></dt> 
<dd>Write file, then read it back, as above.</dd> 
<dt><b>makedirs</b> <i>numsubdirs</i> <i>numfiles</i> <i>depth</i></dt> 
<dd>Create a hierarchy of directories that is <i>depth</i> levels deep. Give each directory <i>numsubdirs</i> subdirectories and <i>numfiles</i> files.</dd> 
<dt><b>walk</b></dt> 
<dd>Recursively walk the file system (like find).</dd>
</dl><h2>AVAILABILITY</h2>
<p><b>ceph-syn</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>ceph &lt;&gt;(8), ceph-fuse &lt;&gt;(8)</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>

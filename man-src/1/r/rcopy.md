---

title: "rcopy(1)"
name: "rcopy"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rcopy/"
description: "rcopy – simple file copy over RDMA."
---

<p>rcopy – simple file copy over RDMA.</p> <h2>SYNOPSIS</h2>
<pre><code>rcopy source server[:destination] [-p port]
rcopy [-p port]</code></pre><h2>DESCRIPTION</h2>
<p>Uses sockets over RDMA interface to copy a source file to the specified destination.</p> <h2>OPTIONS</h2>
<dl> 
<dt>source</dt> 
<dd>The name and path of the source file to copy.</dd> 
<dt>server</dt> 
<dd>The name or address of the destination server.</dd> 
<dt>:destination</dt> 
<dd>An optional destination filename and path. If not given, the destination filename will match that of the source.</dd> 
<dt>-p server_port</dt> 
<dd>The server's port number.</dd>
</dl> <h2>NOTES</h2>
<p>Basic usage is to start rcopy on a server system, then run rcopy sourcefile servername. The server application will continue to run after copying the file, but is currently single-threaded.</p>
<p>Because this test maps RDMA resources to userspace, users must ensure that they have available system resources and permissions. See the libibverbs README file for additional details.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a>(7)</p>

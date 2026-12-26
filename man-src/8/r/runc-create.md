---
title: "runc-create(8)"
name: "runc-create"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-create/"
description: "runc-create – create a container"
---

<p><b>runc-create</b> - create a container</p>

 <h2>SYNOPSIS</h2>
<pre><code>runc create [option ...] container-id</code></pre><h2>DESCRIPTION</h2>
<p>The <b>create</b> command creates an instance of a container from a bundle. The bundle is a directory with a specification file named <i>config.json</i>, and a root filesystem.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--bundle</b>|<b>-b</b> <i>path</i></dt> 
<dd>Path to the root of the bundle directory. Default is current directory.  </dd> 
<dt><b>--console-socket</b> <i>path</i></dt> 
<dd>Path to an <b>AF_UNIX</b> socket which will receive a file descriptor referencing the master end of the console's pseudoterminal. See docs/terminals ⟨https://github.com/opencontainers/runc/blob/master/docs/terminals.md⟩.  </dd> 
<dt><b>--pid-file</b> <i>path</i></dt> 
<dd>Specify the file to write the initial container process' PID to.  </dd> 
<dt><b>--no-pivot</b></dt> 
<dd>Do not use pivot root to jail process inside rootfs. This should not be used except in exceptional circumstances, and may be unsafe from the security standpoint.  </dd> 
<dt><b>--no-new-keyring</b></dt> 
<dd>Do not create a new session keyring for the container. This will cause the container to inherit the calling processes session key.  </dd> 
<dt><b>--preserve-fds</b> <i>N</i></dt> 
<dd>Pass <i>N</i> additional file descriptors to the container (<b>stdio</b> + <b>$LISTEN_FDS</b> + <i>N</i> in total). Default is <b>0</b>.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-runc-spec/">runc-spec</a></b>(8), <b><a href="/docs/linux/man/8-runc-start/">runc-start</a></b>(8), <b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>

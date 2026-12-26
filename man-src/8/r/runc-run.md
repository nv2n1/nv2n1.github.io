---
title: "runc-run(8)"
name: "runc-run"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-run/"
description: "runc-run – create and start a container"
---

<p><b>runc-run</b> - create and start a container</p>

 <h2>SYNOPSIS</h2>
<pre><code>runc run [option ...] container-id</code></pre><h2>DESCRIPTION</h2>
<p>The <b>run</b> command creates an instance of a container from a bundle, and starts it. You can think of <b>run</b> as a shortcut for <b>create</b> followed by <b>start</b>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--bundle</b>|<b>-b</b> <i>path</i></dt> 
<dd>Path to the root of the bundle directory. Default is current directory.  </dd> 
<dt><b>--console-socket</b> <i>path</i></dt> 
<dd>Path to an <b>AF_UNIX</b> socket which will receive a file descriptor referencing the master end of the console's pseudoterminal. See docs/terminals ⟨https://github.com/opencontainers/runc/blob/master/docs/terminals.md⟩.  </dd> 
<dt><b>--detach</b>|<b>-d</b></dt> 
<dd>Detach from the container's process.  </dd> 
<dt><b>--pid-file</b> <i>path</i></dt> 
<dd>Specify the file to write the initial container process' PID to.  </dd> 
<dt><b>--no-subreaper</b></dt> 
<dd>Disable the use of the subreaper used to reap reparented processes.  </dd> 
<dt><b>--no-pivot</b></dt> 
<dd>Do not use pivot root to jail process inside rootfs. This should not be used except in exceptional circumstances, and may be unsafe from the security standpoint.  </dd> 
<dt><b>--no-new-keyring</b></dt> 
<dd>Do not create a new session keyring for the container. This will cause the container to inherit the calling processes session key.  </dd> 
<dt><b>--preserve-fds</b> <i>N</i></dt> 
<dd>Pass <i>N</i> additional file descriptors to the container (<b>stdio</b> + <b>$LISTEN_FDS</b> + <i>N</i> in total). Default is <b>0</b>.  </dd> 
<dt><b>--keep</b></dt> 
<dd>Keep container's state directory and cgroup. This can be helpful if a user wants to check the state (e.g. of cgroup controllers) after the container has exited. If this option is used, a manual <b>runc delete</b> is needed afterwards to clean an exited container's artefacts.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>

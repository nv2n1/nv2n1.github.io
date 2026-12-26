---
title: "runc-exec(8)"
name: "runc-exec"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-exec/"
description: "runc-exec – execute new process inside the container"
---

<p><b>runc-exec</b> - execute new process inside the container</p>

 <h2>SYNOPSIS</h2>
<p>runc exec [option ...] container-id [--] command [arg ...]</p><p>runc exec [option ...] -p process.json container-id</p><h2>OPTIONS</h2>
<dl> 
<dt><b>--console-socket</b> <i>path</i></dt> 
<dd>Path to an <b>AF_UNIX</b> socket which will receive a file descriptor referencing the master end of the console's pseudoterminal. See docs/terminals ⟨https://github.com/opencontainers/runc/blob/master/docs/terminals.md⟩.  </dd> 
<dt><b>--cwd</b> <i>path</i></dt> 
<dd>Change to <i>path</i> in the container before executing the command.  </dd> 
<dt><b>--env</b>|<b>-e</b> <i>name</i>=<i>value</i></dt> 
<dd>Set an environment variable <i>name</i> to <i>value</i>. Can be specified multiple times.  </dd> 
<dt><b>--tty</b>|<b>-t</b></dt> 
<dd>Allocate a pseudo-TTY.  </dd> 
<dt><b>--user</b>|<b>-u</b> <i>uid</i>[:<i>gid</i>]</dt> 
<dd>Run the <i>command</i> as a user (and, optionally, group) specified by <i>uid</i> (and <i>gid</i>).  </dd> 
<dt><b>--additional-gids</b>|<b>-g</b> <i>gid</i></dt> 
<dd>Add additional group IDs. Can be specified multiple times.  </dd> 
<dt><b>--process</b>|<b>-p</b> <i>process.json</i></dt> 
<dd>Instead of specifying all the exec parameters directly on the command line, get them from a <i>process.json</i>, a JSON file containing the process specification as defined by the OCI runtime spec ⟨https://github.com/opencontainers/runtime-spec/blob/master/config.md#process⟩.  </dd> 
<dt><b>--detach</b>|<b>-d</b></dt> 
<dd>Detach from the container's process.  </dd> 
<dt><b>--pid-file</b> <i>path</i></dt> 
<dd>Specify the file to write the container process' PID to.  </dd> 
<dt><b>--process-label</b> <i>label</i></dt> 
<dd>Set the asm process label for the process commonly used with <b>selinux</b>(7).  </dd> 
<dt><b>--apparmor</b> <i>profile</i></dt> 
<dd>Set the <b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7) <i>profile</i> for the process.  </dd> 
<dt><b>--no-new-privs</b></dt> 
<dd>Set the &quot;no new privileges&quot; value for the process.  </dd> 
<dt><b>--cap</b> <i>cap</i></dt> 
<dd>Add a capability to the bounding set for the process. Can be specified multiple times.  </dd> 
<dt><b>--preserve-fds</b> <i>N</i></dt> 
<dd>Pass <i>N</i> additional file descriptors to the container (<b>stdio</b> + <b>$LISTEN_FDS</b> + <i>N</i> in total). Default is <b>0</b>.  </dd> 
<dt><b>--ignore-paused</b></dt> 
<dd>Allow exec in a paused container. By default, if a container is paused, <b>runc exec</b> errors out; this option can be used to override it. A paused container needs to be resumed for the exec to complete.  </dd> 
<dt><b>--cgroup</b> <i>path</i> | <i>controller</i>[,<i>controller</i>...]:<i>path</i></dt> 
<dd>Execute a process in a sub-cgroup. If the specified cgroup does not exist, an error is returned. Default is empty path, which means to use container's top level cgroup. <p>For cgroup v1 only, a particular <i>controller</i> (or multiple comma-separated controllers) can be specified, and the option can be used multiple times to set different paths for different controllers.</p> <p>Note for cgroup v2, in case the process can't join the top level cgroup, <b>runc exec</b> fallback is to try joining the cgroup of container's init. This fallback can be disabled by using <b>--cgroup /</b>.</p>   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>Exits with a status of <i>command</i> (unless <b>-d</b> is used), or <b>255</b> if an error occurred.</p>

 <h2>EXAMPLES</h2>
<p>If the container can run <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) command, the following will output a list of processes running in the container:</p>

<pre># runc exec &lt;container-id&gt; ps
</pre>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>

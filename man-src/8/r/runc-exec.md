---
title: "runc-exec(8)"
name: "runc-exec"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-exec/"
description: "runc-exec – execute new process inside the container"
---

<p><code>runc-exec</code> &#8211; execute new process inside the container </p>
<h2>Synopsis</h2>
<p><code>runc exec</code> [<i>option</i> &#8230;] <i>container-id</i> [&#8211;] <i>command</i> [<i>arg</i> &#8230;] <code>runc exec</code> [<i>option</i> &#8230;] <code>-p</code> <i>process.json</i> <i>container-id</i> </p>
<h2>Options</h2>
<dl>
<dt><code>--console-socket</code> <i>path</i></dt>
<dd>Path to an <code>AF_UNIX</code> socket which will receive a file descriptor referencing the master end of the console&#8217;s pseudoterminal. See docs/terminals &lt;<a rel="nofollow" href="https://github.com/opencontainers/runc/blob/master/docs/terminals.md">https://github.com/opencontainers/runc/blob/master/docs/terminals.md</a>&gt;. </dd>
<dt><code>--cwd</code> <i>path</i></dt>
<dd>Change to <i>path</i> in the container before executing the command. </dd>
<dt><code>--env</code>|<code>-e</code> <i>name</i>=<i>value</i></dt>
<dd>Set an environment variable <i>name</i> to <i>value</i>. Can be specified multiple times. </dd>
<dt><code>--tty</code>|<code>-t</code></dt>
<dd>Allocate a pseudo-TTY. </dd>
<dt><code>--user</code>|<code>-u</code> <i>uid</i>[:<i>gid</i>]</dt>
<dd>Run the <i>command</i> as a user (and, optionally, group) specified by <i>uid</i> (and <i>gid</i>). </dd>
<dt><code>--additional-gids</code>|<code>-g</code> <i>gid</i></dt>
<dd>Add additional group IDs. Can be specified multiple times. </dd>
<dt><code>--process</code>|<code>-p</code> <i>process.json</i></dt>
<dd>Instead of specifying all the exec parameters directly on the command line, get them from a <i>process.json</i>, a JSON file containing the process specification as defined by the OCI runtime spec &lt;<a rel="nofollow" href="https://github.com/opencontainers/runtime-spec/blob/master/config.md#process">https://github.com/opencontainers/runtime-spec/blob/master/config.md#process</a>&gt;. </dd>
<dt><code>--detach</code>|<code>-d</code></dt>
<dd>Detach from the container&#8217;s process. </dd>
<dt><code>--pid-file</code> <i>path</i></dt>
<dd>Specify the file to write the container process&#8217; PID to. </dd>
<dt><code>--process-label</code> <i>label</i></dt>
<dd>Set the asm process label for the process commonly used with <code>selinux</code>(7). </dd>
<dt><code>--apparmor</code> <i>profile</i></dt>
<dd>Set the <code><a href="/docs/linux/man/7-apparmor/">apparmor</a></code>(7) <i>profile</i> for the process. </dd>
<dt><code>--no-new-privs</code></dt>
<dd>Set the &quot;no new privileges&quot; value for the process. </dd>
<dt><code>--cap</code> <i>cap</i></dt>
<dd>Add a capability to the bounding set for the process. Can be specified multiple times. </dd>
<dt><code>--preserve-fds</code> <i>N</i></dt>
<dd>Pass <i>N</i> additional file descriptors to the container (<code>stdio</code> + <code>$LISTEN_FDS</code> + <i>N</i> in total). Default is <code>0</code>. </dd>
<dt><code>--ignore-paused</code></dt>
<dd>Allow exec in a paused container. By default, if a container is paused, <code>runc exec</code> errors out; this option can be used to override it. A paused container needs to be resumed for the exec to complete. </dd>
<dt><code>--cgroup</code> <i>path</i> | <i>controller</i>[,<i>controller</i>&#8230;]:<i>path</i></dt>
<dd>Execute a process in a sub-cgroup. If the specified cgroup does not exist, an error is returned. Default is empty path, which means to use container&#8217;s top level cgroup. </dd>
<p> For cgroup v1 only, a particular <i>controller</i> (or multiple comma-separated controllers) can be specified, and the option can be used multiple times to set different paths for different controllers. </p>
<p> Note for cgroup v2, in case the process can&#8217;t join the top level cgroup, <code>runc exec</code> fallback is to try joining the cgroup of container&#8217;s init. This fallback can be disabled by using <code>--cgroup /</code>. </p>
</dl>
<h2>Exit Status</h2>
<p>Exits with a status of <i>command</i> (unless <code>-d</code> is used), or <code>255</code> if an error occurred.</p>
<h2>Examples</h2>
<p>If the container can run <code><a href="/docs/linux/man/1-ps/">ps</a></code>(1) command, the following will output a list of processes running in the container:  </p>
<pre># runc exec &lt;container-id&gt; ps</pre>
</dl>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/8-runc/">runc</a></code>(8). </p>

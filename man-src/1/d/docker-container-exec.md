---

title: "docker-container-exec(1)"
name: "docker-container-exec"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-exec/"
description: "docker-container-exec – Execute a command in a running container"
---

<p>docker-container-exec – Execute a command in a running container</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container exec [OPTIONS] CONTAINER COMMAND [ARG...]</code></pre><h2>DESCRIPTION</h2>
<p>Run a process in a running container.</p>

<p>The command started using <b>docker exec</b> will only run while the container's primary process (<b>PID 1</b>) is running, and will not be restarted if the container is restarted.</p>

<p>If the container is paused, then the <b>docker exec</b> command will wait until the container is unpaused, and then run</p>

 <h2>CAPABILITIES</h2>
<p><b>privileged</b> gives the process extended Linux capabilities ⟨https://man7.org/linux/man-pages/man7/capabilities.7.html⟩ when running in a container.</p>

<p>Without this flag, the process run by <b>docker exec</b> in a running container has the same capabilities as the container, which may be limited. Set <b>--privileged</b> to give all capabilities to the process.</p>

 <h2>USER</h2>
<p><b>user</b> sets the username or UID used and optionally the groupname or GID for the specified command.</p>

<p>The following examples are all valid: <br/> --user [user | user:group | uid | uid:gid | user:gid | uid:group ]</p>

<p>Without this argument the command will be run as root in the container.</p>

 <h2>Exit Status</h2>
<p>The exit code from <b>docker exec</b> gives information about why the container failed to exec or why it exited. When <b>docker exec</b> exits with a non-zero code, the exit codes follow the <b>chroot</b> standard, see below:</p>

<p><b></b><i>126</i><b></b><i> if the </i><b></b><i>contained command</i><b></b><i> cannot be invoked</i></p>

<pre>$ docker exec busybox /etc; echo $?
# exec: &quot;/etc&quot;: permission denied
  docker: Error response from daemon: Contained command could not be invoked
  126
</pre>

<p><b></b><i>127</i><b></b><i> if the </i><b></b><i>contained command</i><b></b><i> cannot be found</i></p>

<pre>$ docker exec busybox foo; echo $?
# exec: &quot;foo&quot;: executable file not found in $PATH
  docker: Error response from daemon: Contained command not found or does not exist
  127
</pre>

<p><b></b><i>Exit code</i><b></b><i> of </i><b></b><i>contained command</i><b></b><i> otherwise</i></p>

<pre>$ docker exec busybox /bin/sh -c 'exit 3' 
# 3
</pre>

 <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--detach</b>[=false] 	Detached mode: run command in the background</p>

<p><b>--detach-keys</b>=&quot;&quot; 	Override the key sequence for detaching a container</p>

<p><b>-e</b>, <b>--env</b>= 	Set environment variables</p>

<p><b>--env-file</b>= 	Read in a file of environment variables</p>

<p><b>-i</b>, <b>--interactive</b>[=false] 	Keep STDIN open even if not attached</p>

<p><b>--privileged</b>[=false] 	Give extended privileges to the command</p>

<p><b>-t</b>, <b>--tty</b>[=false] 	Allocate a pseudo-TTY</p>

<p><b>-u</b>, <b>--user</b>=&quot;&quot; 	Username or UID (format: &quot;[:]&quot;)</p>

<p><b>-w</b>, <b>--workdir</b>=&quot;&quot; 	Working directory inside the container</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>

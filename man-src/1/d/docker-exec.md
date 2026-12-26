---

title: "docker-exec(1)"
name: "docker-exec"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-exec/"
description: "docker-exec – Execute a command in a running container"
---

<p>docker-exec – Execute a command in a running container</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker exec [OPTIONS] CONTAINER COMMAND [ARG...]</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker container exec</b>.</p>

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
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>

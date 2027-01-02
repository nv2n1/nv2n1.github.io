---
title: "toolbox-run(1)"
name: "toolbox-run"
section: "1"
letter: "t"
url: "/docs/linux/man/1-toolbox-run/"
description: "toolbox-run – Run a command in an existing toolbox container"
---

<p>toolbox-run – Run a command in an existing toolbox container</p>
 <h2>SYNOPSIS</h2>
<pre><code>toolbox run [--container NAME | -c NAME]
[--distro DISTRO | -d DISTRO]
[--preserve-fds N]
[--release RELEASE | -r RELEASE]
[COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>Runs a command inside an existing toolbox container. The container should have been created using the <b>toolbox create</b> command.</p>

<p>On Fedora, the default container is known as <b>fedora-toolbox-N</b>, where N is the release of the host. A specific container can be selected using the <b>--container</b> option.</p>

<p>A toolbox container is an OCI container. Therefore, <b>toolbox run</b> is analogous to a <b>podman start</b> followed by a <b>podman exec</b>.</p>
 <h2>OPTIONS</h2>
<p>The following options are understood:</p>

<p><b>--container</b> NAME, <b>-c</b> NAME</p>

<p>Run command inside a toolbox container with the given NAME. This is useful when there are multiple toolbox containers created from the same image, or entirely customized containers created from custom-built images.</p>

<p><b>--distro</b> DISTRO, <b>-d</b> DISTRO</p>

<p>Run command inside a toolbox container for a different operating system DISTRO than the host. Has to be coupled with <b>--release</b> unless the selected DISTRO matches the host system.</p>

<p><b>--preserve-fds</b> N</p>

<p>Pass down to command N additional file descriptors (in addition to 0, 1, 2). The total number of file descriptors will be 3+N.</p>

<p><b>--release</b> RELEASE, <b>-r</b> RELEASE</p>

<p>Run command inside a toolbox container for a different operating system RELEASE than the host.</p>
 <h2>EXIT STATUS</h2>
<p>The exit code gives information about why the command within the container failed to run or why it exited.</p>

<p><b>1</b> There was an internal error in Toolbox</p>

<p><b>125</b> There was an internal error in Podman</p>

<p><b>126</b> The run command could not be invoked</p>

<pre>$ toolbox run /etc; echo $?
/bin/sh: line 1: /etc: Is a directory
/bin/sh: line 1: exec: /etc: cannot execute: Is a directory
Error: failed to invoke command /etc in container fedora-toolbox-36
126
</pre>

<p><b>127</b> The run command cannot be found or the working directory does not exist</p>

<pre>$ toolbox run foo; echo $?
/bin/sh: line 1: exec: foo: not found
Error: command foo not found in container fedora-toolbox-36
127
</pre>

<p><b>Exit code</b> The run command exit code</p>

<pre>$ toolbox run false; echo $?
1
</pre>
 <h2>EXAMPLES</h2> <h3>Run ls inside a toolbox container using the default image matching the host OS</h3>
<pre>$ toolbox run ls -la
</pre>
 <h3>Run emacs inside a toolbox container using the default image for Fedora 36</h3>
<pre>$ toolbox run --distro fedora --release f36 emacs
</pre>
 <h3>Run uptime inside a custom toolbox container using a custom image</h3>
<pre>$ toolbox run --container foo uptime
</pre>
 <h2>SEE ALSO</h2>
<p><b>toolbox(1)</b>, <b><a href="/docs/linux/man/1-podman/">podman</a>(1)</b>, <b><a href="/docs/linux/man/1-podman-exec/">podman-exec</a>(1)</b>, <b><a href="/docs/linux/man/1-podman-start/">podman-start</a>(1)</b></p>

---
title: "podman-container-exec(1)"
name: "podman-container-exec"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-exec/"
description: "podman-exec – Execute a command in a running container"
---

<p>podman-exec – Execute a command in a running container</p>
 <h2>SYNOPSIS</h2>
<p>podman exec [options] container command [arg ...]</p><p>podman container exec [options] container command [arg ...]</p><h2>DESCRIPTION</h2>
<p><b>podman exec</b> executes a command in a running container.</p>
 <h2>OPTIONS</h2> <h3><b>--cidfile</b>=<i>file</i></h3>
<p>Read the ID of the target container from the specified <i>file</i>.</p>
 <h3><b>--detach</b>, <b>-d</b></h3>
<p>Start the exec session, but do not attach to it. The command runs in the background, and the exec session is automatically removed when it completes. The <b>podman exec</b> command prints the ID of the exec session and exits immediately after it starts.</p>
 <h3><b>--detach-keys</b>=<i>sequence</i></h3>
<p>Specify the key sequence for detaching a container. Format is a single character <b>[a-Z]</b> or one or more <b>ctrl-&lt;value&gt;</b> characters where <b>&lt;value&gt;</b> is one of: <b>a-z</b>, <b>@</b>, <b>^</b>, <b>[</b>, <b>,</b> or <b>_</b>. Specifying &quot;&quot; disables this feature. The default is <i>ctrl-p,ctrl-q</i>.</p>

<p>This option can also be set in <b>containers.conf</b>(5) file.</p>
 <h3><b>--env</b>, <b>-e</b>=<i>env</i></h3>
<p>Set environment variables.</p>

<p>This option allows arbitrary environment variables that are available for the process to be launched inside of the container. If an environment variable is specified without a value, Podman checks the host environment for a value and set the variable only if it is set on the host. As a special case, if an environment variable ending in <b>*</b> is specified without a value, Podman searches the host environment for variables starting with the prefix and adds those variables to the container.</p>
 <h3><b>--env-file</b>=<i>file</i></h3>
<p>Read in a line-delimited file of environment variables.</p>
 <h3><b>--interactive</b>, <b>-i</b></h3>
<p>When set to <b>true</b>, make stdin available to the contained process. If <b>false</b>, the stdin of the contained process is empty and immediately closed.</p>

<p>If attached, stdin is piped to the contained process. If detached, reading stdin will block until later attached.</p>

<p><b>Caveat:</b> Podman will consume input from stdin as soon as it becomes available, even if the contained process doesn't request it.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--no-session</b></h3>
<p>Do not create a database session for the exec process. This can improve performance but the exec session will not be visible to other podman commands.</p>
 <h3><b>--preserve-fd</b>=<i>FD1[,FD2,...]</i></h3>
<p>Pass down to the process the additional file descriptors specified in the comma separated list. It can be specified multiple times. This option is only supported with the crun OCI runtime. It might be a security risk to use this option with other OCI runtimes.</p>

<p>(This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--preserve-fds</b>=<i>N</i></h3>
<p>Pass down to the process N additional file descriptors (in addition to 0, 1, 2). The total FDs are 3+N. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--privileged</b></h3>
<p>Give extended privileges to this container. The default is <b>false</b>.</p>

<p>By default, Podman containers are unprivileged (<b>=false</b>) and cannot, for example, modify parts of the operating system. This is because by default a container is only allowed limited access to devices. A &quot;privileged&quot; container is given the same access to devices as the user launching the container, with the exception of virtual consoles (<i>/dev/tty\d+</i>) when running in systemd mode (<b>--systemd=always</b>).</p>

<p>A privileged container turns off the security features that isolate the container from the host. Dropped Capabilities, limited devices, read-only mount points, Apparmor/SELinux separation, and Seccomp filters are all disabled. Due to the disabled security features, the privileged field should almost never be set as containers can easily break out of confinement.</p>

<p>Containers running in a user namespace (e.g., rootless containers) cannot have more privileges than the user that launched them.</p>
 <h3><b>--tty</b>, <b>-t</b></h3>
<p>Allocate a pseudo-TTY. The default is <b>false</b>.</p>

<p>When set to <b>true</b>, Podman allocates a pseudo-tty and attach to the standard input of the container. This can be used, for example, to run a throwaway interactive shell.</p>

<p><b>NOTE</b>: The --tty flag prevents redirection of standard output. It combines STDOUT and STDERR, it can insert control characters, and it can hang pipes. This option is only used when run interactively in a terminal. When feeding input to Podman, use -i only, not -it.</p>
 <h3><b>--user</b>, <b>-u</b>=<i>user[:group]</i></h3>
<p>Sets the username or UID used and, optionally, the groupname or GID for the specified command. Both <i>user</i> and <i>group</i> may be symbolic or numeric.</p>

<p>Without this argument, the command runs as the user specified in the container image. Unless overridden by a <b>USER</b> command in the Containerfile or by a value passed to this option, this user generally defaults to root.</p>

<p>When a user namespace is not in use, the UID and GID used within the container and on the host match. When user namespaces are in use, however, the UID and GID in the container may correspond to another UID and GID on the host. In rootless containers, for example, a user namespace is always used, and root in the container by default corresponds to the UID and GID of the user invoking Podman.</p>
 <h3><b>--workdir</b>, <b>-w</b>=<i>dir</i></h3>
<p>Working directory inside the container.</p>

<p>The default working directory for running binaries within a container is the root directory (<b>/</b>). The image developer can set a different default with the WORKDIR instruction. The operator can override the working directory by using the <b>-w</b> option.</p>
 <h2>Exit Status</h2>
<p>The exit code from <b>podman exec</b> gives information about why the command within the container failed to run or why it exited. When <b>podman exec</b> exits with a non-zero code, the exit codes follow the <b>chroot</b> standard, see below:</p>

<p><b>125</b> The error is with Podman itself</p>

<pre>$ podman exec --foo ctrID /bin/sh; echo $?
Error: unknown flag: --foo
125
</pre>

<p><b>126</b> The <i>contained command</i> cannot be invoked</p>

<pre>$ podman exec ctrID /etc; echo $?
Error: container_linux.go:346: starting container process caused &quot;exec: \&quot;/etc\&quot;: permission denied&quot;: OCI runtime error
126
</pre>

<p><b>127</b> The <i>contained command</i> cannot be found</p>

<pre>$ podman exec ctrID foo; echo $?
Error: container_linux.go:346: starting container process caused &quot;exec: \&quot;foo\&quot;: executable file not found in $PATH&quot;: OCI runtime error
127
</pre>

<p><b>Exit code</b> The <i>contained command</i> exit code</p>

<pre>$ podman exec ctrID /bin/sh -c 'exit 3'; echo $?
3
</pre>
 <h2>EXAMPLES</h2>
<p>Execute command in selected container with a stdin and a tty allocated:</p>

<pre>$ podman exec -it ctrID ls
</pre>

<p>Execute command with the overridden working directory in selected container with a stdin and a tty allocated:</p>

<pre>$ podman exec -it -w /tmp myCtr pwd
</pre>

<p>Execute command as the specified user in selected container:</p>

<pre>$ podman exec --user root ctrID ls
</pre>

<p>Execute command but do not attach to the exec session leaving the command running in the background:</p>

<pre>$ podman exec -d ctrID find /path/to/search -name yourfile
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-run(1)</b></p>
 <h2>HISTORY</h2>
<p>December 2017, Originally compiled by Brent Baudebbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>

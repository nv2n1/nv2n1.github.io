---
title: "podman-machine-ssh(1)"
name: "podman-machine-ssh"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-machine-ssh/"
description: "podman-machine-ssh – SSH into a virtual machine"
---

<p>podman-machine-ssh – SSH into a virtual machine</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman machine ssh [options] [name] [command [arg ...]]</code></pre><h2>DESCRIPTION</h2>
<p>SSH into a Podman-managed virtual machine and optionally execute a command on the virtual machine. Unless using the default virtual machine, the first argument must be the virtual machine name. The optional command to execute can then follow. If no command is provided, an interactive session with the virtual machine is established.</p>

<p>The exit code from ssh command is forwarded to the podman machine ssh caller, see Exit Codes ⟨#Exit-Codes⟩.</p>

<p>The default machine name is <b>podman-machine-default</b>. If a machine name is not specified as an argument, then <b>podman-machine-default</b> will be SSH'd into.</p>

<p>Rootless only.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--username</b>=<i>name</i></h3>
<p>Username to use when SSH-ing into the VM.</p>
 <h2>Exit Codes</h2>
<p>The exit code from <b>podman machine ssh</b> gives information about why the command failed. When <b>podman machine ssh</b> commands exit with a non-zero code, the exit codes follow the <b>chroot</b> standard, see below:</p>

<p><b>125</b> The error is with podman <b></b><i>itself</i><b></b><i></i></p>

<pre>$ podman machine ssh --foo; echo $?
Error: unknown flag: --foo
125
</pre>

<p><b>126</b> Executing a <i>contained command</i> and the <i>command</i> cannot be invoked</p>

<pre>$ podman machine ssh /etc; echo $?
Error: fork/exec /etc: permission denied
126
</pre>

<p><b>127</b> Executing a <i>contained command</i> and the <i>command</i> cannot be found</p>

<pre>$ podman machine ssh foo; echo $?
Error: fork/exec /usr/bin/bogus: no such file or directory
127
</pre>

<p><b>Exit code</b> <i>contained command</i> exit code</p>

<pre>$ podman machine ssh /bin/sh -c 'exit 3'; echo $?
3
</pre>
 <h2>EXAMPLES</h2>
<p>To get an interactive session with the default Podman machine:</p>

<p>SSH into the default Podman machine.</p>

<pre>$ podman machine ssh
</pre>

<p>Run command inside the default Podman machine via ssh.</p>

<pre>$ podman machine ssh myvm
</pre>

<p>Run command inside the specified Podman machine via ssh.</p>

<pre>$ podman machine ssh myvm rpm -q podman
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-machine(1)</b></p>
 <h2>HISTORY</h2>
<p>March 2021, Originally compiled by Ashley Cui acui@redhat.com ⟨mailto:acui@redhat.com⟩</p>

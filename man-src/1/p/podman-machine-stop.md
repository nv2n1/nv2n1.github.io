---
title: "podman-machine-stop(1)"
name: "podman-machine-stop"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-machine-stop/"
description: "podman-machine-stop – Stop a virtual machine"
---

<p>podman-machine-stop – Stop a virtual machine</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman machine stop [name]</code></pre><h2>DESCRIPTION</h2>
<p>Stops a virtual machine.</p>

<p>The default machine name is <b>podman-machine-default</b>. If a machine name is not specified as an argument, then <b>podman-machine-default</b> will be stopped.</p>

<p>Rootless only.</p>

<p>Podman on MacOS and Windows requires a virtual machine. This is because containers are Linux - containers do not run on any other OS because containers' core functionality are tied to the Linux kernel. Podman machine must be used to manage MacOS and Windows machines, but can be optionally used on Linux.</p>

<p><b>podman machine stop</b> stops a Linux virtual machine where containers are run.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h2>EXAMPLES</h2>
<p>Stop a podman machine named myvm.</p>

<pre>$ podman machine stop myvm
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-machine(1)</b></p>
 <h2>HISTORY</h2>
<p>March 2021, Originally compiled by Ashley Cui acui@redhat.com ⟨mailto:acui@redhat.com⟩</p>

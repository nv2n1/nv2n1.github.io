---
title: "podman-machine-start(1)"
name: "podman-machine-start"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-machine-start/"
description: "podman-machine-start – Start a virtual machine"
---

<p>podman-machine-start – Start a virtual machine</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman machine start [name]</code></pre><h2>DESCRIPTION</h2>
<p>Starts a virtual machine for Podman.</p>

<p>Rootless only.</p>

<p>Podman on MacOS and Windows requires a virtual machine. This is because containers are Linux - containers do not run on any other OS because containers' core functionality are tied to the Linux kernel. Podman machine must be used to manage MacOS and Windows machines, but can be optionally used on Linux.</p>

<p>The default machine name is <b>podman-machine-default</b>. If a machine name is not specified as an argument, then <b>podman-machine-default</b> will be started.</p>

<p>Only one Podman managed VM can be active at a time. If a VM is already running, <b>podman machine start</b> returns an error.</p>

<p><b>podman machine start</b> starts a Linux virtual machine where containers are run.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--no-info</b></h3>
<p>Suppress informational tips.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Suppress machine starting status output.</p>
 <h2>EXAMPLES</h2>
<p>Start the specified podman machine.</p>

<pre>$ podman machine start myvm
Starting machine &quot;myvm&quot;
This machine is currently configured in rootless mode. If your containers
require root permissions (e.g. ports &lt; 1024), or if you run into compatibility
issues with non-podman clients, you can switch using the following command:
	podman machine set --rootful myvm
API forwarding listening on: /var/folders/my/k1kpd8ds7p938mchyb1r_4mw0000gn/T/podman/myvm-api.sock
The system helper service is not installed; the default Docker API socket
address can't be used by podman. If you would like to install it, run the following commands:
        sudo /opt/homebrew/Cellar/podman/5.2.4/bin/podman-mac-helper install
        podman machine stop myvm; podman machine start myvm
You can still connect Docker API clients by setting DOCKER_HOST using the
following command in your terminal session:
        export DOCKER_HOST='unix:///var/folders/my/k1kpd8ds7p938mchyb1r_4mw0000gn/T/podman/myvm-api.sock'
Machine &quot;myvm&quot; started successfully
</pre>

<p>Start with --no-info:</p>

<pre>$ podman machine start --no-info myvm
Starting machine &quot;myvm&quot;
Machine &quot;myvm&quot; started successfully
</pre>

<p>Start with --quiet:</p>

<pre>$ podman machine start --quiet myvm
Machine &quot;myvm&quot; started successfully
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-machine(1)</b></p>
 <h2>HISTORY</h2>
<p>March 2021, Originally compiled by Ashley Cui acui@redhat.com ⟨mailto:acui@redhat.com⟩</p>

---
title: "podman-machine-rm(1)"
name: "podman-machine-rm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-machine-rm/"
description: "podman-machine-rm – Remove a virtual machine"
---

<p>podman-machine-rm – Remove a virtual machine</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman machine rm [options] [name]</code></pre><h2>DESCRIPTION</h2>
<p>Remove a virtual machine and its related files. What is actually deleted depends on the virtual machine type. For all virtual machines, the generated podman system connections are deleted. The ignition files generated for that VM are also removed as is its image file on the filesystem.</p>

<p>Users get a display of what is deleted and are required to confirm unless the option <b>--force</b> is used.</p>

<p>The default machine name is <b>podman-machine-default</b>. If a machine name is not specified as an argument, then <b>podman-machine-default</b> will be removed.</p>

<p>Rootless only.</p>
 <h2>OPTIONS</h2> <h3><b>--force</b>, <b>-f</b></h3>
<p>Stop and delete without confirmation.</p>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--save-ignition</b></h3>
<p>Do not delete the generated ignition file.</p>
 <h3><b>--save-image</b></h3>
<p>Do not delete the VM image.</p>
 <h2>EXAMPLES</h2>
<p>Remove the specified Podman machine.</p>

<pre>$ podman machine rm test1
The following files will be deleted:
/home/user/.config/containers/podman/machine/qemu/test1.ign
/home/user/.local/share/containers/podman/machine/qemu/test1_fedora-coreos-33.20210315.1.0-qemu.x86_64.qcow2
/home/user/.config/containers/podman/machine/qemu/test1.json
Are you sure you want to continue? [y/N] y
</pre>

<p>Remove the specified Podman machine even if it is running.</p>

<pre>$ podman machine rm -f test1
$
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-machine(1)</b></p>
 <h2>HISTORY</h2>
<p>March 2021, Originally compiled by Ashley Cui acui@redhat.com ⟨mailto:acui@redhat.com⟩</p>

---
title: "podman-machine-os-apply(1)"
name: "podman-machine-os-apply"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-machine-os-apply/"
description: "podman-machine-os-apply – Apply an OCI image to a Podman Machine's OS"
---

<p>podman-machine-os-apply – Apply an OCI image to a Podman Machine's OS</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman machine os apply [options] image [vm]</code></pre><h2>DESCRIPTION</h2>
<p>Apply machine OS changes from an OCI image.</p>

<p>VM's that use OS's that use rpm-ostreee have the capability to rebase itself from the content of an OCI image. <b>podman machine image apply</b> takes an OCI image with container native ostree functionality and rebases itself on that image.</p>

<p>By default, Podman machines on Mac, Linux, and Windows Hyper-V use a customized rpm-ostree based distribution (Fedora CoreOS). Machines based on Microsoft WSL use a customized Fedora distribution and cannot be updated with this command.</p>

<p>Note: WSL-based machines are upgradable by using the <b>podman machine ssh &lt;machine_name&gt;</b> command followed by <b>sudo dnf update</b>. This can, however, result in unexpected results in Podman client and server version differences.</p>

<p>Podman machine images are stored as OCI images at <b>quay.io/podman/machine-os</b>. When applying an image using this command, the fully qualified OCI reference name must be used including tag where the tag is the version of Podman that is inside the VM. By default, Podman will attempt to pull only the statement version as itself.</p>

<p>For more information, see the rpm-ostree documentation.</p>

<p>The default machine name is <b>podman-machine-default</b>. If a machine name is not specified as an argument, then the OS changes will be applied to <b>podman-machine-default</b>.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--restart</b></h3>
<p>Restart VM after applying changes.</p>
 <h2>EXAMPLES</h2>
<p>Update the default Podman machine to the latest development version of the bootable OCI image.</p>

<p>Note: This may result in having a newer Podman version inside the machine than the client. Unexpected results may occur.</p>

<p>Update the default Podman machine to the most recent Podman 5.4 bootable OCI image.</p>

<pre>$ podman machine os apply quay.io/podman/machine-os:5.4
</pre>

<p>Update the specified Podman machine to latest Podman 5.3 bootable OCI image.</p>

<pre>$ podman machine os apply quay.io/podman/machine-os:5.3 mymachine
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-machine(1)</b>, <b>podman-machine-os(1)</b></p>
 <h2>HISTORY</h2>
<p>February 2023, Originally compiled by Ashley Cui acui@redhat.com ⟨mailto:acui@redhat.com⟩</p>

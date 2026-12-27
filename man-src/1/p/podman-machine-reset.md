---
title: "podman-machine-reset(1)"
name: "podman-machine-reset"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-machine-reset/"
description: "podman-machine-reset – Reset Podman machines and environment"
---

<p>podman-machine-reset – Reset Podman machines and environment</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman machine reset [options]</code></pre><h2>DESCRIPTION</h2>
<p>Reset your Podman machine environment. This command stops any running machines and then removes them. Configuration and data files are then removed. Data files would include machine disk images and any previously pulled cache images. When this command is run, all of your Podman machines will have been deleted.</p>
 <h2>OPTIONS</h2> <h3><b>--force</b>, <b>-f</b></h3>
<p>Reset without confirmation.</p>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h2>EXAMPLES</h2>
<pre>$ podman machine reset
Warning: this command will delete all existing podman machines
and all of the configuration and data directories for Podman machines
The following machine(s) will be deleted:
dev
podman-machine-default
Are you sure you want to continue? [y/N] y
$
</pre>

<p>Force reset without confirmation.</p>

<pre>$ podman machine reset --force
$
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-machine(1)</b></p>
 <h2>HISTORY</h2>
<p>Feb 2024, Originally compiled by Brent Baudebbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>

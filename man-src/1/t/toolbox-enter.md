---
title: "toolbox-enter(1)"
name: "toolbox-enter"
section: "1"
letter: "t"
url: "/docs/linux/man/1-toolbox-enter/"
description: "toolbox-enter – Enter a toolbox container for interactive use"
---

<p>toolbox-enter – Enter a toolbox container for interactive use</p>
 <h2>SYNOPSIS</h2>
<pre><code>toolbox enter [--distro DISTRO | -d DISTRO]
[--release RELEASE | -r RELEASE]
[CONTAINER]</code></pre><h2>DESCRIPTION</h2>
<p>Spawns an interactive shell inside a toolbox container that was created using the <b>toolbox create</b> command. It tries to spawn the user's default shell, but if it's not available inside the container then it falls back to <b>/bin/bash</b>.</p>

<p>When invoked without any options, <b>toolbox enter</b> will try to enter the default toolbox container for the host, or if there's only one container available then it will use it. On Fedora, the default container is known as <b>fedora-toolbox-N</b>, where N is the release of the host. If there aren't any containers, <b>toolbox enter</b> will offer to create the default one for you.</p>

<p>A specific container can be selected using the CONTAINER argument.</p>

<p>A toolbox container is an OCI container. Therefore, <b>toolbox enter</b> is analogous to a <b>podman start</b> followed by a <b>podman exec</b>.</p>
 <h2>OPTIONS</h2>
<p>The following options are understood:</p>

<p><b>--distro</b> DISTRO, <b>-d</b> DISTRO</p>

<p>Enter a toolbox container for a different operating system DISTRO than the host. Has to be coupled with <b>--release</b> unless the selected DISTRO matches the host.</p>

<p><b>--release</b> RELEASE, <b>-r</b> RELEASE</p>

<p>Enter a toolbox container for a different operating system RELEASE than the host.</p>
 <h2>EXAMPLES</h2> <h3>Enter a toolbox container using the default image matching the host OS</h3>
<pre>$ toolbox enter
</pre>
 <h3>Enter a toolbox container using the default image for Fedora 36</h3>
<pre>$ toolbox enter --distro fedora --release f36
</pre>
 <h3>Enter a custom toolbox container using a custom image</h3>
<pre>$ toolbox enter foo
</pre>
 <h2>SEE ALSO</h2>
<p><b>toolbox(1)</b>, <b>toolbox-run(1)</b>, <b><a href="/docs/linux/man/1-podman/">podman</a>(1)</b>, <b><a href="/docs/linux/man/1-podman-exec/">podman-exec</a>(1)</b>, <b><a href="/docs/linux/man/1-podman-start/">podman-start</a>(1)</b></p>

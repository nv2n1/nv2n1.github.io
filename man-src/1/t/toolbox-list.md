---
title: "toolbox-list(1)"
name: "toolbox-list"
section: "1"
letter: "t"
url: "/docs/linux/man/1-toolbox-list/"
description: "toolbox-list – List existing toolbox containers and images"
---

<p>toolbox-list – List existing toolbox containers and images</p>
 <h2>SYNOPSIS</h2>
<pre><code>toolbox list [--containers | -c] [--images | -i]</code></pre><h2>DESCRIPTION</h2>
<p>Lists existing toolbox containers and images. These are OCI containers and images, which can be managed directly with a tool like <b>podman</b>.</p>
 <h2>OPTIONS</h2>
<p>The following options are understood:</p>

<p><b>--containers, -c</b></p>

<p>List only toolbox containers, not images.</p>

<p><b>--images, -i</b></p>

<p>List only toolbox images, not containers.</p>
 <h2>EXAMPLES</h2> <h3>List all existing toolbox containers and images</h3>
<pre>$ toolbox list
</pre>
 <h3>List existing toolbox containers only</h3>
<pre>$ toolbox list --containers
</pre>
 <h3>List existing toolbox images only</h3>
<pre>$ toolbox list --images
</pre>
 <h2>SEE ALSO</h2>
<p><b>toolbox(1)</b>, <b><a href="/docs/linux/man/1-podman/">podman</a>(1)</b>, <b><a href="/docs/linux/man/1-podman-ps/">podman-ps</a>(1)</b>, <b><a href="/docs/linux/man/1-podman-images/">podman-images</a>(1)</b></p>

---
title: "toolbox-rmi(1)"
name: "toolbox-rmi"
section: "1"
letter: "t"
url: "/docs/linux/man/1-toolbox-rmi/"
description: "toolbox-rmi – Remove one or more toolbox images"
---

<p>toolbox-rmi – Remove one or more toolbox images</p>
 <h2>SYNOPSIS</h2>
<pre><code>toolbox rmi [--all | -a] [--force | -f] [IMAGE...]</code></pre><h2>DESCRIPTION</h2>
<p>Removes one or more toolbox images from the host. The image should have been created using the <b>toolbox create</b> command.</p>

<p>A toolbox image is an OCI image. Therefore, <b>toolbox rmi</b> can be used interchangeably with <b>podman rmi</b>.</p>
 <h2>OPTIONS</h2>
<p>The following options are understood:</p>

<p><b>--all, -a</b></p>

<p>Remove all toolbox images. It can be used in conjunction with <b>--force</b> as well.</p>

<p><b>--force, -f</b></p>

<p>Force the removal of toolbox images that are used by toolbox containers. The dependent containers will be removed as well.</p>
 <h2>EXAMPLES</h2> <h3>Remove a toolbox image named <b>localhost/fedora-toolbox-gegl:36</b></h3>
<pre>$ toolbox rmi localhost/fedora-toolbox-gegl:36
</pre>
 <h3>Remove all toolbox images, but not those that are used by containers</h3>
<pre>$ toolbox rmi --all
</pre>
 <h3>Remove all toolbox images and their dependent containers</h3>
<pre>$ toolbox rmi --all --force
</pre>
 <h2>SEE ALSO</h2>
<p><b>toolbox(1)</b>, <b><a href="/docs/linux/man/1-podman/">podman</a>(1)</b>, <b><a href="/docs/linux/man/1-podman-rmi/">podman-rmi</a>(1)</b></p>

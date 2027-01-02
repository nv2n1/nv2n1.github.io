---
title: "toolbox-rm(1)"
name: "toolbox-rm"
section: "1"
letter: "t"
url: "/docs/linux/man/1-toolbox-rm/"
description: "toolbox-rm – Remove one or more toolbox containers"
---

<p>toolbox-rm – Remove one or more toolbox containers</p>
 <h2>SYNOPSIS</h2>
<pre><code>toolbox rm [--all | -a] [--force | -f] [CONTAINER...]</code></pre><h2>DESCRIPTION</h2>
<p>Removes one or more toolbox containers from the host. The container should have been created using the <b>toolbox create</b> command.</p>

<p>A toolbox container is an OCI container. Therefore, <b>toolbox rm</b> can be used interchangeably with <b>podman rm</b>.</p>
 <h2>OPTIONS</h2>
<p>The following options are understood:</p>

<p><b>--all, -a</b></p>

<p>Remove all toolbox containers. It can be used in conjunction with <b>--force</b> as well.</p>

<p><b>--force, -f</b></p>

<p>Force the removal of running and paused toolbox containers.</p>
 <h2>EXAMPLES</h2> <h3>Remove a toolbox container named <b>fedora-toolbox-gegl:36</b></h3>
<pre>$ toolbox rm fedora-toolbox-gegl:36
</pre>
 <h3>Remove all toolbox containers, but not those that are running or paused</h3>
<pre>$ toolbox rm --all
</pre>
 <h3>Remove all toolbox containers, including ones that are running or paused</h3>
<pre>$ toolbox rm --all --force
</pre>
 <h2>SEE ALSO</h2>
<p><b>toolbox(1)</b>, <b><a href="/docs/linux/man/1-podman/">podman</a>(1)</b>, <b><a href="/docs/linux/man/1-podman-rm/">podman-rm</a>(1)</b></p>

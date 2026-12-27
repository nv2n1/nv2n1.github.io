---
title: "podman-farm-create(1)"
name: "podman-farm-create"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-farm-create/"
description: "podman-farm-create – Create a new farm"
---

<p>podman-farm-create – Create a new farm</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman farm create name [connections]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new farm with connections that Podman knows about which were added via the <i>podman system connection add</i> command.</p>

<p>An empty farm can be created without adding any connections to it. Add or remove connections from a farm via the <i>podman farm update</i> command.</p>
 <h2>EXAMPLES</h2>
<p>Create the specified farm with no connections:</p>

<pre>$ podman farm create farm2
</pre>

<p>Create a farm with connections:</p>

<pre>$ podman farm create farm1 f37 f38
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-farm(1)</b>, <b>podman-system-connection(1)</b>, <b>podman-system-connection-add(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2023, Originally compiled by Urvashi Mohnani (umohnani at redhat dot com)</p>

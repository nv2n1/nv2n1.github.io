---
title: "podman-farm-update(1)"
name: "podman-farm-update"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-farm-update/"
description: "podman-farm-update – Update an existing farm"
---

<p>podman-farm-update – Update an existing farm</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman farm update [options] name</code></pre><h2>DESCRIPTION</h2>
<p>Update a farm by either adding connections to it, removing connections from it, or setting it as the new default farm.</p>
 <h2>OPTIONS</h2> <h3><b>--add</b>, <b>-a</b></h3>
<p>Add new connections to an existing farm. Multiple connections can be added at once.</p>
 <h3><b>--default</b>, <b>-d</b></h3>
<p>Set the current farm as the default.</p>
 <h3><b>--remove</b>, <b>-r</b></h3>
<p>Remove one or more connections from an existing farm.</p>
 <h2>EXAMPLE</h2>
<p>Add two connections to specified farm:</p>

<pre>$ podman farm update --add f35,f38 farm1
</pre>

<p>Add connection to specified farm:</p>

<pre>$ podman farm update --remove f35 farm1
</pre>

<p>Change specified farm to be default:</p>

<pre>$ podman farm update --default farm2
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-farm(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2023, Originally compiled by Urvashi Mohnani (umohnani at redhat dot com)s</p>

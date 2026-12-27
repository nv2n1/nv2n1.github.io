---
title: "podman-farm-remove(1)"
name: "podman-farm-remove"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-farm-remove/"
description: "podman-farm-remove – Delete one or more farms"
---

<p>podman-farm-remove – Delete one or more farms</p>
 <h2>SYNOPSIS</h2>
<p>podman farm remove [options] name</p><p>podman farm rm [options] name</p><h2>DESCRIPTION</h2>
<p>Delete one or more farms.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Remove all farms.</p>
 <h2>EXAMPLE</h2>
<p>Remove specified farm:</p>

<pre>$ podman farm remove farm1
</pre>

<p>Remove all farms:</p>

<pre>$ podman farm rm --all
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-farm(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2023, Originally compiled by Urvashi Mohnani (umohnani at redhat dot com)s</p>

---
title: "podman-quadlet-rm(1)"
name: "podman-quadlet-rm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-quadlet-rm/"
description: "podman-quadlet-rm – Removes an installed quadlet"
---

<p>podman-quadlet-rm – Removes an installed quadlet</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman quadlet rm [options] quadlet [quadlet]...</code></pre><h2>DESCRIPTION</h2>
<p>Remove one or more installed Quadlets from the current user. Following command also takes application name as input and removes all the Quadlets which belongs to that specific application.</p>

<p>Note: If a quadlet is part of an application, removing that specific quadlet will remove the entire application. When a quadlet is installed from a directory, all files installed from that directory—including both quadlet and non-quadlet files—are considered part of a single application.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Remove all Quadlets for the current user.</p>
 <h3><b>--force</b>, <b>-f</b></h3>
<p>Remove running quadlets.</p>
 <h3><b>--ignore</b>, <b>-i</b></h3>
<p>Do not error for Quadlets that do not exist.</p>
 <h3><b>--reload-systemd</b></h3>
<p>Reload systemd after removing Quadlets (default true). In order to disable it users need to manually set the value of this flag to <b>false</b>.</p>
 <h2>EXAMPLES</h2>
<pre>$ podman quadlet rm myquadlet.container
myquadlet.container
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-quadlet(1)</b>, <b>podman-systemd.unit(5)</b></p>

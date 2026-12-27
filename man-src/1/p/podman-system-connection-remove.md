---
title: "podman-system-connection-remove(1)"
name: "podman-system-connection-remove"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-connection-remove/"
description: "podman-system-connection-remove – Delete named destination"
---

<p>podman-system-connection-remove – Delete named destination</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman system connection remove [options] name</code></pre><h2>DESCRIPTION</h2>
<p>Delete named ssh destination.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Remove all connections.</p>
 <h2>EXAMPLE</h2>
<p>Remove the specified system connection:</p>

<pre>$ podman system connection remove production
</pre>

<p>Remove all system connections:</p>

<pre>$ podman system connection remove --all
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-system(1)</b>, <b>podman-system-connection(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2020, Originally compiled by Jhon Honce (jhonce at redhat dot com)</p>

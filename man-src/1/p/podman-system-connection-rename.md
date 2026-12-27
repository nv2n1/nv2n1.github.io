---
title: "podman-system-connection-rename(1)"
name: "podman-system-connection-rename"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-connection-rename/"
description: "podman-system-connection-rename – Rename the destination for Podman service"
---

<p>podman-system-connection-rename – Rename the destination for Podman service</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman system connection rename old new</code></pre><h2>DESCRIPTION</h2>
<p>Rename ssh destination from <i>old</i> to <i>new</i>.</p>
 <h2>EXAMPLE</h2>
<p>Rename the specified connection:</p>

<pre>$ podman system connection rename laptop devel
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-system(1)</b>, <b>podman-system-connection(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2020, Originally compiled by Jhon Honce (jhonce at redhat dot com)</p>

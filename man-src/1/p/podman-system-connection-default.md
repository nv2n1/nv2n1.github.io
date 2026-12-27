---
title: "podman-system-connection-default(1)"
name: "podman-system-connection-default"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-connection-default/"
description: "podman-system-connection-default – Set named destination as default for the Podman service"
---

<p>podman-system-connection-default – Set named destination as default for the Podman service</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman system connection default name</code></pre><h2>DESCRIPTION</h2>
<p>Set named ssh destination as default destination for the Podman service.</p>
 <h2>EXAMPLE</h2>
<p>Set the specified connection as default:</p>

<pre>$ podman system connection default production
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-system(1)</b>, <b>podman-system-connection(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2020, Originally compiled by Jhon Honce (jhonce at redhat dot com)</p>

---
title: "podman-volume-reload(1)"
name: "podman-volume-reload"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-volume-reload/"
description: "podman-volume-reload – Reload all volumes from volumes plugins"
---

<p>podman-volume-reload – Reload all volumes from volumes plugins</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman volume reload</code></pre><h2>DESCRIPTION</h2>
<p><b>podman volume reload</b> checks all configured volume plugins and updates the libpod database with all available volumes. Existing volumes are also removed from the database when they are no longer present in the plugin.</p>

<p>This command it is best effort and cannot guarantee a perfect state because plugins can be modified from the outside at any time.</p>

<p>Note: This command is not supported with podman-remote.</p>
 <h2>EXAMPLES</h2>
<p>Reload the volume plugins.</p>

<pre>$ podman volume reload
Added:
vol6
Removed:
t3
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-volume(1)</b></p>

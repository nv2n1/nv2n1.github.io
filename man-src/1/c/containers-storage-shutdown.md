---
title: "containers-storage-shutdown(1)"
name: "containers-storage-shutdown"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-shutdown/"
description: "containers-storage-shutdown – Shut down layer storage"
---

<p>containers-storage-shutdown – Shut down layer storage</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage shutdown [options [...]]</code></pre><h2>DESCRIPTION</h2>
<p>Shuts down the layer storage driver, which may be using kernel resources.</p>
 <h2>OPTIONS</h2>
<p><b>-f | --force</b></p>

<p>Attempt to unmount any mounted layers before attempting to shut down the driver. If this option is not specified, if any layers are mounted, shutdown will not be attempted.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage shutdown
</pre>

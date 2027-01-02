---
title: "ostree-admin-stateroot-init(1)"
name: "ostree-admin-stateroot-init"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-stateroot-init/"
description: "ostree-admin-stateroot-init – Initialize empty state for a given operating system"
---

<p>ostree-admin-stateroot-init – Initialize empty state for a given operating system</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin stateroot-init {STATEROOT}</code></pre><h2>DESCRIPTION</h2>
<p>Initializes an new stateroot (AKA &quot;osname&quot;) for an operating system. Ensures that the core subdirectories of /var (/tmp, /lib, /run, and /lock) exist and initialize the given STATEROOT as OSTree stateroot. Each deployment location is comprised of a single shared var and a set of deployments (chroots).</p> <h2>EXAMPLE</h2>
<p><b>$ ostree admin stateroot-init exampleos</b></p>
 <pre>        ostree/deploy/exampleos initialized as OSTree stateroot
    </pre>

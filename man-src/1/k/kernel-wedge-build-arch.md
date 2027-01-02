---
title: "kernel-wedge-build-arch(1)"
name: "kernel-wedge-build-arch"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kernel-wedge-build-arch/"
description: "kernel-wedge-build-arch – build udebs for a single architecture"
---

<p>kernel-wedge-build-arch – build udebs for a single architecture</p> <h2>SYNOPSIS</h2>
<pre><code>kernel-wedge build-arch architecture</code></pre><h2>DESCRIPTION</h2>
<p>This is a wrapper script to build a specific architecture.</p>
<p>It takes the architecture to be built as parameter and that architecture needs to be listed in kernel-versions. It expects to have the unpacked kernel packages for the architecture in e.g. ../alpha. modules.dep files have to be put in there too if they are not shipped in the .deb (varies)</p>
<p><b>dpkg-cross</b> must be installed, but you do not need a cross compiler.</p> <h2>AUTHOR</h2>
<p>Frans Pop</p>

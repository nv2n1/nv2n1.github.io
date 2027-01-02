---
title: "kernel-wedge-build-all(1)"
name: "kernel-wedge-build-all"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kernel-wedge-build-all/"
description: "kernel-wedge-build-all – build udebs for all architectures"
---

<p>kernel-wedge-build-all – build udebs for all architectures</p> <h2>SYNOPSIS</h2>
<pre><code>kernel-wedge build-all</code></pre><h2>DESCRIPTION</h2>
<p>This is a wrapper script that can be used to build all architectures.</p>
<p>The script builds all architectures listed in kernel-versions. It expects to have the unpacked kernel packages for various arches in ../alpha, etc. modules.dep files have to be put in there too if they are not shipped in the .deb (varies)</p>
<p><b>dpkg-cross</b> must be installed, but you do not need a cross compiler.</p> <h2>AUTHOR</h2>
<p>Joey Hess</p>

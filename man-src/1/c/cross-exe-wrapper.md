---
title: "cross-exe-wrapper(1)"
name: "cross-exe-wrapper"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cross-exe-wrapper/"
description: "<gnu-triplet>-cross-exe-wrapper – Run an executable using CPU emulation if needed"
---

<p>&lt;gnu-triplet&gt;-cross-exe-wrapper – Run an executable using CPU emulation if needed</p> <h2>SYNOPSIS</h2>
<pre><code>&lt;gnu-triplet&gt;-cross-exe-wrapper &lt;executable&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>&lt;<i>gnu-triplet</i>&gt;<b>-cross-exe-wrapper</b> can be used to wrap a program compiled the architecture designated by its prefix in GNU triplet form. If the CPU happens to be able to run the program directly, it is run without emulation. The <b><a href="/docs/linux/man/2-personality/">personality</a></b>(2) of the execution environment is adjusted if necessary. The first argument must be a full path to the target executable. All further arguments are forwarded to the target executable.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-qemu-user/">qemu-user</a></b>(1), <b>qemu-user-static</b>(1), <b><a href="/docs/linux/man/2-personality/">personality</a></b>(2)</p>

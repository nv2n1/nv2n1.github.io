---
title: "BruteForce(3)"
name: "bruteforce"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bruteforce/"
description: "vpBruteForceRender – render using a simple brute-force method"
---

<p>vpBruteForceRender – render using a simple brute-force method</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpBruteForceRender(vpc)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is for debugging purposes only. It performs the same function as <b>vpRenderRawVolume</b>, but uses a simpler, very inefficient algorithm. The two functions should produce identical results.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vprenderrawvolume/">vpRenderRawVolume</a>(3)</p>

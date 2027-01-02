---
title: "overlay-go(8)"
name: "overlay-go"
section: "8"
letter: "o"
url: "/docs/linux/man/8-overlay-go/"
description: "overlay-go – Start a shell within a subhost namespace environment."
---

<p>overlay-go – Start a shell within a subhost namespace environment.</p> <h2>SYNOPSIS</h2>
<pre><code>overlay-go name</code></pre><h2>DESCRIPTION</h2>
<p><b>overlay-go</b> is an adminstration utility for entering the namespace environment of a &quot;booted&quot; subhost started witb overlay-boot. This starts a bash shell within the subhost namespace, though not a child of its pid 1.</p> <h2>OPTIONS</h2>
<p>no options.</p> <h2>EXAMPLES</h2>  <pre>overlay-go tiny</pre> <h2>SEE ALSO</h2>
<p><b>overlay-boot</b>, <b>overlay-stop</b></p>

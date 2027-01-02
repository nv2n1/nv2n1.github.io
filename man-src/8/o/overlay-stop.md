---
title: "overlay-stop(8)"
name: "overlay-stop"
section: "8"
letter: "o"
url: "/docs/linux/man/8-overlay-stop/"
description: "overlay-stop – Stop a subhost."
---

<p>overlay-stop – Stop a subhost.</p> <h2>SYNOPSIS</h2>
<pre><code>overlay-stop conf</code></pre><h2>DESCRIPTION</h2>
<p><b>overlay-stop</b> is an adminstration utility for terminating a subhost. This will stop its START services in reverse order, then forcefully kill the reaper process if needed .</p> <h2>OPTIONS</h2>
<p>no options.</p> <h2>EXAMPLES</h2>  <pre>overlay-stop tiny.conf</pre> <h2>SEE ALSO</h2>
<p><b>overlay-boot</b>, <b>overlay-go</b></p>

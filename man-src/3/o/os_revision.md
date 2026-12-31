---
title: "os_revision(3)"
name: "os_revision"
section: "3"
letter: "o"
url: "/docs/linux/man/3-os_revision/"
description: "os_version, os_revision – Version of the OS currently running. Allegro game programming library."
---

<p>os_version, os_revision – Version of the OS currently running. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern int os_version;
extern int os_revision;</code></pre><h2>DESCRIPTION</h2>
<p>The major and minor version of the Operating System currently running. Set by allegro_init(). If Allegro for some reason was not able to retrieve the version of the Operating System, os_version and os_revision will be set to -1. For example: Under Win98 SE (v4.10.2222) os_version will be set to 4 and os_revision to 10.</p>
 <h2>SEE ALSO</h2>
<p><b>os_type</b>(3alleg4), <b>os_multitasking</b>(3alleg4)</p>

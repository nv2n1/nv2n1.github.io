---
title: "fcinitloadconfig(3)"
name: "fcinitloadconfig"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcinitloadconfig/"
description: "FcInitLoadConfig – load configuration"
---

<p>FcInitLoadConfig – load configuration</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcConfig * FcInitLoadConfig (void);</code></pre><h2>DESCRIPTION</h2>
<p>Loads the default configuration file and returns the resulting configuration. Does not load any font information.</p>

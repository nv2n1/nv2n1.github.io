---
title: "get_mixer_channels(3)"
name: "get_mixer_channels"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_mixer_channels/"
description: "get_mixer_channels – Returns the number of output channels. Allegro game programming library."
---

<p>get_mixer_channels – Returns the number of output channels. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int get_mixer_channels(void);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the number of output channels. 2 for stereo, 1 for mono, 0 if the mixer isn't active.</p>

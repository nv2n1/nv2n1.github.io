---
title: "voice_set_priority(3)"
name: "voice_set_priority"
section: "3"
letter: "v"
url: "/docs/linux/man/3-voice_set_priority/"
description: "voice_set_priority – Sets the priority of a voice. Allegro game programming library."
---

<p>voice_set_priority – Sets the priority of a voice. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void voice_set_priority(int voice, int priority);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the priority of a voice (range 0-255). This is used to decide which voices should be chopped off, if you attempt to play more than the sound card driver can handle.</p>

---
title: "voice_sweep_pan(3)"
name: "voice_sweep_pan"
section: "3"
letter: "v"
url: "/docs/linux/man/3-voice_sweep_pan/"
description: "voice_sweep_pan – Starts a pan sweep for a voice. Allegro game programming library."
---

<p>voice_sweep_pan – Starts a pan sweep for a voice. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void voice_sweep_pan(int voice, int time, int endpan);</code></pre><h2>DESCRIPTION</h2>
<p>Starts a pan sweep (left &lt;-&gt; right movement) from the current position to the specified ending position, lasting for time milliseconds.</p>
 <h2>SEE ALSO</h2>
<p><b>voice_set_pan</b>(3alleg4)</p>

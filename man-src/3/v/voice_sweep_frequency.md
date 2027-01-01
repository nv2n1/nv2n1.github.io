---
title: "voice_sweep_frequency(3)"
name: "voice_sweep_frequency"
section: "3"
letter: "v"
url: "/docs/linux/man/3-voice_sweep_frequency/"
description: "voice_sweep_frequency – Starts a frequency sweep for a voice. Allegro game programming library."
---

<p>voice_sweep_frequency – Starts a frequency sweep for a voice. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void voice_sweep_frequency(int voice, int time, int endfreq);</code></pre><h2>DESCRIPTION</h2>
<p>Starts a frequency sweep (glissando) from the current pitch to the specified ending pitch, lasting for time milliseconds.</p>
 <h2>SEE ALSO</h2>
<p><b>voice_set_frequency</b>(3alleg4)</p>

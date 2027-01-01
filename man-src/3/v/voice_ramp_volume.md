---
title: "voice_ramp_volume(3)"
name: "voice_ramp_volume"
section: "3"
letter: "v"
url: "/docs/linux/man/3-voice_ramp_volume/"
description: "voice_ramp_volume – Starts a volume ramp for a voice. Allegro game programming library."
---

<p>voice_ramp_volume – Starts a volume ramp for a voice. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void voice_ramp_volume(int voice, int time, int endvol);</code></pre><h2>DESCRIPTION</h2>
<p>Starts a volume ramp (crescendo or diminuendo) from the current volume to the specified ending volume, lasting for time milliseconds. The volume is a value in the range 0-255.</p>
 <h2>SEE ALSO</h2>
<p><b>voice_set_volume</b>(3alleg4)</p>

---
title: "voice_get_volume(3)"
name: "voice_get_volume"
section: "3"
letter: "v"
url: "/docs/linux/man/3-voice_get_volume/"
description: "voice_get_volume – Returns the current volume of the voice. Allegro game programming library."
---

<p>voice_get_volume – Returns the current volume of the voice. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int voice_get_volume(int voice);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the current volume of the voice, range 0-255. Otherwise it returns -1 if that cannot be determined (because it has finished or been preempted by a different sound).</p>
 <h2>SEE ALSO</h2>
<p><b>voice_set_volume</b>(3alleg4)</p>

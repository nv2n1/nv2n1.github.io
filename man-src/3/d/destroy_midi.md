---
title: "destroy_midi(3)"
name: "destroy_midi"
section: "3"
letter: "d"
url: "/docs/linux/man/3-destroy_midi/"
description: "destroy_midi – Destroys a MIDI structure when you are done with it. Allegro game programming library."
---

<p>destroy_midi – Destroys a MIDI structure when you are done with it. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void destroy_midi(MIDI *midi);</code></pre><h2>DESCRIPTION</h2>
<p>Destroys a MIDI structure when you are done with it. It is safe to call this even when the MIDI file might be playing, because it checks and will kill it off if it is active. Use this to avoid memory leaks in your program.</p>
 <h2>SEE ALSO</h2>
<p><b>load_midi</b>(3alleg4), <b>exmidi</b>(3alleg4)</p>

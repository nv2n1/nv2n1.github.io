---

title: "midi_out(3)"
name: "midi_out"
section: "3"
letter: "m"
url: "/docs/linux/man/3-midi_out/"
description: "midi_out – Streams a block of MIDI commands into the player. Allegro game programming library."
---

<p>midi_out – Streams a block of MIDI commands into the player. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void midi_out(unsigned char *data, int length);</code></pre><h2>DESCRIPTION</h2>
<p>Streams a block of MIDI commands into the player in real-time, allowing you to trigger notes, jingles, etc, over the top of whatever MIDI file is currently playing.</p>
 <h2>SEE ALSO</h2>
<p><b>install_sound</b>(3alleg4), <b>load_midi_patches</b>(3alleg4), <b>midi_recorder</b>(3alleg4)</p>

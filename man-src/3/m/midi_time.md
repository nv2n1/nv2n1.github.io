---

title: "midi_time(3)"
name: "midi_time"
section: "3"
letter: "m"
url: "/docs/linux/man/3-midi_time/"
description: "midi_time – The current position in the MIDI file, in seconds. Allegro game programming library."
---

<p>midi_time – The current position in the MIDI file, in seconds. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern volatile long midi_time;</code></pre><h2>DESCRIPTION</h2>
<p>Contains the position in seconds in the currently playing midi. This is useful if you want to display the current song position in seconds, not as beat number.</p>
 <h2>SEE ALSO</h2>
<p><b>play_midi</b>(3alleg4), <b>midi_pos</b>(3alleg4), <b>get_midi_length</b>(3alleg4), <b>exmidi</b>(3alleg4)</p>

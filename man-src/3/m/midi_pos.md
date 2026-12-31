---

title: "midi_pos(3)"
name: "midi_pos"
section: "3"
letter: "m"
url: "/docs/linux/man/3-midi_pos/"
description: "midi_pos – Stores the current position in the MIDI file. Allegro game programming library."
---

<p>midi_pos – Stores the current position in the MIDI file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern volatile long midi_pos;</code></pre><h2>DESCRIPTION</h2>
<p>Stores the current position (beat number) in the MIDI file, or contains a negative number if no music is currently playing. Useful for synchronising animations with the music, and for checking whether a MIDI file has finished playing.</p>
 <h2>SEE ALSO</h2>
<p><b>play_midi</b>(3alleg4), <b>midi_msg_callback</b>(3alleg4), <b>exmidi</b>(3alleg4)</p>

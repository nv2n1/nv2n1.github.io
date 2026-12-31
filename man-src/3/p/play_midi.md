---
title: "play_midi(3)"
name: "play_midi"
section: "3"
letter: "p"
url: "/docs/linux/man/3-play_midi/"
description: "play_midi – Starts playing the specified MIDI file. Allegro game programming library."
---

<p>play_midi – Starts playing the specified MIDI file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int play_midi(MIDI *midi, int loop);</code></pre><h2>DESCRIPTION</h2>
<p>Starts playing the specified MIDI file, first stopping whatever music was previously playing. If the loop flag is set to non-zero, the data will be repeated until replaced with something else, otherwise it will stop at the end of the file. Passing a NULL pointer will stop whatever music is currently playing.</p> <h2>RETURN VALUE</h2>
<p>Returns non-zero if an error occurs (this may happen if a patch-caching wavetable driver is unable to load the required samples, or at least it might in the future when somebody writes some patch-caching wavetable drivers :-)</p>
 <h2>SEE ALSO</h2>
<p><b>install_sound</b>(3alleg4), <b>load_midi</b>(3alleg4), <b>play_looped_midi</b>(3alleg4), <b>stop_midi</b>(3alleg4), <b>midi_pause</b>(3alleg4), <b>midi_seek</b>(3alleg4), <b>midi_pos</b>(3alleg4), <b>midi_time</b>(3alleg4), <b>midi_msg_callback</b>(3alleg4), <b>exmidi</b>(3alleg4)</p>

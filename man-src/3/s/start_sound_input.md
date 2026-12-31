---
title: "start_sound_input(3)"
name: "start_sound_input"
section: "3"
letter: "s"
url: "/docs/linux/man/3-start_sound_input/"
description: "start_sound_input – Starts recording in the specified format. Allegro game programming library."
---

<p>start_sound_input – Starts recording in the specified format. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int start_sound_input(int rate, int bits, int stereo);</code></pre><h2>DESCRIPTION</h2>
<p>Starts recording in the specified format, suspending audio playback as necessary if the card is not full duplex.</p> <h2>RETURN VALUE</h2>
<p>Returns the buffer size in bytes if successful, or zero on error.</p>
 <h2>SEE ALSO</h2>
<p><b>install_sound_input</b>(3alleg4), <b>read_sound_input</b>(3alleg4), <b>stop_sound_input</b>(3alleg4), <b>digi_recorder</b>(3alleg4), <b>set_sound_input_source</b>(3alleg4), <b>get_sound_input_cap_parm</b>(3alleg4), <b>get_sound_input_cap_bits</b>(3alleg4), <b>get_sound_input_cap_rate</b>(3alleg4), <b>get_sound_input_cap_stereo</b>(3alleg4)</p>

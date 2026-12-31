---

title: "get_hardware_volume(3)"
name: "get_hardware_volume"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_hardware_volume/"
description: "get_hardware_volume – Retrieves the hardware sound output volume. Allegro game programming library."
---

<p>get_hardware_volume – Retrieves the hardware sound output volume. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void get_hardware_volume(int *digi_volume, int *midi_volume);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the hardware sound output volume, both for digital samples and MIDI playback, as integers from 0 to 255, or -1 if the information is not available. Parameters digi_volume and midi_volume must be valid pointers to int, or NULL if not interested in specific value.</p>
 <h2>SEE ALSO</h2>
<p><b>set_hardware_volume</b>(3alleg4), <b>get_volume</b>(3alleg4)</p>

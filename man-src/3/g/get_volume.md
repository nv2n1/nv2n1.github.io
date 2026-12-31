---

title: "get_volume(3)"
name: "get_volume"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_volume/"
description: "get_volume – Retrieves the global sound output volume. Allegro game programming library."
---

<p>get_volume – Retrieves the global sound output volume. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void get_volume(int *digi_volume, int *midi_volume);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the global sound output volume, both for digital samples and MIDI playback, as integers from 0 to 255. Parameters digi_volume and midi_volume must be valid pointers to int, or NULL if not interested in specific value.</p>
 <h2>SEE ALSO</h2>
<p><b>set_volume</b>(3alleg4), <b>get_hardware_volume</b>(3alleg4)</p>

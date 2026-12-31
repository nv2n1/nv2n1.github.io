---
title: "set_hardware_volume(3)"
name: "set_hardware_volume"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_hardware_volume/"
description: "set_hardware_volume – Alters the hardware sound output volume. Allegro game programming library."
---

<p>set_hardware_volume – Alters the hardware sound output volume. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_hardware_volume(int digi_volume, int midi_volume);</code></pre><h2>DESCRIPTION</h2>
<p>Alters the hardware sound output volume. Specify volumes for both digital samples and MIDI playback, as integers from 0 to 255, or pass a negative value to leave one of the settings unchanged. Values bigger than 255 will be reduced to 255. This routine will use the hardware mixer to control the volume if it exists (i.e. the volume of all the applications on your machine will be affected), otherwise do nothing.</p>
 <h2>SEE ALSO</h2>
<p><b>install_sound</b>(3alleg4), <b>set_volume</b>(3alleg4)</p>

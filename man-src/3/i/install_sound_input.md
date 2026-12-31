---

title: "install_sound_input(3)"
name: "install_sound_input"
section: "3"
letter: "i"
url: "/docs/linux/man/3-install_sound_input/"
description: "install_sound_input – Initialises the sound recorder module. Allegro game programming library."
---

<p>install_sound_input – Initialises the sound recorder module. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int install_sound_input(int digi, int midi);</code></pre><h2>DESCRIPTION</h2>
<p>Initialises the sound recorder module. You must install the normal sound playback system before calling this routine. The two card parameters should use the same constants as install_sound(), including DIGI_NONE and MIDI_NONE to disable parts of the module, or DIGI_AUTODETECT and MIDI_AUTODETECT to guess the hardware.</p> <h2>RETURN VALUE</h2>
<p>This function returns zero on success, and any other value if the machine or driver doesn't support sound recording.</p>
 <h2>SEE ALSO</h2>
<p><b>install_sound</b>(3alleg4), <b>start_sound_input</b>(3alleg4), <b>midi_recorder</b>(3alleg4)</p>

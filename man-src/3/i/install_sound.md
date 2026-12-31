---

title: "install_sound(3)"
name: "install_sound"
section: "3"
letter: "i"
url: "/docs/linux/man/3-install_sound/"
description: "install_sound – Initialises the sound module. Allegro game programming library."
---

<p>install_sound – Initialises the sound module. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int install_sound(int digi, int midi, const char *cfg_path);</code></pre><h2>DESCRIPTION</h2>
<p>Initialises the sound module. You should normally pass DIGI_AUTODETECT and MIDI_AUTODETECT as the driver parameters to this function, in which case Allegro will read hardware settings from the current configuration file. This allows the user to select different values with the setup utility: see the config section for details. Alternatively, see the platform specific documentation for a list of the available drivers. The cfg_path parameter is only present for compatibility with previous versions of Allegro, and has no effect on anything.</p> <h2>RETURN VALUE</h2>
<p>Returns zero if the sound is successfully installed, and -1 on failure. If it fails it will store a description of the problem in allegro_error.</p>
 <h2>SEE ALSO</h2>
<p><b>remove_sound</b>(3alleg4), <b>reserve_voices</b>(3alleg4), <b>detect_digi_driver</b>(3alleg4), <b>detect_midi_driver</b>(3alleg4), <b>set_volume</b>(3alleg4), <b>play_sample</b>(3alleg4), <b>play_midi</b>(3alleg4), <b>play_audio_stream</b>(3alleg4), <b>install_sound_input</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>set_mixer_quality</b>(3alleg4), <b>exmidi</b>(3alleg4), <b>exsample</b>(3alleg4), <b>exsprite</b>(3alleg4), <b>exstream</b>(3alleg4)</p>

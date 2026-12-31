---

title: "load_midi_patches(3)"
name: "load_midi_patches"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_midi_patches/"
description: "load_midi_patches – Forces the MIDI driver to load a set of patches. Allegro game programming library."
---

<p>load_midi_patches – Forces the MIDI driver to load a set of patches. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int load_midi_patches();</code></pre><h2>DESCRIPTION</h2>
<p>Forces the MIDI driver to load the entire set of patches ready for use. You will not normally need to call this, because Allegro automatically loads whatever data is required for the current MIDI file, but you must call it before sending any program change messages via the midi_out() command.</p> <h2>RETURN VALUE</h2>
<p>Returns non-zero if an error occurred.</p>
 <h2>SEE ALSO</h2>
<p><b>install_sound</b>(3alleg4), <b>midi_out</b>(3alleg4)</p>

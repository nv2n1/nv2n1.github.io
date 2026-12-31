---

title: "midi_recorder(3)"
name: "midi_recorder"
section: "3"
letter: "m"
url: "/docs/linux/man/3-midi_recorder/"
description: "midi_recorder – Hook notifying you when new MIDI data becomes available. Allegro game programming library."
---

<p>midi_recorder – Hook notifying you when new MIDI data becomes available. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern void (*midi_recorder)(unsigned char data);</code></pre><h2>DESCRIPTION</h2>
<p>If set, this function is called by the MIDI input driver whenever a new byte of MIDI data becomes available. It runs in an interrupt context, so it must execute very quickly and all the code/data must be locked. This currently works only under DOS and Windows.</p>

 <h2>SEE ALSO</h2>
<p><b>install_sound_input</b>(3alleg4), <b>midi_out</b>(3alleg4)</p>

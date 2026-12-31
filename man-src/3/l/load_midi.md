---

title: "load_midi(3)"
name: "load_midi"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_midi/"
description: "load_midi – Loads a MIDI file. Allegro game programming library."
---

<p>load_midi – Loads a MIDI file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
MIDI *load_midi(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Loads a MIDI file (handles both format 0 and format 1). Example:</p>

<pre>   MIDI *music;
   music = load_midi(&quot;backmus.mid&quot;);
   if (!music)
      abort_on_error(&quot;Couldn't load background music!&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a MIDI structure, or NULL on error. Remember to free this MIDI file later to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>destroy_midi</b>(3alleg4), <b>play_midi</b>(3alleg4), <b>get_midi_length</b>(3alleg4), <b>exmidi</b>(3alleg4)</p>

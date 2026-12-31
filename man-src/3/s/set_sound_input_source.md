---
title: "set_sound_input_source(3)"
name: "set_sound_input_source"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_sound_input_source/"
description: "set_sound_input_source – Selects the audio input source. Allegro game programming library."
---

<p>set_sound_input_source – Selects the audio input source. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int set_sound_input_source(int source);</code></pre><h2>DESCRIPTION</h2>
<p>Selects the audio input source. The parameter should be one of the values:</p>

<pre>   SOUND_INPUT_MIC
   SOUND_INPUT_LINE
   SOUND_INPUT_CD</pre> <h2>RETURN VALUE</h2>
<p>The function returns zero on success, or -1 if the hardware does not provide an input select register (ie. you have no control over the input source).</p>
 <h2>SEE ALSO</h2>
<p><b>start_sound_input</b>(3alleg4)</p>

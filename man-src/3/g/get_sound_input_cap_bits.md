---

title: "get_sound_input_cap_bits(3)"
name: "get_sound_input_cap_bits"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_sound_input_cap_bits/"
description: "get_sound_input_cap_bits – Checks which audio input sample formats are supported. Allegro game programming library."
---

<p>get_sound_input_cap_bits – Checks which audio input sample formats are supported. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int get_sound_input_cap_bits();</code></pre><h2>DESCRIPTION</h2>
<p>Checks which sample formats are supported by the current audio input driver, returning one of the bitfield values:</p>

<pre>   0 = audio input not supported
   8 = eight bit audio input is supported
   16 = sixteen bit audio input is supported
   24 = both eight and sixteen bit audio input are supported</pre><p>Example:</p>
<pre>   cap = get_sound_input_cap_bits();
   if (cap == 0) {
      /* Ugh, no audio input supported? */
   } else {
      if (cap &amp; 8) {
         /* We have eight bit audio input. */
      }
      if (cap &amp; 16) {
         /* We have sixteen bit audio input. */
      }
   }</pre>
 <h2>SEE ALSO</h2>
<p><b>start_sound_input</b>(3alleg4), <b>get_sound_input_cap_parm</b>(3alleg4), <b>get_sound_input_cap_rate</b>(3alleg4), <b>get_sound_input_cap_stereo</b>(3alleg4)</p>

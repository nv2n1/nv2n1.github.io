---

title: "get_sound_input_cap_rate(3)"
name: "get_sound_input_cap_rate"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_sound_input_cap_rate/"
description: "get_sound_input_cap_rate – Returns the maximum sample frequency for recording. Allegro game programming library."
---

<p>get_sound_input_cap_rate – Returns the maximum sample frequency for recording. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int get_sound_input_cap_rate(int bits, int stereo);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the maximum possible sample frequency for recording in the specified format, or zero if these settings are not supported. The bits parameter is the number of bits of the audio, and stereo is a boolean parameter. Pass zero for mono, non-zero for stereo input. Example:</p>

<pre>   int max_freq;
   ...
   /* What frequency can we record 8 bits mono at? */
   max_freq = get_sound_input_cap_rate(8, 0);
   if (max_freq &gt; 22000) {
      /* Ok, 22KHz and above is good enough. */
   }</pre>
 <h2>SEE ALSO</h2>
<p><b>start_sound_input</b>(3alleg4), <b>get_sound_input_cap_parm</b>(3alleg4), <b>get_sound_input_cap_bits</b>(3alleg4), <b>get_sound_input_cap_stereo</b>(3alleg4)</p>

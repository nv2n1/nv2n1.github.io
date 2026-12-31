---

title: "get_sound_input_cap_parm(3)"
name: "get_sound_input_cap_parm"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_sound_input_cap_parm/"
description: "get_sound_input_cap_parm – Detects if the specified recording parameters are supported. Allegro game programming library."
---

<p>get_sound_input_cap_parm – Detects if the specified recording parameters are supported. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int get_sound_input_cap_parm(int rate, int bits, int stereo);</code></pre><h2>DESCRIPTION</h2>
<p>Checks whether the specified recording frequency, number of bits, and mono/stereo mode are supported (and how) by the current audio driver.</p> <h2>RETURN VALUE</h2>
<p>The function returns one of the following possible values:</p>

<pre>   0  = It is impossible to record in this format.
   1  = Recording is possible, but audio output
        will be suspended.
   2  = Recording is possible at the same time as
        playing other sounds (full duplex sound card).
   -n = Sampling rate not supported, but rate 'n'
        would work instead.</pre>
 <h2>SEE ALSO</h2>
<p><b>start_sound_input</b>(3alleg4), <b>get_sound_input_cap_bits</b>(3alleg4), <b>get_sound_input_cap_rate</b>(3alleg4), <b>get_sound_input_cap_stereo</b>(3alleg4)</p>

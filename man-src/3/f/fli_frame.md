---

title: "fli_frame(3)"
name: "fli_frame"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fli_frame/"
description: "fli_frame – Stores the current frame number of the animation. Allegro game programming library."
---

<p>fli_frame – Stores the current frame number of the animation. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern int fli_frame;</code></pre><h2>DESCRIPTION</h2>
<p>Global variable containing the current frame number in the FLI file. This is useful for synchronising other events with the animation, for instance you could check it in a play_fli() callback function and use it to trigger a sample at a particular point. Example:</p>

<pre>   while (next_fli_frame(0) == FLI_OK) {
      if (fli_frame == 345)
         play_sample(trumpet_sound, 255, 128, 1000, 0);
      /* Rest some time until next frame... */
   }</pre>
 <h2>SEE ALSO</h2>
<p><b>play_fli</b>(3alleg4), <b>play_memory_fli</b>(3alleg4), <b>next_fli_frame</b>(3alleg4)</p>

---

title: "fli_timer(3)"
name: "fli_timer"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fli_timer/"
description: "fli_timer – Global variable for timing FLI playback. Allegro game programming library."
---

<p>fli_timer – Global variable for timing FLI playback. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern volatile int fli_timer;</code></pre><h2>DESCRIPTION</h2>
<p>Global variable for timing FLI playback. When you open an FLI file, a timer interrupt is installed which increments this variable every time a new frame should be displayed. Calling next_fli_frame() decrements it, so you can test it and know that it is time to display a new frame if it is greater than zero. Example:</p>

<pre>   while (next_fli_frame(0) == FLI_OK) {
      /* Do stuff, like play audio stream
         or check keys to skip animation. */
      /* Rest some time until next frame... */
      while (fli_timer &lt;= 0)
         rest(0);
   }</pre>

 <h2>SEE ALSO</h2>
<p><b>install_timer</b>(3alleg4), <b>next_fli_frame</b>(3alleg4)</p>

---
title: "next_fli_frame(3)"
name: "next_fli_frame"
section: "3"
letter: "n"
url: "/docs/linux/man/3-next_fli_frame/"
description: "next_fli_frame – Reads the next frame of the current animation file. Allegro game programming library."
---

<p>next_fli_frame – Reads the next frame of the current animation file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int next_fli_frame(int loop);</code></pre><h2>DESCRIPTION</h2>
<p>Reads the next frame of the current animation file. If `loop' is not zero, the player will cycle when it reaches the end of the file, otherwise it will return FLI_EOF. The frame is read into the global variables fli_bitmap and fli_palette. Example:</p>

<pre>   while (next_fli_frame(0) == FLI_OK) {
      /* Do stuff, like play audio stream
         or check keys to skip animation. */
      /* Rest some time until next frame... */
   }</pre> <h2>RETURN VALUE</h2>
<p>Returns FLI_OK on success, FLI_ERROR or FLI_NOT_OPEN on error, and FLI_EOF on reaching the end of the file.</p>
 <h2>SEE ALSO</h2>
<p><b>open_fli</b>(3alleg4), <b>fli_bitmap</b>(3alleg4), <b>fli_palette</b>(3alleg4), <b>fli_timer</b>(3alleg4), <b>fli_frame</b>(3alleg4)</p>

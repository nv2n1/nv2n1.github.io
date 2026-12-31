---

title: "enable_triple_buffer(3)"
name: "enable_triple_buffer"
section: "3"
letter: "e"
url: "/docs/linux/man/3-enable_triple_buffer/"
description: "enable_triple_buffer – Enables triple buffering. Allegro game programming library."
---

<p>enable_triple_buffer – Enables triple buffering. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int enable_triple_buffer();</code></pre><h2>DESCRIPTION</h2>
<p>If the GFX_CAN_TRIPLE_BUFFER bit of the gfx_capabilities field is not set, you can attempt to enable it by calling this function. In particular if you are running in mode-X in a clean DOS environment, this routine will enable the timer retrace simulator, which will activate the triple buffering functions.</p> <h2>RETURN VALUE</h2>
<p>Returns zero if triple buffering is enabled, -1 otherwise.</p>
 <h2>SEE ALSO</h2>
<p><b>gfx_capabilities</b>(3alleg4), <b>request_scroll</b>(3alleg4), <b>request_video_bitmap</b>(3alleg4), <b>ex3buf</b>(3alleg4), <b>exupdate</b>(3alleg4)</p>

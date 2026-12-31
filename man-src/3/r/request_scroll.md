---
title: "request_scroll(3)"
name: "request_scroll"
section: "3"
letter: "r"
url: "/docs/linux/man/3-request_scroll/"
description: "request_scroll – Queues a hardware scroll request with triple buffering. Allegro game programming library."
---

<p>request_scroll – Queues a hardware scroll request with triple buffering. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int request_scroll(int x, int y);</code></pre><h2>DESCRIPTION</h2>
<p>This function is used for triple buffering. It requests a hardware scroll to the specified position, but returns immediately rather than waiting for a retrace. The scroll will then take place during the next vertical retrace, but you can carry on running other code in the meantime and use the poll_scroll() routine to detect when the flip has actually taken place.</p>
<p>Triple buffering is only possible with certain drivers: you can look at the GFX_CAN_TRIPLE_BUFFER bit in the gfx_capabilities flag to see if it will work with the current driver.</p> <h2>RETURN VALUE</h2>
<p>This function returns zero on success, non-zero otherwise.</p>
 <h2>SEE ALSO</h2>
<p><b>poll_scroll</b>(3alleg4), <b>request_video_bitmap</b>(3alleg4), <b>gfx_capabilities</b>(3alleg4), <b>scroll_screen</b>(3alleg4)</p>

---
title: "request_video_bitmap(3)"
name: "request_video_bitmap"
section: "3"
letter: "r"
url: "/docs/linux/man/3-request_video_bitmap/"
description: "request_video_bitmap – Triple buffering page flip request. Allegro game programming library."
---

<p>request_video_bitmap – Triple buffering page flip request. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int request_video_bitmap(BITMAP *bitmap);</code></pre><h2>DESCRIPTION</h2>
<p>This function is used for triple buffering. It requests a page flip to display the specified video bitmap object, but returns immediately rather than waiting for a retrace. The flip will then take place during the next vertical retrace, but you can carry on running other code in the meantime and use the poll_scroll() routine to detect when the flip has actually taken place. Triple buffering is only possible on certain hardware: see the comments about request_scroll(). Example:</p>

<pre>   int current_page;
   BITMAP *video_page[3];
   ...
   /* Create pages for page flipping */
   video_page[0] = create_video_bitmap(SCREEN_W, SCREEN_H);
   video_page[1] = create_video_bitmap(SCREEN_W, SCREEN_H);
   video_page[2] = create_video_bitmap(SCREEN_W, SCREEN_H);
   current_page = 0;
   ...
   /* draw the screen and flip pages */
   draw_screen(video_page[current_page]);
   do {
   } while (poll_scroll());
   request_video_bitmap(video_page[current_page]);
   current_page = (current_page+1)%3;
   ...</pre> <h2>RETURN VALUE</h2>
<p>Returns zero on success and non-zero on failure.</p>
 <h2>SEE ALSO</h2>
<p><b>poll_scroll</b>(3alleg4), <b>request_scroll</b>(3alleg4), <b>gfx_capabilities</b>(3alleg4), <b>create_video_bitmap</b>(3alleg4), <b>scroll_screen</b>(3alleg4), <b>ex3buf</b>(3alleg4), <b>exupdate</b>(3alleg4)</p>

---
title: "show_video_bitmap(3)"
name: "show_video_bitmap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-show_video_bitmap/"
description: "show_video_bitmap – Flips the hardware screen to use the specified page. Allegro game programming library."
---

<p>show_video_bitmap – Flips the hardware screen to use the specified page. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int show_video_bitmap(BITMAP *bitmap);</code></pre><h2>DESCRIPTION</h2>
<p>Attempts to page flip the hardware screen to display the specified video bitmap object, which must be the same size as the physical screen, and should have been obtained by calling the create_video_bitmap() function.</p>
<p>Allegro will handle any necessary vertical retrace synchronisation when page flipping, so you don't need to call vsync() before it. This means that show_video_bitmap() has the same time delay effects as vsync() by default. This can be adjusted with the &quot;disable_vsync&quot; config key in the [graphics] section of allegro.cfg. Example:</p>

<pre>   int current_page;
   BITMAP *video_page[2];
   ...
   /* Create pages for page flipping */
   video_page[0] = create_video_bitmap(SCREEN_W, SCREEN_H);
   video_page[1] = create_video_bitmap(SCREEN_W, SCREEN_H);
   current_page = 0;
   ...
   /* draw the screen and flip pages */
   draw_screen(video_page[current_page]);
   show_video_bitmap(video_page[current_page]);
   current_page = (current_page+1)%2;
   ...</pre> <h2>RETURN VALUE</h2>
<p>Returns zero on success and non-zero on failure.</p>
 <h2>SEE ALSO</h2>
<p><b>scroll_screen</b>(3alleg4), <b>create_video_bitmap</b>(3alleg4), <b>exaccel</b>(3alleg4), <b>exflip</b>(3alleg4), <b>exupdate</b>(3alleg4)</p>

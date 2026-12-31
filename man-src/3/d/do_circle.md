---

title: "do_circle(3)"
name: "do_circle"
section: "3"
letter: "d"
url: "/docs/linux/man/3-do_circle/"
description: "do_circle – Calculates all the points in a circle. Allegro game programming library."
---

<p>do_circle – Calculates all the points in a circle. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void do_circle(BITMAP *bmp, int x, int y, int radius, int d, void (*proc)(BITMAP *bmp, int x, int y, int d));</code></pre><h2>DESCRIPTION</h2>
<p>Calculates all the points in a circle around point (x, y) with radius r, calling the supplied function for each one. This will be passed a copy of the bmp parameter, the x and y position, and a copy of the d parameter, so it is suitable for use with putpixel(). Example:</p>

<pre>   void draw_explosion_ring(BITMAP *bmp, int x, int y, int d)
   {
      ...
   }
   
      do_circle(screen, SCREEN_W/2, SCREEN_H/2,
                SCREEN_H/16, flame_color,
                draw_explosion_ring);</pre>
 <h2>SEE ALSO</h2>
<p><b>do_ellipse</b>(3alleg4), <b>do_arc</b>(3alleg4), <b>do_line</b>(3alleg4), <b>circle</b>(3alleg4), <b>circlefill</b>(3alleg4)</p>

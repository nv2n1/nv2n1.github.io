---

title: "do_arc(3)"
name: "do_arc"
section: "3"
letter: "d"
url: "/docs/linux/man/3-do_arc/"
description: "do_arc – Calculates all the points in a circular arc. Allegro game programming library."
---

<p>do_arc – Calculates all the points in a circular arc. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void do_arc(BITMAP *bmp, int x, int y, fixed a1, fixed a2, int r, int d, void (*proc)(BITMAP *bmp, int x, int y, int d));</code></pre><h2>DESCRIPTION</h2>
<p>Calculates all the points in a circular arc around point (x, y) with radius r, calling the supplied function for each one. This will be passed a copy of the bmp parameter, the x and y position, and a copy of the d parameter, so it is suitable for use with putpixel(). The arc will be plotted in an anticlockwise direction starting from the angle a1 and ending when it reaches a2. These values are specified in 16.16 fixed point format, with 256 equal to a full circle, 64 a right angle, etc. Zero is to the right of the centre point, and larger values rotate anticlockwise from there. Example:</p>

<pre>   void draw_explosion_ring(BITMAP *bmp, int x, int y, int d)
   {
      ...
   }
      do_arc(screen, SCREEN_W/2, SCREEN_H/2,
          itofix(-21), itofix(43), 50, flame_color,
          draw_explosion_ring);</pre>
 <h2>SEE ALSO</h2>
<p><b>do_circle</b>(3alleg4), <b>do_ellipse</b>(3alleg4), <b>do_line</b>(3alleg4), <b>arc</b>(3alleg4)</p>

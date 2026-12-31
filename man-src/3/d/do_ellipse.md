---

title: "do_ellipse(3)"
name: "do_ellipse"
section: "3"
letter: "d"
url: "/docs/linux/man/3-do_ellipse/"
description: "do_ellipse – Calculates all the points in an ellipse. Allegro game programming library."
---

<p>do_ellipse – Calculates all the points in an ellipse. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void do_ellipse(BITMAP *bmp, int x, int y, int rx, ry, int d, void (*proc)(BITMAP *bmp, int x, int y, int d));</code></pre><h2>DESCRIPTION</h2>
<p>Calculates all the points in an ellipse around point (x, y) with radius rx and ry, calling the supplied function for each one. This will be passed a copy of the bmp parameter, the x and y position, and a copy of the d parameter, so it is suitable for use with putpixel(). Example:</p>

<pre>   void draw_explosion_ring(BITMAP *bmp, int x, int y, int d)
   {
      ...
   }
   
      do_ellipse(screen, SCREEN_W/2, SCREEN_H/2,
                SCREEN_H/16, SCREEN_H/32, flame_color,
                draw_explosion_ring);</pre>
 <h2>SEE ALSO</h2>
<p><b>do_circle</b>(3alleg4), <b>do_arc</b>(3alleg4), <b>do_line</b>(3alleg4), <b>ellipse</b>(3alleg4), <b>ellipsefill</b>(3alleg4)</p>

---

title: "do_line(3)"
name: "do_line"
section: "3"
letter: "d"
url: "/docs/linux/man/3-do_line/"
description: "do_line – Calculates all the points along a line. Allegro game programming library."
---

<p>do_line – Calculates all the points along a line. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void do_line(BITMAP *bmp, int x1, y1, x2, y2, int d, void (*proc)(BITMAP *bmp, int x, int y, int d));</code></pre><h2>DESCRIPTION</h2>
<p>Calculates all the points along a line from point (x1, y1) to (x2, y2), calling the supplied function for each one. This will be passed a copy of the bmp parameter, the x and y position, and a copy of the d parameter, so it is suitable for use with putpixel(). Example:</p>

<pre>   void draw_dust_particle(BITMAP *bmp, int x, int y, int d)
   {
      ...
   }
   
      do_line(screen, 0, 0, SCREEN_W-1, SCREEN_H-2,
              dust_strength, draw_dust_particle);</pre>
 <h2>SEE ALSO</h2>
<p><b>do_circle</b>(3alleg4), <b>do_ellipse</b>(3alleg4), <b>do_arc</b>(3alleg4), <b>line</b>(3alleg4)</p>

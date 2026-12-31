---

title: "exspline(3)"
name: "exspline"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exspline/"
description: "exspline – Constructing smooth movement paths from spline curves. Allegro game programming library."
---

<p>exspline – Constructing smooth movement paths from spline curves. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exspline</p><h2>DESCRIPTION</h2>
<p>This program demonstrates the use of spline curves to create smooth paths connecting a number of node points. This can be useful for constructing realistic motion and animations.</p>
<p>The technique is to connect the series of guide points p1..p(n) with spline curves from p1-p2, p2-p3, etc. Each spline must pass though both of its guide points, so they must be used as the first and fourth of the spline control points. The fun bit is coming up with sensible values for the second and third spline control points, such that the spline segments will have equal gradients where they meet. I came up with the following solution:</p>
<p>For each guide point p(n), calculate the desired tangent to the curve at that point. I took this to be the vector p(n-1) -&gt; p(n+1), which can easily be calculated with the inverse tangent function, and gives decent looking results. One implication of this is that two dummy guide points are needed at each end of the curve, which are used in the tangent calculations but not connected to the set of splines.</p>
<p>Having got these tangents, it becomes fairly easy to calculate the spline control points. For a spline between guide points p(a) and p(b), the second control point should lie along the positive tangent from p(a), and the third control point should lie along the negative tangent from p(b). How far they are placed along these tangents controls the shape of the curve: I found that applying a 'curviness' scaling factor to the distance between p(a) and p(b) works well.</p>
<p>One thing to note about splines is that the generated points are not all equidistant. Instead they tend to bunch up nearer to the ends of the spline, which means you will need to apply some fudges to get an object to move at a constant speed. On the other hand, in situations where the curve has a noticeable change of direction at each guide point, the effect can be quite nice because it makes the object slow down for the curve.</p>
 <h2>SEE ALSO</h2>
<p><b>END_OF_MAIN</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>acquire_screen</b>(3alleg4), <b>alert</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>calc_spline</b>(3alleg4), <b>circlefill</b>(3alleg4), <b>clear_keybuf</b>(3alleg4), <b>clear_to_color</b>(3alleg4), <b>desktop_palette</b>(3alleg4), <b>fixatan2</b>(3alleg4), <b>fixcos</b>(3alleg4), <b>fixed</b>(3alleg4), <b>fixmul</b>(3alleg4), <b>fixsin</b>(3alleg4), <b>fixsqrt</b>(3alleg4), <b>fixtof</b>(3alleg4), <b>fixtoi</b>(3alleg4), <b>font</b>(3alleg4), <b>ftofix</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_mouse</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>itofix</b>(3alleg4), <b>key</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>line</b>(3alleg4), <b>makecol</b>(3alleg4), <b>mouse_b</b>(3alleg4), <b>mouse_x</b>(3alleg4), <b>mouse_y</b>(3alleg4), <b>palette_color</b>(3alleg4), <b>poll_mouse</b>(3alleg4), <b>readkey</b>(3alleg4), <b>release_screen</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>show_mouse</b>(3alleg4), <b>spline</b>(3alleg4), <b>textout_centre_ex</b>(3alleg4), <b>textprintf_centre_ex</b>(3alleg4), <b>textprintf_ex</b>(3alleg4), <b>vsync</b>(3alleg4), <b>xor_mode</b>(3alleg4)</p>

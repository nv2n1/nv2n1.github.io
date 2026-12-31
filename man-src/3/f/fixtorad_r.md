---

title: "fixtorad_r(3)"
name: "fixtorad_r"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixtorad_r/"
description: "fixtorad_r – Constant to convert angles in fixed point format to radians. Allegro game programming library."
---

<p>fixtorad_r – Constant to convert angles in fixed point format to radians. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern const fixed fixtorad_r;</code></pre><h2>DESCRIPTION</h2>
<p>This constant gives a ratio which can be used to convert a fixed point number in binary angle format to a fixed point number in radians. Example:</p>

<pre>   fixed rad_angle, binary_angle;
   /* Set the binary angle to 90 degrees. */
   binary_angle = 64;
   /* Now convert to radians (about 1.57). */
   rad_angle = fixmul(binary_angle, fixtorad_r);</pre>
 <h2>SEE ALSO</h2>
<p><b>fixmul</b>(3alleg4), <b>radtofix_r</b>(3alleg4)</p>

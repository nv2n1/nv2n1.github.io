---
title: "radtofix_r(3)"
name: "radtofix_r"
section: "3"
letter: "r"
url: "/docs/linux/man/3-radtofix_r/"
description: "radtofix_r – Constant to convert radians to fixed point angles. Allegro game programming library."
---

<p>radtofix_r – Constant to convert radians to fixed point angles. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern const fixed radtofix_r;</code></pre><h2>DESCRIPTION</h2>
<p>This constant gives a ratio which can be used to convert a fixed point number in radians to a fixed point number in binary angle format. Example:</p>

<pre>   fixed rad_angle, binary_angle;
   ...
   binary_angle = fixmul(rad_angle, radtofix_r);</pre>
 <h2>SEE ALSO</h2>
<p><b>fixmul</b>(3alleg4), <b>fixtorad_r</b>(3alleg4)</p>

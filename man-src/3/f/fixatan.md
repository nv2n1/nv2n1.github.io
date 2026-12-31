---

title: "fixatan(3)"
name: "fixatan"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixatan/"
description: "fixatan – Fixed point inverse tangent lookup table. Allegro game programming library."
---

<p>fixatan – Fixed point inverse tangent lookup table. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
fixed fixatan(fixed x);</code></pre><h2>DESCRIPTION</h2>
<p>This function finds the inverse tangent of a value using a lookup table. The input value must be a fixed point radian. The inverse tangent is the value whose tangent is `x'. Example:</p>

<pre>   fixed result;
   
   /* Sets `result' to binary angle 13. */
   result = fixatan(ftofix(0.326));</pre> <h2>RETURN VALUE</h2>
<p>Returns the inverse tangent of a fixed point value, measured as a fixed point binary format angle.</p>

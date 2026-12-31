---

title: "fade_out(3)"
name: "fade_out"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fade_out/"
description: "fade_out – Gradually fades the palette to black. Allegro game programming library."
---

<p>fade_out – Gradually fades the palette to black. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void fade_out(int speed);</code></pre><h2>DESCRIPTION</h2>
<p>Fades gradually from the current palette to a black screen. The speed is from 1 (the slowest) up to 64 (instantaneous).</p>
<p>Note that this function will block your game while the fade is in effect, and it won't work right visually if you are not in an 8 bit color depth resolution.</p>
 <h2>SEE ALSO</h2>
<p><b>fade_in</b>(3alleg4), <b>fade_from</b>(3alleg4), <b>fade_interpolate</b>(3alleg4), <b>fade_in_range</b>(3alleg4), <b>ex12bit</b>(3alleg4)</p>

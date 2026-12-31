---

title: "fade_from(3)"
name: "fade_from"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fade_from/"
description: "fade_from – Gradually fades the palette between two others. Allegro game programming library."
---

<p>fade_from – Gradually fades the palette between two others. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void fade_from(const PALETTE source, const PALETTE dest, int speed);</code></pre><h2>DESCRIPTION</h2>
<p>Fades gradually from the source palette to the dest palette. The speed is from 1 (the slowest) up to 64 (instantaneous).</p>
<p>Note that this function will block your game while the fade is in effect, and it won't work right visually if you are not in an 8 bit color depth resolution.</p>
 <h2>SEE ALSO</h2>
<p><b>fade_in</b>(3alleg4), <b>fade_out</b>(3alleg4), <b>fade_interpolate</b>(3alleg4), <b>fade_from_range</b>(3alleg4)</p>

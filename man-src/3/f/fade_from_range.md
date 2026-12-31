---

title: "fade_from_range(3)"
name: "fade_from_range"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fade_from_range/"
description: "fade_from_range – Gradually fades a part of the palette between two others. Allegro game programming library."
---

<p>fade_from_range – Gradually fades a part of the palette between two others. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void fade_from_range(const PALETTE source, const PALETTE dest, int speed, int from, int to);</code></pre><h2>DESCRIPTION</h2>
<p>Gradually fades a part of the palette from the source palette to the dest palette. The speed is from 1 (the slowest) up to 64 (instantaneous). This routine only affects colors between from and to (inclusive: pass 0 and 255 to fade the entire palette).</p>
<p>Note that this function will block your game while the fade is in effect, and it won't work right visually if you are not in an 8 bit color depth resolution.</p>
 <h2>SEE ALSO</h2>
<p><b>fade_from</b>(3alleg4)</p>

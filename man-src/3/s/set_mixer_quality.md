---
title: "set_mixer_quality(3)"
name: "set_mixer_quality"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_mixer_quality/"
description: "set_mixer_quality – Sets the resampling quality of the mixer. Allegro game programming library."
---

<p>set_mixer_quality – Sets the resampling quality of the mixer. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_mixer_quality(int quality);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the resampling quality of the mixer. Valid values are the same as the `quality' config variable. Please read chapter &quot;Standard config variables&quot; for details. You can call this function at any point in your program, even before allegro_init().</p>
 <h2>SEE ALSO</h2>
<p><b>get_mixer_quality</b>(3alleg4)</p>

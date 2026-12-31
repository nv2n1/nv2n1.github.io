---
title: "reallocate_voice(3)"
name: "reallocate_voice"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reallocate_voice/"
description: "reallocate_voice – Switches the sample of an already-allocated voice. Allegro game programming library."
---

<p>reallocate_voice – Switches the sample of an already-allocated voice. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void reallocate_voice(int voice, const SAMPLE *spl);</code></pre><h2>DESCRIPTION</h2>
<p>Switches an already-allocated voice to use a different sample. Calling reallocate_voice(voice, sample) is equivalent to:</p>

<pre>   deallocate_voice(voice);
   voice = allocate_voice(sample);</pre>
 <h2>SEE ALSO</h2>
<p><b>allocate_voice</b>(3alleg4), <b>deallocate_voice</b>(3alleg4), <b>load_sample</b>(3alleg4)</p>

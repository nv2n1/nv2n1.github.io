---
title: "voice_check(3)"
name: "voice_check"
section: "3"
letter: "v"
url: "/docs/linux/man/3-voice_check/"
description: "voice_check – Checks whether a voice is currently allocated. Allegro game programming library."
---

<p>voice_check – Checks whether a voice is currently allocated. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
SAMPLE *voice_check(int voice);</code></pre><h2>DESCRIPTION</h2>
<p>Checks whether a voice is currently allocated.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the sample that the voice is using, or NULL if the voice is inactive (ie. it has been deallocated, or the release_voice() function has been called and the sample has then finished playing).</p>
 <h2>SEE ALSO</h2>
<p><b>allocate_voice</b>(3alleg4), <b>voice_start</b>(3alleg4), <b>voice_get_position</b>(3alleg4)</p>

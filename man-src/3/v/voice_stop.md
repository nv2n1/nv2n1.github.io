---
title: "voice_stop(3)"
name: "voice_stop"
section: "3"
letter: "v"
url: "/docs/linux/man/3-voice_stop/"
description: "voice_stop – Stops a voice. Allegro game programming library."
---

<p>voice_stop – Stops a voice. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void voice_stop(int voice);</code></pre><h2>DESCRIPTION</h2>
<p>Stops a voice, storing the current position and state so that it may later be resumed by calling voice_start().</p>
 <h2>SEE ALSO</h2>
<p><b>voice_start</b>(3alleg4), <b>deallocate_voice</b>(3alleg4), <b>release_voice</b>(3alleg4), <b>exstream</b>(3alleg4)</p>

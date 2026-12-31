---
title: "audiostream(3)"
name: "audiostream"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audiostream/"
description: "AUDIOSTREAM – Stores an audiostream. Allegro game programming library."
---

<p>AUDIOSTREAM – Stores an audiostream. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct AUDIOSTREAM</code></pre><h2>DESCRIPTION</h2>
<pre>   int voice;  - the hardware voice used for the sample
   </pre>
<p>A structure holding an audiostream, which is a convenience wrapper around a SAMPLE structure to double buffer sounds too big to fit into memory, or do clever things like generating the sound wave real time.</p>
<p>While you shouldn't modify directly the value of the voice, you can use all of the voice functions in chapter &quot;Digital sample routines&quot; to modify the properties of the sound, like the frequency.</p>
 <h2>SEE ALSO</h2>
<p><b>play_audio_stream</b>(3alleg4), <b>exstream</b>(3alleg4)</p>

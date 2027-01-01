---
title: "stop_sample(3)"
name: "stop_sample"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stop_sample/"
description: "stop_sample – Stops a sample from playing. Allegro game programming library."
---

<p>stop_sample – Stops a sample from playing. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void stop_sample(const SAMPLE *spl);</code></pre><h2>DESCRIPTION</h2>
<p>Stop a sample from playing, which is required if you have set a sample going in looped mode. If there are several copies of the sample playing, it will stop them all. You must still destroy the sample using destroy_sample().</p>
 <h2>SEE ALSO</h2>
<p><b>play_sample</b>(3alleg4), <b>destroy_sample</b>(3alleg4)</p>

---
title: "destroy_sample(3)"
name: "destroy_sample"
section: "3"
letter: "d"
url: "/docs/linux/man/3-destroy_sample/"
description: "destroy_sample – Destroys a sample structure when you are done with it. Allegro game programming library."
---

<p>destroy_sample – Destroys a sample structure when you are done with it. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void destroy_sample(SAMPLE *spl);</code></pre><h2>DESCRIPTION</h2>
<p>Destroys a sample structure when you are done with it. It is safe to call this even when the sample might be playing, because it checks and will kill it off if it is active. Use this to avoid memory leaks in your program.</p>
 <h2>SEE ALSO</h2>
<p><b>load_sample</b>(3alleg4), <b>exsample</b>(3alleg4)</p>

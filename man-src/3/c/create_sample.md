---

title: "create_sample(3)"
name: "create_sample"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_sample/"
description: "create_sample – Constructs a new sample structure of the specified type. Allegro game programming library."
---

<p>create_sample – Constructs a new sample structure of the specified type. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
SAMPLE *create_sample(int bits, int stereo, int freq, int len);</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a new sample structure of the specified type. Read chapter &quot;Structures and types defined by Allegro&quot; for an internal description of the SAMPLE structure. The `bits' parameter can be 8 or 16, `stereo' can be zero for mono samples and non-zero for stereo samples, `freq' is the frequency in hertz, and `len' is the number of samples you want to allocate for the full sound buffer.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the created sample, or NULL if the sample could not be created. Remember to free this sample later to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>load_sample</b>(3alleg4), <b>destroy_sample</b>(3alleg4)</p>

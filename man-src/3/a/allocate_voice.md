---

title: "allocate_voice(3)"
name: "allocate_voice"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allocate_voice/"
description: "allocate_voice – Allocates a sound card voice for a sample. Allegro game programming library."
---

<p>allocate_voice – Allocates a sound card voice for a sample. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int allocate_voice(const SAMPLE *spl);</code></pre><h2>DESCRIPTION</h2>
<p>Allocates a sound card voice and prepares it for playing the specified sample, setting up sensible default parameters (maximum volume, centre pan, no change of pitch, no looping). When you are finished with the voice you must free it by calling deallocate_voice() or release_voice(). Allegro can manage up to 256 simultaneous voices, but that limit may be lower due to hardware reasons.</p> <h2>RETURN VALUE</h2>
<p>Returns the voice number, or -1 if no voices are available.</p>
 <h2>SEE ALSO</h2>
<p><b>deallocate_voice</b>(3alleg4), <b>reallocate_voice</b>(3alleg4), <b>release_voice</b>(3alleg4), <b>load_sample</b>(3alleg4)</p>

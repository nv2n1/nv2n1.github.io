---
title: "play_sample(3)"
name: "play_sample"
section: "3"
letter: "p"
url: "/docs/linux/man/3-play_sample/"
description: "play_sample – Plays a sample. Allegro game programming library."
---

<p>play_sample – Plays a sample. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int play_sample(const SAMPLE *spl, int vol, int pan, int freq, int loop);</code></pre><h2>DESCRIPTION</h2>
<p>Triggers a sample at the specified volume, pan position, and frequency. The parameters `vol' and `pan' range from 0 (min/left) to 255 (max/right). Frequency is relative rather than absolute: 1000 represents the frequency that the sample was recorded at, 2000 is twice this, etc. If `loop' is not zero, the sample will repeat until you call stop_sample(), and can be manipulated while it is playing by calling adjust_sample(). Example:</p>

<pre>   /* Scream from the left speaker, twice the freq. */
   int sound = play_sample(scream, 255, 0, 2000, 0);</pre> <h2>RETURN VALUE</h2>
<p>Returns the voice number that was allocated for the sample or negative if no voices were available.</p>
 <h2>SEE ALSO</h2>
<p><b>install_sound</b>(3alleg4), <b>load_sample</b>(3alleg4), <b>adjust_sample</b>(3alleg4), <b>stop_sample</b>(3alleg4), <b>exsample</b>(3alleg4), <b>exsprite</b>(3alleg4)</p>

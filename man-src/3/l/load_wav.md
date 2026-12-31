---

title: "load_wav(3)"
name: "load_wav"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_wav/"
description: "load_wav – Loads a sample from a RIFF WAV file. Allegro game programming library."
---

<p>load_wav – Loads a sample from a RIFF WAV file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
SAMPLE *load_wav(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Loads a sample from a RIFF WAV file. Example:</p>

<pre>   SAMPLE *sample = load_wav(&quot;scream.wav&quot;);
   if (!sample)
      abort_on_error(&quot;Couldn't scare user!&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the SAMPLE or NULL on error. Remember to free this sample later to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>load_sample</b>(3alleg4), <b>register_sample_file_type</b>(3alleg4)</p>

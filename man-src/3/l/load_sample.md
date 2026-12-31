---

title: "load_sample(3)"
name: "load_sample"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_sample/"
description: "load_sample – Loads a sample from a file. Allegro game programming library."
---

<p>load_sample – Loads a sample from a file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
SAMPLE *load_sample(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Loads a sample from a file, supporting both mono and stereo WAV and mono VOC files, in 8 or 16-bit formats, as well as formats handled by functions registered using register_sample_file_type(). Example:</p>

<pre>   SAMPLE *sample = load_sample(user_input);
   if (!sample)
      abort_on_error(&quot;Couldn't load sample!&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the SAMPLE or NULL on error. Remember to free this sample later to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>destroy_sample</b>(3alleg4), <b>load_voc</b>(3alleg4), <b>load_wav</b>(3alleg4), <b>play_sample</b>(3alleg4), <b>save_sample</b>(3alleg4), <b>register_sample_file_type</b>(3alleg4), <b>exsample</b>(3alleg4)</p>

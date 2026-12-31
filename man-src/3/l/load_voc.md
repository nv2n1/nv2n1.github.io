---

title: "load_voc(3)"
name: "load_voc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_voc/"
description: "load_voc – Loads a sample from a Creative Labs VOC file. Allegro game programming library."
---

<p>load_voc – Loads a sample from a Creative Labs VOC file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
SAMPLE *load_voc(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Loads a sample from a Creative Labs VOC file. Example:</p>

<pre>   SAMPLE *sample = load_voc(&quot;alarm.voc&quot;);
   if (!sample)
      abort_on_error(&quot;Couldn't alert user!&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the SAMPLE or NULL on error. Remember to free this sample later to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>load_sample</b>(3alleg4), <b>register_sample_file_type</b>(3alleg4)</p>

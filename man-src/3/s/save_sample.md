---
title: "save_sample(3)"
name: "save_sample"
section: "3"
letter: "s"
url: "/docs/linux/man/3-save_sample/"
description: "save_sample – Writes a sample into a file. Allegro game programming library."
---

<p>save_sample – Writes a sample into a file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int save_sample(const char *filename, SAMPLE *spl);</code></pre><h2>DESCRIPTION</h2>
<p>Writes a sample into a file. The output format is determined from the filename extension. At present Allegro does not natively support the writing of any sample formats, so you must register a custom saver routine with register_sample_file_type(). Example:</p>

<pre>   if (save_sample(&quot;sound.wav&quot;, sample) != 0)
      abort_on_error(&quot;Couldn't save sample!&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns zero on success, non-zero otherwise.</p>
 <h2>SEE ALSO</h2>
<p><b>load_sample</b>(3alleg4), <b>register_sample_file_type</b>(3alleg4)</p>

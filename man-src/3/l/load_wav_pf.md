---

title: "load_wav_pf(3)"
name: "load_wav_pf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_wav_pf/"
description: "load_wav_pf – Packfile version of load_wav. Allegro game programming library."
---

<p>load_wav_pf – Packfile version of load_wav. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
SAMPLE *load_wav_pf(PACKFILE *f);</code></pre><h2>DESCRIPTION</h2>
<p>A version of load_wav() which reads from a packfile. Example:</p>

<pre>   PACKFILE *packfile;
   SAMPLE *sample;
   
   packfile = pack_fopen(&quot;sound.wav&quot;, F_READ);
   if (!packfile)
      abort_on_error(&quot;Couldn't open sound.wav&quot;);
   
   sample = load_wav_pf(packfile);
   if (!sample)
      abort_on_error(&quot;Error loading sound.wav&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the SAMPLE or NULL on error. Remember to free this sample later to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>load_wav</b>(3alleg4)</p>

---

title: "load_pcx_pf(3)"
name: "load_pcx_pf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_pcx_pf/"
description: "load_pcx_pf – Packfile version of load_pcx. Allegro game programming library."
---

<p>load_pcx_pf – Packfile version of load_pcx. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
BITMAP *load_pcx_pf(PACKFILE *f, RGB *pal);</code></pre><h2>DESCRIPTION</h2>
<p>A version of load_pcx() which reads from a packfile. Example:</p>

<pre>   PACKFILE *packfile;
   BITMAP *bmp;
   
   packfile = pack_fopen(&quot;mybitmap.pcx&quot;, F_READ);
   if (!packfile)
      abort_on_error(&quot;Couldn't open mybitmap.pcx&quot;);
      
   bmp = load_bmp_pf(packfile, pal);
   if (!bmp)
      abort_on_error(&quot;Error loading mybitmap.pcx&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the bitmap or NULL on error. Remember that you are responsible for destroying the bitmap when you are finished with it to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>load_pcx</b>(3alleg4), <b>expackf</b>(3alleg4)</p>

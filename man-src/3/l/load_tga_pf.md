---

title: "load_tga_pf(3)"
name: "load_tga_pf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_tga_pf/"
description: "load_tga_pf – Packfile version of load_tga. Allegro game programming library."
---

<p>load_tga_pf – Packfile version of load_tga. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
BITMAP *load_tga_pf(PACKFILE *f, RGB *pal);</code></pre><h2>DESCRIPTION</h2>
<p>A version of load_tga() which reads from a packfile. Example:</p>

<pre>   PACKFILE *packfile;
   BITMAP *bmp;
   
   packfile = pack_fopen(&quot;mybitmap.tga&quot;, F_READ);
   if (!packfile)
      abort_on_error(&quot;Couldn't open mybitmap.tga&quot;);
      
   bmp = load_bmp_pf(packfile, pal);
   if (!bmp)
      abort_on_error(&quot;Error loading mybitmap.tga&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the bitmap or NULL on error. Remember that you are responsible for destroying the bitmap when you are finished with it to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>load_tga</b>(3alleg4), <b>expackf</b>(3alleg4)</p>

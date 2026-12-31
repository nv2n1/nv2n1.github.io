---

title: "get_font_ranges(3)"
name: "get_font_ranges"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_font_ranges/"
description: "get_font_ranges – Returns the number of character ranges in a font. Allegro game programming library."
---

<p>get_font_ranges – Returns the number of character ranges in a font. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int get_font_ranges(FONT *f)</code></pre><h2>DESCRIPTION</h2>
<p>Use this function to find out the number of character ranges in a font. You should query each of these ranges with get_font_range_begin() and get_font_range_end() to find out what characters are available in the font. Example:</p>

<pre>   FONT *f;
   int range;
   int n;
   ...
   
   range = get_font_ranges(f);
   printf(&quot;The font has %d character ranges:\n&quot;, range);
   for (n = 0; n &lt; range; n++)
      printf(&quot;Range %d from 0x%03x - 0x%03x\n&quot;,
             get_font_range_begin(f, n),
             get_font_range_end(f, n));</pre> <h2>RETURN VALUE</h2>
<p>Returns the number of continuous character ranges in a font, or -1 if that information is not available.</p>
 <h2>SEE ALSO</h2>
<p><b>get_font_range_begin</b>(3alleg4), <b>get_font_range_end</b>(3alleg4), <b>transpose_font</b>(3alleg4)</p>

---

title: "extract_font_range(3)"
name: "extract_font_range"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extract_font_range/"
description: "extract_font_range – Extracts a range of characters from a font. Allegro game programming library."
---

<p>extract_font_range – Extracts a range of characters from a font. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
FONT *extract_font_range(FONT *f, int begin, int end)</code></pre><h2>DESCRIPTION</h2>
<p>This function extracts a character range from a font and returns a new font that contains only the range of characters selected by this function. You can pass -1 for either the lower or upper bound if you want to select all characters from the start or to the end of the font. Example:</p>

<pre>   FONT *myfont;
   FONT *capitals;
   FONT *fontcopy;
   ...
   /* Create a font of only capital letters */
   capitals = extract_font_range(myfont, 'A', 'Z');
   
   /* Create a copy of the font */
   fontcopy = extract_font_range(myfont, -1, -1);
   ...
   destroy_font(capitals);
   destroy_font(fontcopy);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the new font or NULL on error. Remember that you are responsible for destroying the font when you are finished with it to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>get_font_range_begin</b>(3alleg4), <b>get_font_range_end</b>(3alleg4), <b>merge_fonts</b>(3alleg4), <b>transpose_font</b>(3alleg4), <b>exfont</b>(3alleg4)</p>

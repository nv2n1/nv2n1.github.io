---

title: "merge_fonts(3)"
name: "merge_fonts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-merge_fonts/"
description: "merge_fonts – Merges two fonts into one font. Allegro game programming library."
---

<p>merge_fonts – Merges two fonts into one font. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
FONT *merge_fonts(FONT *f1, FONT *f2)</code></pre><h2>DESCRIPTION</h2>
<p>This function merges the character ranges from two fonts and returns a new font containing all characters in the old fonts. In general, you cannot merge fonts of different types (eg, TrueType fonts and bitmapped fonts), but as a special case, this function can promote a monochrome bitmapped font to a color font and merge those. Example:</p>

<pre>   FONT *myfont;
   FONT *myfancy_font;
   FONT *lower_range;
   FONT *upper_range;
   FONT *capitals;
   FONT *combined_font;
   FONT *tempfont;
   ...
   /* Create a font that contains the capitals from  */
   /* the fancy font but other characters from myfont */
   lower_range = extract_font_range(myfont, -1, 'A'-1);
   upper_range = extract_font_range(myfont, 'Z'+1, -1);
   capitals = extract_font_range(myfancy_font, 'A', 'Z');
   
   tempfont = merge_fonts(lower_range, capitals);
   combined_font = merge_fonts(tempfont, upper_range);
   
   /* Clean up temporary fonts */
   destroy_font(lower_range);
   destroy_font(upper_range);
   destroy_font(capitals);
   destroy_font(tempfont);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the new font or NULL on error. Remember that you are responsible for destroying the font when you are finished with it to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>extract_font_range</b>(3alleg4), <b>is_trans_font</b>(3alleg4), <b>is_color_font</b>(3alleg4), <b>is_mono_font</b>(3alleg4), <b>exfont</b>(3alleg4)</p>

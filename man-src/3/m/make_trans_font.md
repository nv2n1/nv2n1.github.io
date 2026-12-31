---

title: "make_trans_font(3)"
name: "make_trans_font"
section: "3"
letter: "m"
url: "/docs/linux/man/3-make_trans_font/"
description: "make_trans_font – Makes a font use transparency. Allegro game programming library."
---

<p>make_trans_font – Makes a font use transparency. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void make_trans_font(FONT *f);</code></pre><h2>DESCRIPTION</h2>
<p>This function converts a font to use transparency for drawing. That is, each glyph in the font will be drawn with draw_trans_sprite, so you can use the same blenders as with draw_trans_sprite to draw the font. One common use of this is to load a bitmap font with an alpha channel, and therefore get anti-aliased text output by using Allegro's alpha blender. Here's an example how to do that:</p>

<pre>   FONT *f = load_font(&quot;alphafont.tga&quot;, NULL, NULL);
   make_trans_font(f);
   set_alpha_blender();
   textprintf_centre_ex(screen, f, 320, 240, -1, -1, &quot;Anti-aliased Font!&quot;);</pre>
 <h2>SEE ALSO</h2>
<p><b>is_trans_font</b>(3alleg4), <b>set_alpha_blender</b>(3alleg4), <b>load_font</b>(3alleg4), <b>draw_trans_sprite</b>(3alleg4)</p>

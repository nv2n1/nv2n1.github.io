---
title: "allegro_404_char(3)"
name: "allegro_404_char"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_404_char/"
description: "allegro_404_char – Character used when Allegro cannot find a glyph."
---

<p>allegro_404_char – Character used when Allegro cannot find a glyph.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern int allegro_404_char;</code></pre><h2>DESCRIPTION</h2>
<p>When Allegro cannot find a glyph it needs in a font, it will instead output the character given in allegro_404_char. By default, this is set to the caret symbol, `^', but you can change this global to use any other character instead. Example:</p>

<pre>   /* Show unknown glyphs with an asterisk. */
   allegro_404_char = '*';</pre>
 <h2>SEE ALSO</h2>
<p><b>font</b>(3alleg4)</p>

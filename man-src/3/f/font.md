---

title: "font(3)"
name: "font"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font/"
description: "font – A simple 8x8 fixed size font. Allegro game programming library."
---

<p>font – A simple 8x8 fixed size font. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern FONT *font;</code></pre><h2>DESCRIPTION</h2>
<p>A simple 8x8 fixed size font (the mode 13h BIOS default). If you want to alter the font used by the GUI routines, change this to point to one of your own fonts. This font contains the standard ASCII (U+20 to U+7F), Latin-1 (U+A1 to U+FF), and Latin Extended-A (U+0100 to U+017F) character ranges.</p>
 <h2>SEE ALSO</h2>
<p><b>textout_ex</b>(3alleg4), <b>textprintf_ex</b>(3alleg4)</p>

---
title: "PS_findfont(3)"
name: "ps_findfont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_findfont/"
description: "PS_findfont – Loads a font"
---

<p>PS_findfont – Loads a font</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_findfont(PSDoc *psdoc, const char *fontname, const char *encoding, int embed)</code></pre><h2>DESCRIPTION</h2>
<p>Loads a font for later use. Before text is output with a loaded font it must be set with PS_setfont(3). This function needs the adobe font metric file in order to calculate the space used up by the characters. A font which is loaded within a page will only be available on that page. Fonts which are to be used in the complete document has to be loaded before the first call of PS_begin_page(3). Calling PS_findfont(3) between pages will make that font available for all following pages.</p>
<p>PS_findfont will try to load the file passed in the parameter <b>encoding</b>. Encoding files are of the same syntax as those used by <b><a href="/docs/linux/man/1-dvips/">dvips</a>(1)</b>. They contain a font encoding vector (which is currently not used but must be present) and a list of extra ligatures to extend the list of ligatures derived from the afm file.</p>
<p><b>encoding</b> can be NULL or the empty string if the default encoding (TeXBase1) schall be used.</p>
<p>If the encoding is set to `builtin' then there will be no reencoding and the font specific encoding will be used. This is very useful with symbol fonts.</p>
<p>All files will first be searched in the current directory and than in the directories set by the parameter `SearchPath`.</p> <h2>RETURN VALUE</h2>
<p>Returns the identifier of the font or zero in case of an error. The identifier is a positiv number.</p> <h2>SEE ALSO</h2>
<p>PS_setfont(3), PS_begin_page(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann &lt;uwe@steinmann.cx&gt;.</p>

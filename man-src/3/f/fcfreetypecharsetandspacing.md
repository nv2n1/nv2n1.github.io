---
title: "fcfreetypecharsetandspacing(3)"
name: "fcfreetypecharsetandspacing"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfreetypecharsetandspacing/"
description: "FcFreeTypeCharSetAndSpacing – compute Unicode coverage and spacing type"
---

<p>FcFreeTypeCharSetAndSpacing – compute Unicode coverage and spacing type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig.h&gt; #include &lt;fcfreetype.h&gt;
FcCharSet * FcFreeTypeCharSetAndSpacing (FT_Face face, FcBlanks *blanks, int *spacing);</code></pre><h2>DESCRIPTION</h2>
<p>Scans a FreeType face and returns the set of encoded Unicode chars. FcBlanks is deprecated, <i>blanks</i> is ignored and accepted only for compatibility with older code. <i>spacing</i> receives the computed spacing type of the font, one of FC_MONO for a font where all glyphs have the same width, FC_DUAL, where the font has glyphs in precisely two widths, one twice as wide as the other, or FC_PROPORTIONAL where the font has glyphs of many widths.</p>

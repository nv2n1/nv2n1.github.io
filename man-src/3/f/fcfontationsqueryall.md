---
title: "FcFontationsQueryAll(3)"
name: "fcfontationsqueryall"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfontationsqueryall/"
description: "FcFontationsQueryAll – compute all patterns from font file (and index)"
---

<p>FcFontationsQueryAll – compute all patterns from font file (and index)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig.h&gt; #include &lt;fcfontations.h&gt;
unsigned int FcFontationsQueryAll (const FcChar8 *file, int id, FcBlanks *blanks, int *count, FcFontSet *set);</code></pre><h2>DESCRIPTION</h2>
<p>UNSTABLE feature. Constructs patterns found in 'file'. Currently pattern is incomplete compared to FcFreeTypeQueryAll() and may deviate from what FreeType indexing produces. Not supported yet, but will follow: If id is -1, then all patterns found in 'file' are added to 'set'. Otherwise, this function works exactly like FcFreeTypeQueryAll()/FcFreeTypeQuery(). The number of faces in 'file' is returned in 'count'. The number of patterns added to 'set' is returned. FcBlanks is deprecated, <i>blanks</i> is ignored and accepted only for compatibility with older code.</p> <h2>SINCE</h2>
<p>version 2.17.0</p>

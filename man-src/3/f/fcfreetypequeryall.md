---
title: "fcfreetypequeryall(3)"
name: "fcfreetypequeryall"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfreetypequeryall/"
description: "FcFreeTypeQueryAll – compute all patterns from font file (and index)"
---

<p>FcFreeTypeQueryAll – compute all patterns from font file (and index)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig.h&gt; #include &lt;fcfreetype.h&gt;
unsigned int FcFreeTypeQueryAll (const FcChar8 *file, int id, FcBlanks *blanks, int *count, FcFontSet *set);</code></pre><h2>DESCRIPTION</h2>
<p>Constructs patterns found in 'file'. If id is -1, then all patterns found in 'file' are added to 'set'. Otherwise, this function works exactly like FcFreeTypeQuery(). The number of faces in 'file' is returned in 'count'. The number of patterns added to 'set' is returned. FcBlanks is deprecated, <i>blanks</i> is ignored and accepted only for compatibility with older code.</p> <h2>SINCE</h2>
<p>version 2.12.91</p>

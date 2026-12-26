---
title: "fcfreetypequeryface(3)"
name: "fcfreetypequeryface"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfreetypequeryface/"
description: "FcFreeTypeQueryFace – compute pattern from FT_Face"
---

<p>FcFreeTypeQueryFace – compute pattern from FT_Face</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig.h&gt; #include &lt;fcfreetype.h&gt;
FcPattern * FcFreeTypeQueryFace (const FT_Face face, const FcChar8 *file, int id, FcBlanks *blanks);</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a pattern representing 'face'. 'file' and 'id' are used solely as data for pattern elements (FC_FILE, FC_INDEX and sometimes FC_FAMILY). FcBlanks is deprecated, <i>blanks</i> is ignored and accepted only for compatibility with older code.</p>

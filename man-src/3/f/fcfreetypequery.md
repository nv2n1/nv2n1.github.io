---
title: "fcfreetypequery(3)"
name: "fcfreetypequery"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfreetypequery/"
description: "FcFreeTypeQuery – compute pattern from font file (and index)"
---

<p>FcFreeTypeQuery – compute pattern from font file (and index)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig.h&gt; #include &lt;fcfreetype.h&gt;
FcPattern * FcFreeTypeQuery (const FcChar8 *file, int id, FcBlanks *blanks, int *count);</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a pattern representing the 'id'th face in 'file'. The number of faces in 'file' is returned in 'count'. FcBlanks is deprecated, <i>blanks</i> is ignored and accepted only for compatibility with older code.</p>

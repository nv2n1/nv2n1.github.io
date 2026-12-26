---
title: "fcfreetypecharset(3)"
name: "fcfreetypecharset"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfreetypecharset/"
description: "FcFreeTypeCharSet – compute Unicode coverage"
---

<p>FcFreeTypeCharSet – compute Unicode coverage</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig.h&gt; #include &lt;fcfreetype.h&gt;
FcCharSet * FcFreeTypeCharSet (FT_Face face, FcBlanks *blanks);</code></pre><h2>DESCRIPTION</h2>
<p>Scans a FreeType face and returns the set of encoded Unicode chars. FcBlanks is deprecated, <i>blanks</i> is ignored and accepted only for compatibility with older code.</p>

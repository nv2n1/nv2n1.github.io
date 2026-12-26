---
title: "fcfreetypecharindex(3)"
name: "fcfreetypecharindex"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfreetypecharindex/"
description: "FcFreeTypeCharIndex – map Unicode to glyph id"
---

<p>FcFreeTypeCharIndex – map Unicode to glyph id</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig.h&gt; #include &lt;fcfreetype.h&gt;
FT_UInt FcFreeTypeCharIndex (FT_Face face, FcChar32 ucs4);</code></pre><h2>DESCRIPTION</h2>
<p>Maps a Unicode char to a glyph index. This function uses information from several possible underlying encoding tables to work around broken fonts. As a result, this function isn't designed to be used in performance sensitive areas; results from this function are intended to be cached by higher level functions.</p>

---
title: "fcfontsetprint(3)"
name: "fcfontsetprint"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfontsetprint/"
description: "FcFontSetPrint – Print a set of patterns to stdout"
---

<p>FcFontSetPrint – Print a set of patterns to stdout</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcFontSetPrint (FcFontSet *set);</code></pre><h2>DESCRIPTION</h2>
<p>This function is useful for diagnosing font related issues, printing the complete contents of every pattern in <i>set</i>. The format of the output is designed to be of help to users and developers, and may change at any time.</p>

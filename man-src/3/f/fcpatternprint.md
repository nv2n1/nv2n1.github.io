---
title: "fcpatternprint(3)"
name: "fcpatternprint"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternprint/"
description: "FcPatternPrint – Print a pattern for debugging"
---

<p>FcPatternPrint – Print a pattern for debugging</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcPatternPrint (const FcPattern *p);</code></pre><h2>DESCRIPTION</h2>
<p>Prints an easily readable version of the pattern to stdout. There is no provision for reparsing data in this format, it's just for diagnostics and debugging.</p>

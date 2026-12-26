---
title: "fcdefaultsubstitute(3)"
name: "fcdefaultsubstitute"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcdefaultsubstitute/"
description: "FcDefaultSubstitute – Perform default substitutions in a pattern"
---

<p>FcDefaultSubstitute – Perform default substitutions in a pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcDefaultSubstitute (FcPattern *pattern);</code></pre><h2>DESCRIPTION</h2>
<p>Supplies default values for underspecified font patterns:</p>
<dl> 
<dt>•</dt> 
<dd>Patterns without a specified style or weight are set to Medium</dd> 
<dt>•</dt> 
<dd>Patterns without a specified style or slant are set to Roman</dd> 
<dt>•</dt> 
<dd>Patterns without a specified pixel size are given one computed from any specified point size (default 12), dpi (default 75) and scale (default 1).</dd>
</dl>
<p>This function has been replaced by <b>FcConfigSetDefaultSubstitute</b> and will be deprecated.</p>

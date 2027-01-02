---
title: "wml::sup::hextriple(3)"
name: "wml-sup-hextriple"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-sup-hextriple/"
description: "wml::sup::hextriple – Convert #rrggbb String to RGB Value and vice versa"
---

<p>wml::sup::hextriple – Convert #rrggbb String to RGB Value and vice versa</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::sup::hextriple
 &lt;: ($r, $g, $b) = &amp;triple2rgb($triple); :&gt;
 &lt;: $triple = &amp;rgb2triple($r, $g, $b); :&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This converts between the strings &quot;RRGGBB&quot; or &quot;#RRGGBB&quot; and the corresponding hextriple consisting of the value for red, green and blue.</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P3
 External: --
</pre> <h2>SEE ALSO</h2>
<p>HTML color attributes.</p>

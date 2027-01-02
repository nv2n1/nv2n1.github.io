---
title: "CSS::DOM::Rule::FontFace(3)"
name: "css-dom-rule-fontface"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-rule-fontface/"
description: "CSS::DOM::Rule::FontFace – CSS @font-face rule class for CSS::DOM"
---

<p>CSS::DOM::Rule::FontFace – CSS @font-face rule class for CSS::DOM</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM;
  my $font_face_rule = CSS::DOM-&gt;parse(
      '@font-face { font-family: "bm"; src: url(blackmoor.ttf) }'
  )-&gt;cssRules-&gt;[0];
  $page_rule-&gt;style;        # a CSS::DOM::Style object
  $page_rule-&gt;style-&gt;src;   # 'url(blackmoor.ttf)'</code></pre><h2>DESCRIPTION</h2>
<p>This module implements CSS @font-face rules for CSS::DOM. It inherits from CSS::DOM::Rule and implements the CSSFontFaceRule DOM interface.</p> <h2>THE METHOD</h2>
<dl> 
<dt>style</dt> 
<dd>Returns the CSS::DOM::Style object representing the declaration block of this rule.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
<p>CSS::DOM::Style</p>
<p>CSS::DOM::Rule</p>

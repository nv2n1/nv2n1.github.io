---
title: "CSS::DOM::Rule::Page(3)"
name: "css-dom-rule-page"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-rule-page/"
description: "CSS::DOM::Rule::Page – CSS @page rule class for CSS::DOM"
---

<p>CSS::DOM::Rule::Page – CSS @page rule class for CSS::DOM</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM;
  my $page_rule = CSS::DOM-&gt;parse(
      '@page :first { stuff: other stuff }'
  )-&gt;cssRules-&gt;[0];
  $page_rule-&gt;selectorText; # '@page :first'
  $page_rule-&gt;style;        # a CSS::DOM::Style object
  $page_rule-&gt;style-&gt;stuff; # 'other stuff'</code></pre><h2>DESCRIPTION</h2>
<p>This module implements CSS @page rules for CSS::DOM. It inherits from CSS::DOM::Rule and implements the CSSPageRule DOM interface.</p> <h2>METHODS</h2>
<dl> 
<dt>selectorText</dt> 
<dd>Returns a string representing the selector(s). Pass an argument to set it.</dd> 
<dt>style</dt> 
<dd>Returns the CSS::DOM::Style object representing the declaration block of this rule.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
<p>CSS::DOM::Style</p>
<p>CSS::DOM::Rule</p>

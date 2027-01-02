---
title: "CSS::DOM::Rule::Style(3)"
name: "css-dom-rule-style"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-rule-style/"
description: "CSS::DOM::Rule::Style – CSS style rule class for CSS::DOM"
---

<p>CSS::DOM::Rule::Style – CSS style rule class for CSS::DOM</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM;
  my $ruleset = CSS::DOM-&gt;parse(
      'p:firstline, h3 { font-weight: bold }'
  )-&gt;cssRules-&gt;[0];
  $ruleset-&gt;selectorText;      # 'p:firstline, h3'
  $ruleset-&gt;style;             # a CSS::DOM::Style object
  $ruleset-&gt;style-&gt;fontWeight; # 'bold'</code></pre><h2>DESCRIPTION</h2>
<p>This module implements CSS style rules for CSS::DOM. It inherits from CSS::DOM::Rule and implements the CSSStyleRule DOM interface.</p> <h2>METHODS</h2>
<dl> 
<dt>selectorText</dt> 
<dd>Returns a string representing the selector(s). Pass an argument to set it.</dd> 
<dt>style</dt> 
<dd>Returns the CSS::DOM::Style object representing the declaration block of this rule.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
<p>CSS::DOM::Style</p>
<p>CSS::DOM::Rule</p>

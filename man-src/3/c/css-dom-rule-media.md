---
title: "CSS::DOM::Rule::Media(3)"
name: "css-dom-rule-media"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-rule-media/"
description: "CSS::DOM::Rule::Media – CSS @media rule class for CSS::DOM"
---

<p>CSS::DOM::Rule::Media – CSS @media rule class for CSS::DOM</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM;
  my $media_rule = CSS::DOM-&gt;parse(
      '@media print { body { background: none } }'
  )-&gt;cssRules-&gt;[0];
  # OR:
  use CSS::DOM::Rule::Media;
  my $media_rule = new CSS::DOM::Rule::Media $parent;
  push @{$media_rule-&gt;media}, 'print';
  $media_rule-&gt;insertRule('body { background: none }')</code></pre><h2>DESCRIPTION</h2>
<p>This module implements CSS @media rules for CSS::DOM. It inherits from CSS::DOM::Rule and implements the CSSMediaRule DOM interface.</p> <h2>METHODS</h2>
<dl> 
<dt>media</dt> 
<dd>Returns the MediaList associated with the @media rule (or a plain list in list context). This defaults to an empty list. You can pass a comma-delimited string to the MediaList's &quot;mediaText&quot; method to set it.</dd> 
<dt>cssRules</dt> 
<dd>In scalar context, this returns a CSS::DOM::RuleList object (simply a blessed array reference) of CSS::DOM::Rule objects. In list context it returns a list.</dd> 
<dt>insertRule ( $css_code, $index )</dt> 
<dd>Parses the rule contained in the $css_code, inserting it the @media rule's list of subrules at the given $index.</dd> 
<dt>deleteRule ( $index )</dt> 
<dd>Deletes the rule at the given $index.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
<p>CSS::DOM::Rule</p>
<p>CSS::DOM::MediaList</p>

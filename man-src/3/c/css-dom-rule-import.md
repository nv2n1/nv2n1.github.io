---
title: "CSS::DOM::Rule::Import(3)"
name: "css-dom-rule-import"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-rule-import/"
description: "CSS::DOM::Rule::Import – CSS @import rule class for CSS::DOM"
---

<p>CSS::DOM::Rule::Import – CSS @import rule class for CSS::DOM</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM;
  my $import_rule = CSS::DOM-&gt;parse(
      '@import "print.css" print;',
      url_fetcher =&gt; sub { 
          # ... code to get the url in $_[0] ...
      }
  )-&gt;cssRules-&gt;[0];
  $import_rule-&gt;href;  # 'print.css'
  $import_rule-&gt;media; # a CSS::DOM::MediaList (array ref)
  $import_rule-&gt;styleSheet; # a CSS::DOM object</code></pre><h2>DESCRIPTION</h2>
<p>This module implements CSS @import rules for CSS::DOM. It inherits from CSS::DOM::Rule and implements the CSSImportRule DOM interface.</p> <h2>METHODS</h2>
<dl> 
<dt>href</dt> 
<dd>Returns the @import rule's URL.</dd> 
<dt>media</dt> 
<dd>Returns the MediaList associated with the @import rule (or a plain list in list context). This defaults to an empty list. You can pass a comma-delimited string to the MediaList's &quot;mediaText&quot; method to set it.</dd> 
<dt>styleSheet</dt> 
<dd>This returns the style sheet object, if available. Otherwise it returns an empty list (this occurs if &quot;url_fetcher&quot; is not provided or if it returns undef).</dd>
</dl> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
<p>CSS::DOM::Rule</p>
<p>CSS::DOM::MediaList</p>

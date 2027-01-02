---
title: "Pod::PseudoPod::HTML(3)"
name: "pod-pseudopod-html"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-pseudopod-html/"
description: "Pod::PseudoPod::HTML – format PseudoPod as HTML"
---

<p>Pod::PseudoPod::HTML -- format PseudoPod as HTML</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::PseudoPod::HTML;
  my $parser = Pod::PseudoPod::HTML-&gt;new();
  ...
  $parser-&gt;parse_file('path/to/file.pod');</code></pre><h2>DESCRIPTION</h2>
<p>This class is a formatter that takes PseudoPod and renders it as wrapped html.</p>
<p>This is a subclass of Pod::PseudoPod and inherits all its methods.</p> <h2>METHODS</h2> <h3>add_body_tags</h3>
<pre>  $parser-&gt;add_body_tags(1);
  $parser-&gt;parse_file($file);
</pre>
<p>Adds beginning and ending &quot;&lt;html&gt;&quot; and &quot;&lt;body&gt;&quot; tags to the formatted document.</p> <h3>add_css_tags</h3>
<pre>  $parser-&gt;add_css_tags(1);
  $parser-&gt;parse_file($file);
</pre>
<p>Imports a css stylesheet to the html document and adds additional css tags to url, footnote, and sidebar elements for a nicer display. If you don't plan on writing a style.css file (or using the one provided in &quot;examples/&quot;), you probably don't want this option on.</p> <h2>SEE ALSO</h2>
<p>Pod::PseudoPod, Pod::Simple</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2004 Allison Randal. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of the license can be found in the LICENSE file included with this module.</p>
<p>This library is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Allison Randal &lt;allison@perl.org&gt;</p>

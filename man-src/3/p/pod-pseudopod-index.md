---
title: "Pod::PseudoPod::Index(3)"
name: "pod-pseudopod-index"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-pseudopod-index/"
description: "Pod::PseudoPod::Index – format PseudoPod index entries"
---

<p>Pod::PseudoPod::Index -- format PseudoPod index entries</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::PseudoPod::Index;
  my $parser = Pod::PseudoPod::Index-&gt;new();
  $parser-&gt;parse_file('path/to/file1.pod');
  $parser-&gt;parse_file('path/to/file2.pod');
  $parser-&gt;output_text;</code></pre><h2>DESCRIPTION</h2>
<p>This class is a formatter that extracts index items from PseudoPod files and renders them as plain text or html.</p>
<p>This is a subclass of Pod::PseudoPod and inherits all its methods.</p> <h2>SEE ALSO</h2>
<p>Pod::PseudoPod</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Allison Randal. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of the license can be found in the LICENSE file included with this module.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Allison Randal &lt;allison@perl.org&gt;</p>

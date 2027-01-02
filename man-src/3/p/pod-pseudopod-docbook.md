---
title: "Pod::PseudoPod::DocBook(3)"
name: "pod-pseudopod-docbook"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-pseudopod-docbook/"
description: "Pod::PseudoPod::DocBook – format PseudoPod as DocBook"
---

<p>Pod::PseudoPod::DocBook -- format PseudoPod as DocBook</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::PseudoPod::DocBook;
  my $parser = Pod::PseudoPod::DocBook-&gt;new();
  ...
  $parser-&gt;parse_file('path/to/file.pod');</code></pre><p>Before sending in your manuscript, check that the formatter produced a well-formed DocBook file with xmllint:</p><pre><code>  $ xmllint --noout --valid book.xml</code></pre><h2>DESCRIPTION</h2>
<p>This class is a formatter that takes PseudoPod and renders it as DocBook 4.4.</p>
<p>This is a subclass of Pod::PseudoPod and inherits all its methods.</p> <h2>SEE ALSO</h2>
<p>Pod::PseudoPod, Pod::Simple</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2006 Allison Randal. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of the license can be found in the LICENSE file included with this module.</p>
<p>This library is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Allison Randal &lt;allison@perl.org&gt;</p>

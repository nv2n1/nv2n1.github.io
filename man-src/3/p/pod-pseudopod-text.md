---
title: "Pod::PseudoPod::Text(3)"
name: "pod-pseudopod-text"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-pseudopod-text/"
description: "Pod::PseudoPod::Text – format PseudoPod as plaintext"
---

<p>Pod::PseudoPod::Text -- format PseudoPod as plaintext</p> <h2>SYNOPSIS</h2>
<pre><code>  perl -MPod::PseudoPod::Text -e \
   "exit Pod::PseudoPod::Text-&gt;filter(shift)-&gt;any_errata_seen" \
   thingy.pod</code></pre><h2>DESCRIPTION</h2>
<p>This class is a formatter that takes PseudoPod and renders it as wrapped plaintext.</p>
<p>Its wrapping is done by Text::Wrap, so you can change $Text::Wrap::columns as you like.</p>
<p>This is a subclass of Pod::PseudoPod and inherits all its methods.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple, Pod::Simple::TextContent, Pod::Text</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2004 Sean M. Burke and Allison Randal. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of the license can be found in the LICENSE file included with this module.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Sean M. Burke &quot;sburke@cpan.org&quot; &amp; Allison Randal &lt;allison@perl.org&gt;</p>

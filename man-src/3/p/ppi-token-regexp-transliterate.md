---
title: "PPI::Token::Regexp::Transliterate(3)"
name: "ppi-token-regexp-transliterate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-regexp-transliterate/"
description: "PPI::Token::Regexp::Transliterate – A transliteration regular expression token"
---

<p>PPI::Token::Regexp::Transliterate – A transliteration regular expression token</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Regexp::Transliterate
  isa PPI::Token::Regexp
      isa PPI::Token
          isa PPI::Element
</pre> <h2>SYNOPSIS</h2>
<pre><code>  $text =~ tr/abc/xyz/;</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;PPI::Token::Regexp::Transliterate&quot; object represents a single transliteration regular expression.</p>
<p>I'm afraid you'll have to excuse the ridiculously long class name, but when push came to shove I ended up going for pedantically correct names for things (practically cut and paste from the various docs).</p> <h2>METHODS</h2>
<p>There are no methods available for &quot;PPI::Token::Regexp::Transliterate&quot; beyond those provided by the parent PPI::Token::Regexp, PPI::Token and PPI::Element classes.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
